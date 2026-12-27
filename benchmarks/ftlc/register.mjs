// Keep the worker beside the engine. Use public exports to opt in before map creation.
export * from './engine.mjs';
import {setResourceModule, setLineUploadModule, setBasemapModule,
  setPassKernel, setCullingModule, setTileMeshKernel} from './engine.mjs';

const {modules, pass} = globalThis.__tiltshiftTrial;
setResourceModule(modules.life, modules.upload);
setLineUploadModule(modules.upload);
setBasemapModule(modules.encoder);
setPassKernel(pass);
setTileMeshKernel(setCullingModule(modules.culling));
