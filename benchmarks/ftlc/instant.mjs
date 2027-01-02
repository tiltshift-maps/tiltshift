export * from './src/instant';
import {installTraversal} from './src/tiles/traversal';
import {installProjection} from './src/labels/projection';
import {setLabelKernel} from './src/labels/pass';
import {setFrameModule} from './src/tiles/frame';

const {modules,pass,tiles,labels} = globalThis.__tiltshiftTrial;
if (tiles) installTraversal(tiles,false);
if (labels) installProjection(labels,false);
setLabelKernel(pass,false);
if (modules['frame-opt']) setFrameModule(modules['frame-opt']);
