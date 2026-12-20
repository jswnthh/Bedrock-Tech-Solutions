The About illustration uses the vanilla relay export from [Hairline](https://github.com/lucasmarkes/hairline) 0.5.1 (MIT). Django serves it locally without a Node build step.

To rebuild in a temporary directory, run the following and copy relay.js and package/LICENSE here.

```sh
npm pack --ignore-scripts @lucasmarkes/hairline@0.5.1
tar -xzf lucasmarkes-hairline-0.5.1.tgz
echo "export { relay } from './package/dist/index.js';" > about.js
npx esbuild@0.21.5 about.js --bundle --format=esm --minify --banner:js='/*! @lucasmarkes/hairline 0.5.1 | MIT | See LICENSE */' --outfile=relay.js
```
