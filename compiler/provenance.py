"""Check source records without importing a contributor's executable recipe.

An entry in a reviewed city register is the permission boundary for survey
data. A URL by itself says nothing about redistribution rights. Human review
is still necessary to establish what was actually used and how.
"""
from datetime import date
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from common import OUTPUT, ROOT, place_links

SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
# A Wikidata position is cited by item revision and P625 statement. The
# contributor checks its origin and the actual bytes before recording the hash.
WIKIDATA = re.compile(r"https://www\.wikidata\.org/wiki/Special:EntityData/(Q[1-9][0-9]*)\.json\?revision=([1-9][0-9]*)")
STATEMENT = re.compile(r"[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}(?:\s.*)?")
# These grants were checked for the named publishers. Add a new publisher
# together with its primary evidence and credit, outside an object-only PR.
GOV = "https://www.usgs.gov/faqs/what-are-terms-uselicensing-map-services-and-data-national-map"
BOS = "https://www.bostonplans.org/3d-data-maps/3d-smart-model/3d-data-download"
AUSTIN_TERMS = "https://datahub.austintexas.gov/stories/s/ranj-cccq"
# Only these layers were reviewed. Other municipal feeds can carry different terms.
AUSTIN_INPUTS = {
    "atx-buildings": "https://maps.austintexas.gov/arcgis/rest/services/Shared/PlanimetricsSurvey_1/MapServer/0",
    "atx-surfaces": "https://maps.austintexas.gov/arcgis/rest/services/Shared/PlanimetricsSurvey_1/MapServer/1",
    "atx-addresses": "https://datahub.austintexas.gov/d/9s7j-tygf",
    "atx-parks": "https://datahub.austintexas.gov/d/v8hw-gz65",
    "atx-trees": "https://datahub.austintexas.gov/d/wrik-xasw",
}
GRANTS = {
    "US-Public-Domain": {
        "rockyweb.usgs.gov": GOV,
        "data.usgs.gov": GOV,
        "usgs-lidar-public.s3.amazonaws.com": GOV,
        "www.census.gov": "https://www2.census.gov/geo/pdfs/maps-data/data/tiger/tgrshp2025/TGRSHP2025_TechDoc.pdf",
    },
    "PDDL-1.0": {
        "www.bostonplans.org": BOS,
        "data.boston.gov": "https://data.boston.gov/api/3/action/package_show?id=",
        "data.sf.gov": "https://data.sf.gov/api/views/",
    },
    "NYC-Open-Data": {"data.cityofnewyork.us": "https://www.nyc.gov/opendata/get-started/FAQs"},
    "MassGIS-Open": {"www.mass.gov": "https://www.mass.gov/info-details/learn-about-massgis-data"},
    "NOAA-4921": {"noaa-nos-coastal-lidar-pds.s3.amazonaws.com": "https://www.fisheries.noaa.gov/inport/item/49867"},
    "NOAA-9306": {"noaa-nos-coastal-lidar-pds.s3.amazonaws.com": "https://www.fisheries.noaa.gov/inport/item/64728"},
}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def unique(pairs):
    doc = {}
    for k,v in pairs:
        require(k not in doc, f"Duplicate key {k}")
        doc[k] = v
    return doc


def read(path):
    require(path.is_file() and not path.is_symlink(), f"Expected a regular file at {path}")
    doc = json.loads(path.read_text(encoding="utf8"),object_pairs_hook=unique)
    require(isinstance(doc,dict) and type(doc.get('version')) is int and doc['version']==1,
            "Expected version 1")
    return doc


def text(doc, key, minimum=1):
    value = doc.get(key)
    require(isinstance(value,str) and len(value.strip())>=minimum and
            value.strip().lower() not in ("unknown","pending","tbd","todo","n/a","none","unspecified"),
            f"Supply {key}")
    return value


def url(doc, key="url"):
    value = text(doc,key)
    parsed = urlsplit(value)
    require(parsed.scheme=='https' and parsed.hostname and parsed.hostname==parsed.netloc and
            '.' in parsed.hostname and not re.search(r"[\s\\]",value) and
            parsed.hostname not in ('example.org','example.net','example.com'),
            f"Supply a direct HTTPS link for {key}")
    return parsed


def checked(doc):
    when = text(doc,'checked')
    require(date.fromisoformat(when).isoformat()==when and when<=date.today().isoformat(),
            "Use the date you checked the sources in YYYY-MM-DD format")


# A lot may cite one of these reviewed building layers. Pin every claim,
# including the archive name and digest, independently of its recipe.
LOT_SURVEYS = json.loads(Path(__file__).with_name("lot_surveys.json").read_text())


def register(city):
    path = city/'source.json'
    try:
        doc = read(path)
        require(doc.get('city')==city.name,"Wrong city")
        checked(doc)
        text(doc,"scope",24)
        items = doc.get('datasets')
        require(isinstance(items,dict) and items, "Declare the city's geographic inputs")
        for key, item in items.items():
            require(SLUG.fullmatch(key) and isinstance(item,dict), f"Bad dataset {key}")
            text(item,'name')
            text(item,'use',8)
            parsed = url(item)
            if city.name == "valladolid":
                pins = json.loads(Path(__file__).with_name("valladolid_sources.json").read_text())
                require(key in pins and item == pins[key], f"Unreviewed Valladolid layer {key}")
                grant = item["termsUrl"]
            elif city.name == "monterrey":
                from monterrey_sources import SOURCES
                layer = SOURCES.get(key)
                require(layer is not None, f"Unreviewed Monterrey layer {key}")
                layer.check(item)
                grant = layer.terms_url
            elif key in LOT_SURVEYS:
                prefix, expected = LOT_SURVEYS[key]
                require(city.name.startswith(prefix + "-"), f"Wrong city for {key}")
                require(all(item.get(k) == value for k, value in expected.items()),
                        f"Check publisher, snapshot, licence and attribution for {key}")
                grant = expected["termsUrl"]
            elif text(item, "terms") == "CC-BY-4.0":
                from dc_sources import LICENSE, SURVEYS
                layer = SURVEYS.get(key)
                require(city.name == "washington-dc" and layer and item["url"] == layer.url,
                        f"Unreviewed District layer {key}")
                require(item.get("credit") == layer.credit, f"Missing District credit for {key}")
                grant = LICENSE
            elif item["terms"] == "CC0-1.0":
                entity = WIKIDATA.fullmatch(item["url"])
                require(entity and isinstance(item.get("sha256"), dict) and
                        set(item["sha256"]) == {entity[1]+".json"},
                        f"Pin a Wikidata item revision and its QID.json fingerprint for {key}")
                grant = "https://www.wikidata.org/wiki/Wikidata:Licensing"
            elif item["terms"] == "NOAA-9842":
                # NOAA's distribution listing covers the specific SEWRPC survey
                # in this release. Other years and publishers need separate review.
                require(city.name == "milwaukee-arena" and key == "noaa-lidar" and
                        item["url"] == "https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18/9842/ept.json" and
                        item.get("distribution") == "https://github.com/awslabs/open-data-registry/blob/main/datasets/noaa-coastal-lidar.yaml",
                        "Unreviewed Milwaukee survey")
                require(item.get("credit") == "Ayres Associates, Southeastern Wisconsin Regional Planning Commission (SEWRPC), distributed by NOAA Office for Coastal Management.",
                        "Missing Milwaukee survey credit")
                grant = "https://www.fisheries.noaa.gov/inport/item/70056"
            elif item["terms"] == "NJOGIS-2025":
                require(city.name == "somerset" and key == "nj-ortho" and
                        item["url"] == "https://njogis-imagery.s3-us-west-2.amazonaws.com/2025/cog/H8D9_SE.tif",
                        "Unreviewed NJ imagery")
                text(item, "credit", 24)
                grant = "https://geoapps.nj.gov/njgin/documents/NJGIN_Disclaimer.pdf"
            elif item["terms"] == "Austin-Open-Data" and city.name == "austin" and item["url"] == AUSTIN_INPUTS.get(key):
                grant = AUSTIN_TERMS
            else:
                grant = GRANTS.get(item["terms"], {}).get(parsed.hostname)
            require(grant, f"Unreviewed grant or publisher for {key}")
            if parsed.hostname in ('data.boston.gov','data.sf.gov'):
                grant += parsed.path.rsplit('/',1)[1]
            require(text(item,'termsUrl')==grant,f"Wrong terms evidence for {key}")
            hashes = item.get('sha256')
            require(isinstance(hashes,dict) and hashes and all(
                not Path(k).is_absolute() and '..' not in Path(k).parts and
                isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v) for k,v in hashes.items()),
                f"Missing or invalid snapshot fingerprints for {key}")
        return items
    except (ValueError,OSError) as exc:
        raise ValueError(f"{path}: {exc}") from exc


def data_source(datasets, key, record, use):
    require(isinstance(key,str) and key in datasets, f"Unknown dataset {key}")
    if datasets[key]["terms"] == "CC0-1.0":
        entity = WIKIDATA.fullmatch(datasets[key]["url"])
        require(entity, "Expected a pinned Wikidata item")
        prefix = f"{entity[1]} revision {entity[2]}, P625 statement "
        require(isinstance(record, str) and record.startswith(prefix) and
                STATEMENT.fullmatch(record[len(prefix):]),
                f"Use {prefix}<statement UUID> from that revision")
    fields = ("url", "terms", "termsUrl")
    if key in LOT_SURVEYS or datasets[key]["terms"] in ("CC-BY-4.0", "NJOGIS-2025", "NOAA-9842", "INEGI-Libre-Uso"):
        fields += ("credit",)
    return dict(kind="data", dataset=key, record=record, use=use,
                **{k: datasets[key][k] for k in fields})


def validate(doc, name, datasets):
    require(doc.get('id')==name, f"Expected id {name}")
    require(doc.get('license')=="MIT","Use MIT for the original contribution only")
    origin = doc.get('origin')
    require(origin in ("survey","invented"),"Finish the draft. Choose survey or invented")
    checked(doc)
    text(doc,'description',24)
    require(set(doc)=={'id','version','license','description','origin','checked','sources'},
            "Check the source.json fields against docs/objects.md")
    sources = doc.get('sources')
    require(isinstance(sources,list),"Expected a sources array")
    used = False
    for s in sources:
        require(isinstance(s,dict),"Expected an object for each source")
        use = text(s,'use',8)
        site = url(s)
        if s.get('kind')=='data':
            record = text(s,'record',3)
            expected = data_source(datasets,s.get('dataset'),record,use)
            require(s==expected, "Dataset URL and rights must match the reviewed city register")
            used = True
        elif s.get('kind')=='reference':
            require(set(s)=={'kind','url','use','terms'} and s.get('terms')=='reference-only',
                    "Reference links cover only factual or visual checks. Register any geometry as data")
            require(not any(site.hostname==d or site.hostname.endswith('.'+d)
                            for d in ('openstreetmap.org','openfreemap.org','openmaptiles.org')),
                    "Keep network map services outside first-party models")
        else:
            raise ValueError("Use kind data or reference")
    if origin=='survey':
        require(used, "Cite the reviewed input and record used for geographic placement")
    else:
        require(not sources,"Invented objects must be entirely original, with no external inputs")
    return doc


def provenance(folder, datasets=None):
    city = folder.parent.parent
    path = folder/'source.json'
    try:
        require(not folder.is_symlink() and SLUG.fullmatch(folder.name), "Invalid model directory")
        require(not (folder/'sources.json').exists(), "Replace the old plural file with source.json")
        doc = read(path)
        return validate(doc,city.name+'/'+folder.name,register(city) if datasets is None else datasets)
    except (ValueError,OSError) as exc:
        raise ValueError(f"{path}: {exc}") from exc


def digest(file):
    with file.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def receipt(path, doc, out, item):
    return dict(**doc, build={
        "recipe": path.name,
        "recipeSha256": digest(path),
        "sha256": {item[k]:digest(out/item[k]) for k in ('file','overview') if k in item}
    })


def write_receipt(path, doc, out, item):
    dest = out/'landmarks'/item['id']/'source.json'
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(receipt(path,doc,out,item),ensure_ascii=False,indent=2)+'\n',encoding='utf8')


def audit(release=False, root=ROOT, output=OUTPUT, preview=None):
    from pathlib import PurePosixPath
    import os
    published = json.loads(Path(os.environ["TILTSHIFT_SURVEY_INDEX"]).read_text()) if release and os.environ.get("TILTSHIFT_SURVEY_INDEX") else None
    found = set()
    surveyed = 0
    cities = sorted(p.parent for p in (root/'cities').glob('*/city.json'))
    require(cities, "Missing city definitions")
    release = release or preview is not None
    if release:
        entries = read(output/'catalog.json')['cities']
        catalog = {entry['id']:entry for entry in entries}
        require(len(entries)==len(catalog) and set(catalog)=={p.name for p in cities},
                "Unexpected, missing or duplicate cities in release catalog")
        files = [output/'catalog.json']
    for city in cities:
        require(SLUG.fullmatch(city.name), f"Invalid city folder {city.name}")
        datasets = register(city)
        base = city/'landmarks'
        folders = {p.name:p for p in base.glob('*') if p.is_dir() and not p.name.startswith(('_','.'))}
        for file in (list(base.rglob('model.py'))+list(base.rglob('model.json'))+
                     list(base.rglob('sources.json'))+list(base.rglob('source.json'))):
            require(file.parent in folders.values(), f"Unexpected or hidden object file {file}")
        for name,folder in folders.items():
            recipes = [p for p in (folder/'model.py',folder/'model.json') if p.is_file()]
            require(len(recipes)==1 and not recipes[0].is_symlink(),f"Expected one recipe in {folder}")
            provenance(folder,datasets)
            found.add(f'{city.name}/{name}')
        if not release:
            continue
        out = output/city.name
        require((out/'source.json').read_bytes()==(city/'source.json').read_bytes(),
                f"Outdated city source.json for {city.name}")
        if (out/'3').is_dir() or (city/'coverage.json').is_file():
            from records import audit_archives
            surveyed += audit_archives(city, out, root/'sources'/city.name, published=published)
        files.extend([out/'city.json',out/'source.json'])
        manifest = read(out/'city.json')
        require(manifest.get('id')==city.name, f"Wrong release manifest for {city.name}")
        items = manifest['landmarks']
        require(len(items)==len(folders) and {i['id'] for i in items}==set(folders),
                f"Unexpected or missing models in {city.name} release")
        require(catalog[city.name].get('places')==place_links(items),
                f"Stale place links in {city.name} catalog")
        expected = set()
        for item in items:
            name = item['id']
            src = folders[name]
            recipe = src/('model.py' if (src/'model.py').exists() else 'model.json')
            for field,suffix in (('file',''),('overview','-small')):
                if field=='overview' and field not in item:
                    continue
                key = f"landmarks/{name}{suffix}.bkm"
                require(item.get(field)==key and key not in expected,f"Unexpected binary path for {name}")
                expected.add(key)
            record = out/'landmarks'/name/'source.json'
            doc = read(src/'source.json')
            require(receipt(recipe,doc,out,item)==read(record),f"Stale receipt for {name}")
            expected.add(record.relative_to(out).as_posix())
        actual = {f.relative_to(out).as_posix() for pattern in ('*.bkm','source.json')
                  for f in (out/'landmarks').rglob(pattern)}
        files.extend(out/f for f in sorted(expected))
        require(expected==actual,f"Unexpected or missing artifacts in {city.name}: {sorted(expected^actual)[:4]}")
    known = {f.relative_to(root/'cities').as_posix() for f in (root/'cities').rglob('source.json')}
    expected = {f'{p.name}/source.json' for p in cities}
    for name in found:
        city,obj = PurePosixPath(name).parts
        expected.add(f'{city}/landmarks/{obj}/source.json')
    require(known==expected, "Orphan source records")
    if release:
        all_binaries = {p for p in output.rglob('*.bkm')}
        require(all(p.parent.name=='landmarks' and p.parent.parent.parent==output
                    and p.parent.parent.name in {c.name for c in cities} for p in all_binaries),
                "Out-of-pack model binary")
    print(f"Source checks passed · {len(cities)} cities · {len(found)} models" +
          (f" · {len(all_binaries)} artifacts · {surveyed:,} mapped buildings" if release else ""))
    if preview is not None:
        from preview_check import verify
        verify(preview,output,files)
    return len(found)
