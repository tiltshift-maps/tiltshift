// Diagnostic mode only. Both matchers see the same resident batches and
// source geometry. Restore TS cache flags before the reference pass.
export function verify(match,record){
  let expected;
  return {
    match(shapes,...args){
      const state=[];
      for(const parts of shapes.values())for(const part of parts)state.push([part,part.hidden,part.detail]);
      const start=performance.now();
      const result=match(shapes,...args);
      const cost=performance.now()-start;
      if(!result)throw Error('Unexpected matcher fallback');
      for(const [part,hidden,detail] of state){part.hidden=hidden;part.detail=detail;}
      expected={...result,cost,start:performance.now()};
      return undefined;
    },
    compare(hidden,walls){
      const ms=performance.now()-expected.start;
      if(hidden.length!==expected.hidden.length||hidden.some((id,i)=>id!==expected.hidden[i])||
          walls.length!==expected.walls.length||walls.some((wall,i)=>wall!==expected.walls[i])){
        throw Error('Building visibility or retained walls diverged');
      }
      record?.(expected.cost,ms,hidden.length,walls.length);
    }
  };
}
