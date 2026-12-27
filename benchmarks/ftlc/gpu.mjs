export * from './src/gpu/index';
import {setMeshModule} from './src/gpu/engine';
import {setDrawModule} from './src/gpu/draw';
import {setCityModule} from './src/gpu/city';

const {modules} = globalThis.__tiltshiftTrial;
if (modules.mesh) setMeshModule(modules.mesh);
if (modules.draw) setDrawModule(modules.draw);
if (modules.city) setCityModule(modules.city);
