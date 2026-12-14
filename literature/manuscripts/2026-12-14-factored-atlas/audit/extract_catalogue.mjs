import {readFile,readdir,mkdir,writeFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {applyNamedUpdates} from '/tmp/atlas-factors-20261214/scripts/named-polynomial-updates.mjs';
const root=pathToFileURL('/tmp/atlas-factors-20261214/');
const pages={},titles={};
async function walk(dir,relative){
 const entries=await readdir(dir,{withFileTypes:true});
 const files=entries.filter(x=>x.isFile()).map(x=>x.name).sort();
 if(files.length){const html=(await Promise.all(files.map(x=>readFile(new URL(x,dir),'utf8')))).join('');pages[relative+'.html']=()=>html;titles[relative+'.html']=html.match(/<title>(.*?)<\/title>/)?.[1]??relative;}
 for(const e of entries.filter(x=>x.isDirectory()))await walk(new URL(e.name+'/',dir),relative?relative+'/'+e.name:e.name);
}
await walk(new URL('publication/',root),'');
const math=x=>x; const layout=({title,content})=>`<!doctype html><html><head><title>${title}</title></head><body><main>${content}</main></body></html>`;
await applyNamedUpdates({root,pages,titles,layout,math,siteURL:'https://khaihoanmath.github.io/polynomial-arithmetic-atlas/'});
const html=pages['named-polynomials.html']();
await writeFile('/workspace/scratch/b0b7d3d921a9/factor_research/audit/catalogue_after_updates.html',html);
const rows=[...html.matchAll(/(<article\b[^>]*\bdata-named-entry[^>]*>)(.*?)<\/article>/gs)].map(m=>({attrs:Object.fromEntries([...m[1].matchAll(/([\w-]+)="([^"]*)"/g)].map(a=>[a[1],a[2]])),body:m[2]}));
const selected=rows.filter(x=>x.attrs['data-gal']==='Not determined');
await writeFile('/workspace/scratch/b0b7d3d921a9/factor_research/audit/not_determined_records.json',JSON.stringify(selected,null,2));
console.log(JSON.stringify({all:rows.length,notDetermined:selected.length},null,2));
console.log(selected.map(r=>[r.attrs.id,r.attrs['data-irr'],r.attrs['data-outcome']].join('\t')).join('\n'));
