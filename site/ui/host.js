// Both renderers share the bundled host. The SDK chooses the backend.
{
  const query=new URLSearchParams(location.search)
  // A retry needs a fresh module graph. WebKit may reuse the original
  // module even after its evaluation failed and the page was reloaded.
  const retry=query.has('retry3d'),version=retry?'?retry='+Date.now():''
  if(retry){
    const url=new URL(location.href)
    url.searchParams.delete('retry3d')
    history.replaceState(null,'',url)
  }
  const imports={'@tiltshift-maps/sdk':'./map.js'+version,'maplibre-gl':'./maplibre-webgpu/maplibre-gl.mjs'+version}
  const map=document.createElement('script')
  map.type='importmap'
  map.textContent=JSON.stringify({imports})
  document.head.append(map)
  // The explorer shows a preview first and loads these after it.
  if(!retry&&!query.has('scene')&&document.currentScript.dataset.preload!==undefined)for(const href of Object.values(imports)){
    const link=document.createElement('link')
    link.rel='modulepreload'
    link.href=href
    link.fetchPriority='low'
    document.head.append(link)
  }
}
