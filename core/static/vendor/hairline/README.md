The About illustration uses the vanilla relay export from [Hairline](https://github.com/lucasmarkes/hairline) 0.5.1 (MIT). Django serves it locally without a Node build step.

To rebuild in a temporary directory, run the following and copy relay.js and package/LICENSE here.

```sh
npm pack --ignore-scripts @lucasmarkes/hairline@0.5.1
tar -xzf lucasmarkes-hairline-0.5.1.tgz
# Shorten the tour and node transition durations by 15%.
sed -e 's/var TRAVEL = 900;/var TRAVEL = 765;/' \
    -e 's/var DWELL = 1200;/var DWELL = 1020;/' \
    -e 's/var REST = 1800;/var REST = 1530;/' \
    -e 's/var UP3 = 700, DOWN3 = 1500;/var UP3 = 595, DOWN3 = 1275;/' \
    package/dist/index.js > relay-source.js
echo "export { relay } from './relay-source.js';" > about.js
npx esbuild@0.21.5 about.js --bundle --format=esm --minify --banner:js='/*! @lucasmarkes/hairline 0.5.1 | MIT | See LICENSE */' --outfile=relay.js
```
