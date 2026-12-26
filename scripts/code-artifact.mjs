// Ship the tested site as a Git bundle. Existing static assets already live
// in the reviewed source tree, so the bundle transfers only missing objects.
import {execFileSync} from 'node:child_process'
import {access,mkdtemp,rm} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {basename,join,resolve} from 'node:path'

const site=['.cache/site','.cache/share-index.json','.cache/building-shell.json']
const meshes=['tiles/catalog.json',':(glob)tiles/*/city.json',':(glob)tiles/*/landmarks/*.bkm']
const git=(args,env=process.env,input)=>execFileSync('git',args,{encoding:'utf8',env,input,maxBuffer:16*1024*1024}).trimEnd()

async function codeArtifact(action,bundle,{BASE:base,HEAD:head,TREE:tree}=process.env){
  if(![base,head,tree].every(value=>/^[a-f0-9]{40}$/.test(value)))throw Error('Expected the reviewed parents and tested merge tree')
  bundle=resolve(bundle)
  if(action==='save'){
    if(git(['rev-parse','HEAD^{tree}'])!==tree)throw Error('The checkout differs from the tested tree')
    const folder=await mkdtemp(join(tmpdir(),'site-index-')),ref='refs/tiltshift/'+basename(folder),env={...process.env,GIT_INDEX_FILE:join(folder,'index')}
    try{
      git(['read-tree','--empty'],env)
      git(['add','-f','--',...site,...meshes],env)
      const built=git(['commit-tree',git(['write-tree'],env),'-p',base,'-p',head,'-m','Site for '+tree])
      git(['update-ref',ref,built,''])
      try{
        // The generated tree lives at different paths than the source. Tell
        // pack-objects which reviewed blobs are already available explicitly.
        const have=new Set()
        for(const parent of [base,head]){
          for(const entry of git(['ls-tree','-r','--format=%(objecttype) %(objectname)',parent]).split('\n'))
            if(entry.startsWith('blob '))have.add(entry.slice(5))
        }
        // A checkout without old file versions would download each one just to
        // leave it out. The site was added above, so all its files are here.
        const local=git(['cat-file','--batch-check=%(objectname)'],{...env,GIT_NO_LAZY_FETCH:'1'},[...have].join('\n')+'\n')
          .split('\n').filter(line=>/^[a-f0-9]{40}$/.test(line))
        git(['bundle','create',bundle,ref,'^'+base,'^'+head,'--stdin'],env,local.map(id=>'^'+id).join('\n')+'\n')
      }
      finally{git(['update-ref','-d',ref,built])}
    }finally{await rm(folder,{recursive:true,force:true})}
  }else if(action==='restore'){
    const listing=git(['bundle','unbundle',bundle])
    const [built,name]=listing.split(' ')
    if(!/^refs\/tiltshift\/site-index-[a-zA-Z0-9]+$/.test(name)||!/^[a-f0-9]{40}$/.test(built)||git(['show','-s','--format=%P%n%s',built])!==base+' '+head+'\nSite for '+tree)
      throw Error('Prepared site belongs to different inputs')
    for(const entry of git(['ls-tree','-rz',built]).split('\0').filter(Boolean)){
      const [header,path]=entry.split('\t')
      if(!/^100(?:644|755) blob [a-f0-9]{40}$/.test(header)||!path||!site.includes(path)&&
          !path.startsWith('.cache/site/')&&!/^tiles\/(?:catalog\.json|[a-z0-9-]+\/(?:city\.json|landmarks\/[a-z0-9-]+\.bkm))$/.test(path))
        throw Error('Unexpected entry in the prepared site: '+entry)
    }
    // Restore only ignored build products. Keep both the reviewed index and
    // tracked sources intact. The queue still validates the tree before merge.
    for(const path of [...site,'tiles']){
      if(await access(path).then(()=>true,()=>false))throw Error('Restore requires a fresh checkout: '+path)
    }
    git(['restore','--source='+built,'--worktree','--',...site,'tiles'])
  }else throw Error('Use save or restore')
}
await codeArtifact(process.argv[2],process.argv[3])
