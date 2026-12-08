import { build } from 'esbuild';
const common = { bundle: true, minify: true, format: 'esm', target: ['es2020', 'safari15'], legalComments: 'none', logLevel: 'warning' };
await build({ ...common, entryPoints: ['vitrine.js'], outfile: '../_lib/vitrine.js' });
await build({ ...common, entryPoints: ['site.js'], outfile: '../_lib/site.js' });
await build({ ...common, entryPoints: ['solo.js'], outfile: '../_lib/solo.js' });
