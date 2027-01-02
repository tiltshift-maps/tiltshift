"""Catalog identities and pinned snapshots for the Monterrey metropolitan pack.

Every dataset listed here carries its reviewed publisher URL, grant evidence,
required attribution text, and archive SHA-256 fingerprint. provenance.py checks
surveys/monterrey/source.json against this register without opening a wildcard
grant on INEGI or cloud storage hosts.
"""

import json
from pathlib import Path
from typing import NamedTuple

INEGI_TERMS = "INEGI-Libre-Uso"
INEGI_TERMS_URL = "https://www.inegi.org.mx/inegi/terminos.html"
CC_BY_4 = "CC-BY-4.0"
CC_BY_4_URL = "https://creativecommons.org/licenses/by/4.0/"

_INEGI_1_5M_BASE = (
    "https://www.inegi.org.mx/contenidos/productos/prod_serv/contenidos/"
    "espanol/bvinegi/productos/geografia/imagen_cartografica/1_10_000/lidar/1_5m"
)
_INEGI_5M_BASE = (
    "https://www.inegi.org.mx/contenidos/productos/prod_serv/contenidos/"
    "espanol/bvinegi/productos/geografia/imagen_cartografica/1_10_000/lidar"
)
_INEGI_TOPO_BASE = (
    "https://www.inegi.org.mx/contenidos/productos/prod_serv/contenidos/"
    "espanol/bvinegi/productos/geografia/imagen_cartografica/1_50_000"
)
_TEMPORAL_TILE_BASE = (
    "https://storage.googleapis.com/open-buildings-temporal-data/v1/geotiffs/8662c_2023_06_30"
)


class Source(NamedTuple):
    name: str
    url: str
    terms: str
    terms_url: str
    credit: str
    sha256: dict[str, str]
    category: str
    default_use: str

    def register_entry(self, use: str | None = None) -> dict:
        """Build a surveys/monterrey/source.json dataset entry."""
        return dict(
            name=self.name,
            url=self.url,
            terms=self.terms,
            termsUrl=self.terms_url,
            credit=self.credit,
            use=use or self.default_use,
            sha256=dict(self.sha256),
        )

    def check(self, item: dict) -> None:
        """Fail closed unless URL, grant, attribution and snapshot match."""
        if item.get("terms") != self.terms:
            raise ValueError(f"Wrong terms for {self.name}")
        if item.get("termsUrl") != self.terms_url:
            raise ValueError(f"Wrong termsUrl for {self.name}")
        if item.get("url") != self.url:
            raise ValueError(f"Unreviewed URL for {self.name}")
        if item.get("credit") != self.credit:
            raise ValueError(f"Missing or altered credit for {self.name}")
        if item.get("sha256") != self.sha256:
            raise ValueError(f"Snapshot fingerprint mismatch for {self.name}")


def _inegi_1_5m_pair(
    sheet: str,
    edition: int,
    mds_file: str,
    mds_sha: str,
    mdt_folder: str,
    mdt_file: str,
    mdt_sha: str,
) -> dict[str, Source]:
    tag = sheet.lower()
    mds_name = f"INEGI, Modelo digital de elevación de tipo superficie, 1.5 m, {sheet}, edición {edition}"
    mdt_name = f"INEGI, Modelo digital de elevación de tipo terreno, 1.5 m, {sheet}, edición {edition}"
    return {
        f"inegi-mds-{tag}": Source(
            name=mds_name,
            url=f"{_INEGI_1_5M_BASE}/Superficie/{mds_file}",
            terms=INEGI_TERMS,
            terms_url=INEGI_TERMS_URL,
            credit=f"Fuente: {mds_name}. Adapted by Tiltshift for approximate landmark placement. No INEGI endorsement.",
            sha256={mds_file: mds_sha},
            category="elevation-1_5m",
            default_use=f"1.5 m digital surface model for sheet {sheet} in paired roof-to-ground comparisons.",
        ),
        f"inegi-mdt-{tag}": Source(
            name=mdt_name,
            url=f"{_INEGI_1_5M_BASE}/{mdt_folder}/{mdt_file}",
            terms=INEGI_TERMS,
            terms_url=INEGI_TERMS_URL,
            credit=f"Fuente: {mdt_name}. Adapted by Tiltshift for approximate landmark placement. No INEGI endorsement.",
            sha256={mdt_file: mdt_sha},
            category="elevation-1_5m",
            default_use=f"1.5 m bare-earth terrain model for sheet {sheet}, local grading and paired height checks.",
        ),
    }


def _inegi_5m_pair(
    sheet: str,
    source_year: int,
    mds_file: str,
    mds_sha: str,
    mdt_file: str,
    mdt_sha: str,
) -> dict[str, Source]:
    tag = sheet.lower()
    mds_name = f"INEGI, Modelo digital de elevación LiDAR de superficie, 5 m, {sheet}, fuente {source_year}, edición 2011"
    mdt_name = f"INEGI, Modelo digital de elevación LiDAR de terreno, 5 m, {sheet}, fuente {source_year}, edición 2012"
    return {
        f"inegi-lidar-mds-{tag}": Source(
            name=mds_name,
            url=f"{_INEGI_5M_BASE}/{mds_file}",
            terms=INEGI_TERMS,
            terms_url=INEGI_TERMS_URL,
            credit=f"Fuente: {mds_name}. Adapted by Tiltshift for approximate landmark placement. No INEGI endorsement.",
            sha256={mds_file: mds_sha},
            category="lidar-5m",
            default_use=f"Historical 5 m LiDAR surface model for sheet {sheet} ({source_year} epoch).",
        ),
        f"inegi-lidar-mdt-{tag}": Source(
            name=mdt_name,
            url=f"{_INEGI_5M_BASE}/Terreno_ASCII/{mdt_file}",
            terms=INEGI_TERMS,
            terms_url=INEGI_TERMS_URL,
            credit=f"Fuente: {mdt_name}. Adapted by Tiltshift for approximate landmark placement. No INEGI endorsement.",
            sha256={mdt_file: mdt_sha},
            category="lidar-5m",
            default_use=f"Historical 5 m LiDAR bare-earth model for sheet {sheet} ({source_year} epoch) and slope checks.",
        ),
    }


def _inegi_topo(sheet: str, year: int, title: str, filename: str, digest: str) -> tuple[str, Source]:
    key = f"inegi-topo-{sheet.lower()}-{year}"
    name = f"INEGI, {title}"
    return (
        key,
        Source(
            name=name,
            url=f"{_INEGI_TOPO_BASE}/{filename}",
            terms=INEGI_TERMS,
            terms_url=INEGI_TERMS_URL,
            credit=f"Fuente: {name}. Adapted by Tiltshift for regional map context. No INEGI endorsement.",
            sha256={filename: digest},
            category="topography",
            default_use=f"1:50,000 topographic vectors for sheet {sheet} (parks, waterways, airfields and civic areas).",
        ),
    )


SOURCES: dict[str, Source] = {
    # Regional terrain: INEGI Continuo de Elevaciones Mexicano 3.0 (15 m native, resampled to 64 m BH01).
    "inegi-cem3-19": Source(
        name="INEGI, Continuo de Elevaciones Mexicano 3.0 (CEM 3.0), Nuevo León, 15 m",
        url="https://www.inegi.org.mx/app/geo2/elevacionesmex/DownloadFile.do?file=CEM_V3_20170619_R15_E19_TIF.zip&res=15&entidad=19",
        terms=INEGI_TERMS,
        terms_url=INEGI_TERMS_URL,
        credit="Fuente: INEGI, Continuo de Elevaciones Mexicano 3.0, Nuevo León, 15 m. Reproyección y remuestreo propios. No INEGI endorsement.",
        sha256={"cem3.zip": "1b8357dadc41dbe9f928181e090623b3f8780f875d5e4d5425b7a9bb0e631afa"},
        category="terrain",
        default_use="Primary 15 m regional elevation grid across Nuevo León, resampled to 64 m BH01 terrain.",
    ),
    "inegi-cem3-05": Source(
        name="INEGI, Continuo de Elevaciones Mexicano 3.0 (CEM 3.0), Coahuila, 15 m",
        url="https://www.inegi.org.mx/app/geo2/elevacionesmex/DownloadFile.do?file=CEM_V3_20170619_R15_E05_TIF.zip&res=15&entidad=05",
        terms=INEGI_TERMS,
        terms_url=INEGI_TERMS_URL,
        credit="Fuente: INEGI, Continuo de Elevaciones Mexicano 3.0, Coahuila, 15 m. Reproyección y remuestreo propios. No INEGI endorsement.",
        sha256={"cem3-05.zip": "7c87474ea29ebacb39fca228f4cb672b65c569a93a357658277b369dd2588255"},
        category="terrain",
        default_use="Western mosaic fill along the Nuevo León–Coahuila border where E19 is NoData, aligned onto E19 native centers.",
    ),
    # Municipal vectors, street axes, service points and establishment identity checks.
    "inegi-mg-19-2025": Source(
        name="INEGI, Marco Geoestadístico, Encuesta Intercensal 2025, Nuevo León",
        url="https://www.inegi.org.mx/contenidos/productos/prod_serv/contenidos/espanol/bvinegi/productos/geografia/marcogeo/794551196649/19_nuevoleon.zip",
        terms=INEGI_TERMS,
        terms_url=INEGI_TERMS_URL,
        credit="Fuente: INEGI, Marco Geoestadístico, Encuesta Intercensal 2025, Nuevo León. Adapted by Tiltshift for approximate landmark placement. No INEGI endorsement.",
        sha256={"19_nuevoleon.zip": "e0543ec80cdf6fb9741ffc23c77e88a84e7a3b2ce258b4c717ce0a9666f71ee9"},
        category="vector",
        default_use="Street axes (19e), service points (19sip), urban blocks (19m), parks/water (19sia) and infrastructure lines (19sil). No block is used as a building.",
    ),
    "inegi-denue-19-2026-11": Source(
        name="INEGI, Directorio Estadístico Nacional de Unidades Económicas (DENUE), Nuevo León, noviembre 2026",
        url="https://www.inegi.org.mx/contenidos/masiva/denue/denue_19_csv.zip",
        terms=INEGI_TERMS,
        terms_url=INEGI_TERMS_URL,
        credit="Fuente: INEGI, Directorio Estadístico Nacional de Unidades Económicas, Nuevo León, noviembre 2026. Adapted by Tiltshift for approximate landmark placement. No INEGI endorsement.",
        sha256={"denue_19_csv.zip": "c74f5cae5baa22ee8223c3a07dc5a761ba3e96f2c38e545b3e38c5e824f57d07"},
        category="vector",
        default_use="Establishment name and street address identity checks. Frontage pins are not used as fitted building centers.",
    ),
    "inegi-rnc-2025": Source(
        name="INEGI, Red Nacional de Caminos (RNC) 2025",
        url="https://www.inegi.org.mx/contenidos/productos/prod_serv/contenidos/espanol/bvinegi/productos/geografia/caminos/2025/794551163030_gpk.zip",
        terms=INEGI_TERMS,
        terms_url=INEGI_TERMS_URL,
        credit="Fuente: INEGI, Red Nacional de Caminos 2025. Local projections and comparisons by Tiltshift. No INEGI endorsement.",
        sha256={"794551163030_gpk.zip": "f6cb5dcb5d52b29461146830edc6050ac7e0022ba7d81558995629547c96ed6e"},
        category="roads",
        default_use="Regional road axes, bridge approaches, divided carriageways and independent crossing clearance comparisons.",
    ),
    # Contextual building outlines and 2023 height/presence estimates (CC BY 4.0).
    "open-buildings-867": Source(
        name="Google Research, Open Buildings v3, S2 tile 867",
        url="https://storage.googleapis.com/open-buildings-data/v3/polygons_s2_level_4_gzip/867_buildings.csv.gz",
        terms=CC_BY_4,
        terms_url=CC_BY_4_URL,
        credit="Google Research, Open Buildings v3, tile 867 (CC BY 4.0). Filtered and adapted building outlines for 3D display. https://sites.research.google/gr/open-buildings/",
        sha256={"867_buildings.csv.gz": "c8d9937b8d0b37f0f15c12fd0f111dbb25eb281138101d6421a60396cade143c"},
        category="buildings",
        default_use="Contextual background roof footprints across Greater Monterrey, cross-checked against INEGI and Temporal heights. Excluded from authored landmark geometry.",
    ),
    "open-buildings-temporal-87-2023-manifest": Source(
        name="Google Research, Open Buildings 2.5D Temporal v1, June 2023 manifest 87_EPSG_32614",
        url="https://storage.googleapis.com/open-buildings-temporal-data/v1/manifests/87_EPSG_32614_2023_06_30.json",
        terms=CC_BY_4,
        terms_url=CC_BY_4_URL,
        credit="Google Research, Open Buildings Temporal 2023. CC BY 4.0. Adapted height predictions for 3D display. Contains modified Copernicus Sentinel data 2023.",
        sha256={"87_EPSG_32614_2023_06_30.json": "aa08431ff8872a5bd889c2ddbad9d55582333c64a929a27e8e13b1c13da47398"},
        category="buildings",
        default_use="Published EPSG:32614 manifest indexing June 2023 building_height and building_presence GeoTIFF tiles (prefix 86) over Greater Monterrey.",
    ),
    "open-buildings-temporal-8662c-2023": Source(
        name="Google Research, Open Buildings 2.5D Temporal v1, Monterrey tile 8662c, 2023",
        url=f"{_TEMPORAL_TILE_BASE}/tile_in1W4gABjiE.tif",
        terms=CC_BY_4,
        terms_url=CC_BY_4_URL,
        credit="Google Research, Open Buildings 2.5D Temporal v1, 8662c, 2023 (CC BY 4.0). Height and presence estimates adapted for illustrative placement. https://sites.research.google/gr/open-buildings/temporal/",
        sha256={"tile_in1W4gABjiE.tif": "8bf7411fed3369c6041b42a4383a7abdedeb9b82ae301fbab2f33e76cb0647d0"},
        category="buildings",
        default_use="Central Monterrey June 2023 numerical height and presence bands (EPSG:32614) for post-2017 structures and regional corroboration.",
    ),
    "open-buildings-temporal-8662c-2023-west": Source(
        name="Google Research, Open Buildings 2.5D Temporal v1, Monterrey tile 8662c, 2023, West",
        url=f"{_TEMPORAL_TILE_BASE}/tile_2zXsb-BTGbs.tif",
        terms=CC_BY_4,
        terms_url=CC_BY_4_URL,
        credit="Google Research, Open Buildings 2.5D Temporal v1, 8662c, West, 2023 (CC BY 4.0). Height and presence estimates adapted for illustrative placement. https://sites.research.google/gr/open-buildings/temporal/",
        sha256={"tile_2zXsb-BTGbs.tif": "d690fa4fe9fa05e8069ce14417046022a5b5d53202695e8c63e7dcc621c01960"},
        category="buildings",
        default_use="Western Monterrey / Santa Catarina June 2023 numerical height and presence bands (EPSG:32614).",
    ),
    "open-buildings-temporal-8662c-2023-santiago": Source(
        name="Google Research, Open Buildings 2.5D Temporal v1, Monterrey tile 8662c, 2023, Santiago",
        url=f"{_TEMPORAL_TILE_BASE}/tile_EzHRxWJqwSM.tif",
        terms=CC_BY_4,
        terms_url=CC_BY_4_URL,
        credit="Google Research, Open Buildings 2.5D Temporal v1, 8662c, Santiago, 2023 (CC BY 4.0). Height and presence estimates adapted for illustrative placement. https://sites.research.google/gr/open-buildings/temporal/",
        sha256={"tile_EzHRxWJqwSM.tif": "38d0fc6f25db9d4702610f78d26f3fd2d9f5329a95343000f42bad87e419432f"},
        category="buildings",
        default_use="Santiago June 2023 numerical height and presence bands (EPSG:32614).",
    ),
    # Regional land cover (same tile and digest pinned in compiler/us_cover_sources.json).
    "esa-worldcover-n24w102": Source(
        name="ESA WorldCover 10 m 2021 v200, N24W102 (Zanaga et al., 2022)",
        url="https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N24W102_Map.tif",
        terms=CC_BY_4,
        terms_url=CC_BY_4_URL,
        credit="© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium",
        sha256={
            "ESA_WorldCover_10m_2021_v200_N24W102_Map.tif": "ba85fd3eb6fffed0b2a0d3917098d707bdf8d01fbeedecceae48167df78b55b1"
        },
        category="landcover",
        default_use="Broad vegetation and wooded mountain cover context at 8 m regional sampling; trees are illustrative.",
    ),
}

# 7 INEGI 1:50,000 topographic vector sheets used in the metropolitan survey.
for _key, _source in (
    _inegi_topo(
        "G14C15",
        2021,
        "Conjunto de Datos Vectoriales de Información Topográfica G14C15 (Hidalgo) Escala 1:50 000, 2021",
        "889463855606_s.zip",
        "b997fae63324b96a210238d9c1a5fdb760465e02a90d0ec3ab0c5736328f4f85",
    ),
    _inegi_topo(
        "G14C16",
        2019,
        "Conjunto de Datos Vectoriales de Información Topográfica G14C16 Apodaca escala 1:50 000, 2019",
        "889463833321_s.zip",
        "a91950a18a3c817245a01a09094173f150f098ce4b957c38256bcb7e8b97d534",
    ),
    _inegi_topo(
        "G14C17",
        2022,
        "Conjunto de Datos Vectoriales de Información Topográfica G14C17 (Doctor González) a Escala 1:50 000, 2022",
        "889463862185_s.zip",
        "3fdc8484fcfd72a73c5d4dfec193da3ed13120b82bf505afc8d78a528c226a4a",
    ),
    _inegi_topo(
        "G14C25",
        2019,
        "Conjunto de Datos Vectoriales de Información Topográfica G14C25 Garza García escala 1:50 000, 2019",
        "889463831129_s.zip",
        "0c0b2ce0587ea0d782d52ba1cb286ba3da3e0f1d4f7cdcc2e2aec28ba295c230",
    ),
    _inegi_topo(
        "G14C26",
        2021,
        "Conjunto de Datos Vectoriales de Información Topográfica G14C26 (Monterrey) Escala 1:50 000, 2021",
        "889463855613_s.zip",
        "c74a58beb600878c1985e87b46ae92fa5de328581922e3358d94064ff2aab733",
    ),
    _inegi_topo(
        "G14C27",
        2021,
        "Conjunto de Datos Vectoriales de Información Topográfica G14C27 (San Juan) Escala 1:50 000, 2021",
        "889463855620_s.zip",
        "128cf81e5f62a404ea129da767d1515b8fa20a7cd278aac4f7df941a5e1968c8",
    ),
    _inegi_topo(
        "G14C36",
        2019,
        "Conjunto de Datos Vectoriales de Información Topográfica G14C36 Ciudad de Allende escala 1:50 000, 2019",
        "889463832812_s.zip",
        "09352368902c4999b2bd7df094d875d3e7be23d6eb6db0ec949aa0680c9ee81c",
    ),
):
    SOURCES[_key] = _source

# 12 paired INEGI 1.5 m MDS/MDT sheets covering urban Greater Monterrey.
for _pair in (
    (
        "G14C15D4",
        2021,
        "889463851264_t.zip",
        "467bf09756f4b61702a6f084a704ea59cd41433b09191f7aa49626e8dc4b40cd",
        "terreno",
        "889463852742_t.zip",
        "0a5cb95c2699abf6a6b2e89bdd83856a3d541006977e045ec07bdb63bee87204",
    ),
    (
        "G14C16D3",
        2021,
        "889463851295_t.zip",
        "20eb3c31beb7cdfdecdedf321e2d3a5de453498283c76e916407b41c7d2d3d6d",
        "terreno",
        "889463852773_t.zip",
        "557003f163e428212522af7d0328b77bb98d7093551cabb3e6c52c05d60ce211",
    ),
    (
        "G14C16E3",
        2020,
        "889463845843_t.zip",
        "afcc92cf47f926be02ebd28e8896846553e2ff0d1382d96de226905b2ad49216",
        "terreno",
        "889463849223_t.zip",
        "ab0b838d25b2a6d0e428bb30c6135fe9c4faeba7f4a5fe197b6b6c346eea3a26",
    ),
    (
        "G14C16E4",
        2020,
        "889463845850_t.zip",
        "f5be1b4fefec299d3f3d054e43d8dec0b2042c672779de6e24e9ad48ea8ddb0f",
        "terreno",
        "889463849230_t.zip",
        "745326a2632a12209e4b5a6b020a4a272f3de015a8dc5486b7fde0e74912ca69",
    ),
    (
        "G14C25B4",
        2021,
        "889463851349_t.zip",
        "fde8c61ceac214179bc9ed1ce4bf954df5ce5407fd587b6a01294d34e3eab59e",
        "terreno",
        "889463852827_t.zip",
        "e9f5213956d231b9e54f8ef38ab1af5beec9ef4c649b02a74cc25fc2aad11947",
    ),
    (
        "G14C25C2",
        2021,
        "889463851363_t.zip",
        "f0762beeaf4b3d874ac4d3f7c416edb81b9afef5ee635ebeacb17d6c8e09f2f8",
        "terreno",
        "889463852841_t.zip",
        "a9af292c97d4874382d0616936174f9a4ee1998160c16592c5dd8de53964a1f3",
    ),
    (
        "G14C25C3",
        2021,
        "889463851370_t.zip",
        "423662e561805b1f276454de1f9bd9f882baa1b7e5aca7d719993c305fca9a26",
        "terreno",
        "889463852858_t.zip",
        "8f1d8f8d7e6325518a60d918152d7d0e53d9b3b6d876412dd9f92aacfb92e1bd",
    ),
    (
        "G14C25C4",
        2021,
        "889463851387_t.zip",
        "a74dd885d3ac317fc6c9d29abf7aa98229d84e94c44bd84a22e9a2199353b91a",
        "terreno",
        "889463852865_t.zip",
        "1b6891904cbcc60f6ac94e31ac2d14ee2336718db6123fe82edf9e7a68c7e463",
    ),
    (
        "G14C26A1",
        2026,
        "794551174241_t.zip",
        "a272f8d2604f98263571974e16676eb8ed754bad4e9e85ce6fef419842fd166c",
        "terreno",
        "794551182949_t.zip",
        "c67014d6b20edf4aa2ff00cf28ea5d5afa993ce145c9760e2ecd0f5bc56d87d2",
    ),
    (
        "G14C26A3",
        2026,
        "794551174265_t.zip",
        "9454677b2e99eb2bb8f1d492b626964231729300fe569786bf42c300e4115c62",
        "terreno",
        "794551182963_t.zip",
        "8b9dba9283199a44b955524de9ac3bbbec6c3124063fda41fe1c617d0a2724b1",
    ),
    (
        "G14C26A4",
        2026,
        "794551174272_t.zip",
        "bf6fb2401633c021864d4a6ab641e94953c195735e770fc89c4ec987c04ade57",
        "terreno",
        "794551182970_t.zip",
        "1154057040e0d2c659eb8d12bc86f1dc7067112ae5a1384b7bcd6fa52ba971ec",
    ),
    (
        "G14C26C3",
        2025,
        "794551134160_t.zip",
        "02b36c0f8312d9e613967ef9a81f047e3b49e75de280c8c89685a43c9bc9d9c2",
        "Terreno",
        "794551141595_t.zip",
        "7456d1a4583d39e0a8511c9cbe7a6b8f8f688fea57c73ad4c4cb1a58f11cc078",
    ),
):
    SOURCES.update(_inegi_1_5m_pair(*_pair))

# 3 paired INEGI 5 m LiDAR sheets used for multi-epoch elevation checks on sloped landmarks.
for _pair in (
    (
        "G14C25C4",
        2007,
        "702825404307_as.zip",
        "1b6cd6dc0c49a4723dc9d79e51f1a082f32d15efc9a61a49b407255a21dcfdf5",
        "702825404321_as.zip",
        "e9ab0584d9aaa811761525195ee042d2c60a3ee51acca260e4da262ba2a2174b",
    ),
    (
        "G14C26A3",
        2007,
        "702825404901_as.zip",
        "5c2300a91a26d7d307fe4589209b1e8626e78c760467c02094dedecc05bc71d2",
        "702825404925_as.zip",
        "d560ab488b5adf3590c28cb094b471637b564e6688d6ac4eb0f4974e4dec6d02",
    ),
    (
        "G14C36B4",
        2008,
        "702825421915_as.zip",
        "af557d0897a90d2d1f7189b3e9ae71f5b3431e88a6f694cdba70b03efe4b607b",
        "702825421939_as.zip",
        "2de65e5c690e09e939dea749b001f5121e373011b39f5f47dab85f92615a0c45",
    ),
):
    SOURCES.update(_inegi_5m_pair(*_pair))

ELEVATION_1_5M_SHEETS = (
    "G14C15D4",
    "G14C16D3",
    "G14C16E3",
    "G14C16E4",
    "G14C25B4",
    "G14C25C2",
    "G14C25C3",
    "G14C25C4",
    "G14C26A1",
    "G14C26A3",
    "G14C26A4",
    "G14C26C3",
)
LIDAR_5M_SHEETS = ("G14C25C4", "G14C26A3", "G14C36B4")


# The basemap can be compiled without the auxiliary landmark snapshots.
BASE_SOURCE_KEYS = tuple(SOURCES)

# Only these extra layers are used by the in-frame standalone models. Their
# grants, credits and hashes are pinned in the project's reviewed lot register.
LOT_SOURCE_KEYS = (
    "inegi-lidar-mds-g14c27e3",
    "inegi-lidar-mdt-g14c27e3",
    "open-buildings-temporal-86634-2023-san-juan",
    "inegi-lidar-mds-g14c15b2",
    "inegi-lidar-mds-g14c15d4",
    "inegi-lidar-mds-g14c16d3",
    "inegi-lidar-mds-g14c25c3",
    "inegi-lidar-mds-g14c26a1",
    "inegi-lidar-mds-g14c26a4",
    "inegi-lidar-mds-g14c27d1",
    "inegi-lidar-mdt-g14c15b2",
    "inegi-lidar-mdt-g14c15d4",
    "inegi-lidar-mdt-g14c16d3",
    "inegi-lidar-mdt-g14c25c3",
    "inegi-lidar-mdt-g14c26a1",
    "inegi-lidar-mdt-g14c26a4",
    "inegi-lidar-mdt-g14c27d1",
    "inegi-mds-g14c16d2",
    "inegi-mdt-g14c16d2",
    "open-buildings-temporal-8662c-2023-abasolo",
    "open-buildings-temporal-8662c-2023-cadereyta",
    "open-buildings-temporal-8662c-2023-garcia",
    "open-buildings-temporal-8662c-2023-hidalgo",
    "open-buildings-temporal-8662c-2023-northeast",
)


# These three inputs were reviewed specifically for Estación San Juan.
# Preserve the limits of the measurements when regenerating the register.
_LOT_USES = {
    "inegi-lidar-mds-g14c27e3": (
        "Surface for the independent 2008 LiDAR height comparison. Use as coarse historical context "
        "only."
    ),
    "inegi-lidar-mdt-g14c27e3": (
        "Bare earth for the independent 2008 LiDAR height comparison. Use as coarse historical "
        "context only."
    ),
    "open-buildings-temporal-86634-2023-san-juan": (
        "Independent estimate of extant roof, alignment, occupied ends and general height. The "
        "approximately 4 m resolution does not determine individual posts or openings. No image or "
        "basemap used in the fit."
    ),
}


def _add_lot_sources() -> None:
    catalog = json.loads(Path(__file__).with_name("lot_surveys.json").read_text())
    for key in LOT_SOURCE_KEYS:
        city, entry = catalog[key]
        if city != "monterrey" or key in SOURCES:
            raise ValueError(f"Invalid auxiliary Monterrey layer: {key}")
        SOURCES[key] = Source(
            entry["name"], entry["url"], entry["terms"], entry["termsUrl"],
            entry["credit"], entry["sha256"], "landmark-survey",
            _LOT_USES.get(key, "Verify landmark placement and dimensions from the original lot survey."),
        )


_add_lot_sources()


def sources_by_category(category: str) -> dict[str, Source]:
    """Return pinned Monterrey sources matching a category tag."""
    return {k: v for k, v in SOURCES.items() if v.category == category}
