// Static assets take priority. Forward only the explorer's public search fields.
export default {
  async fetch(request){
    const url=new URL(request.url);
    if(request.method!=='GET'||url.pathname!=='/search')return new Response('Not found',{status:404});
    const api=new URL('https://tiltshiftmaps.com/search');
    for(const key of ['q','near'])api.searchParams.set(key,url.searchParams.get(key)??'');
    const result=await fetch(api,{redirect:'manual',signal:AbortSignal.timeout(8000)});
    return new Response(result.body,{status:result.status,headers:{
      'Content-Type':'application/json','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'
    }});
  }
};
