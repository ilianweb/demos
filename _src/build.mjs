import { build } from 'esbuild';
const common = { bundle: true, minify: true, format: 'esm', target: ['es2020', 'safari15'], legalComments: 'none', logLevel: 'warning' };
await build({ ...common, entryPoints: ['scene.js'], outfile: '../_lib/scene.js' });
await build({ ...common, entryPoints: ['vitrine.js'], outfile: '../_lib/vitrine.js' });
await build({ ...common, entryPoints: ['site.js'], outfile: '../_lib/site.js' }).catch(() => {});
