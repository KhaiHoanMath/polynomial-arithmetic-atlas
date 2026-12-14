import {readFile,writeFile} from 'node:fs/promises';
const script='/tmp/atlas-factors-20261214/scripts/named-polynomial-updates.mjs';
let source=await readFile(script,'utf8');
source=source.replaceAll('import.meta.url',JSON.stringify('file://'+script)).replaceAll("from './","from 'file:///tmp/atlas-factors-20261214/scripts/").replace('const editions=[','export const editions=[');
const {editions}=await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'));
await writeFile('/workspace/scratch/b0b7d3d921a9/factor_research/audit/ordered_editions.json',JSON.stringify(editions,null,2));
console.log(editions.length);
