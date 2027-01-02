function instantiate(module) {
    const empty = (count, bytes) => {
        const view = new DataView(api.memory.buffer);
        view.setUint32(count, 0, true);
        view.setUint32(bytes, 0, true);
        return 0;
    };
    const wasi = {
        fd_prestat_get: () => 8,
        args_sizes_get: empty,
        environ_sizes_get: empty,
        random_get: (address, size) => {
            crypto.getRandomValues(new Uint8Array(api.memory.buffer, address, size));
            return 0;
        },
        proc_exit: (code) => { throw new Error(`Frame module exited with code ${code}`); }
    };
    for (const entry of WebAssembly.Module.imports(module)) {
        if (entry.module !== 'wasi_snapshot_preview1' || entry.kind !== 'function') throw new Error('Unexpected frame module import');
        wasi[entry.name] ??= () => 52;
    }
    const api = new WebAssembly.Instance(module, {wasi_snapshot_preview1: wasi}).exports;
    api._initialize?.();
    return api;
}

try {
    const modules = {};
    if (!new URLSearchParams(location.search).has('noFTLC')) {
        for (const [key, value] of Object.entries(bytes)) {
            modules[key] = new WebAssembly.Module(Uint8Array.from(atob(value), c => c.charCodeAt(0)));
        }
    }
    globalThis.__tiltshiftTrial = {modules, pass: modules.passes && instantiate(modules.passes),
        tiles: modules.tiles && instantiate(modules.tiles), labels: modules.labels && instantiate(modules.labels)};
} catch (error) {
    console.warn('FTLC trial unavailable', error);
    globalThis.__tiltshiftTrial = {modules: {}};
}
