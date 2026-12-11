// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// The public repository contains the finished HTML edition, in ordered fragments.
import {readFile, readdir} from 'node:fs/promises';
import {applyNamedUpdates} from './named-polynomial-updates.mjs';
import {organizeFamilies} from './family-organization.mjs';

const decode=s=>s.replace(/&(#(?:x[\da-f]+|\d+)|lt|gt|amp|quot|apos|nbsp);/gi,(whole,name)=>{
  if(name[0]==='#')return String.fromCodePoint(name[1].toLowerCase()==='x'?parseInt(name.slice(2),16):Number(name.slice(1)));
  return {lt:'<',gt:'>',amp:'&',quot:'"',apos:"'",nbsp:' '}[name.toLowerCase()]??whole;
});

export async function loadNamedPolynomials({root,layout,math,siteURL}){
  const publication=new URL('publication/',root);
  const pages={},titles={};

  async function readDirectory(directory,relative){
    const entries=await readdir(directory,{withFileTypes:true});
    const fragments=[];
    for(const entry of entries.sort((a,b)=>a.name.localeCompare(b.name))){
      if(entry.isSymbolicLink())throw Error('Symbolic link in the HTML edition: '+relative+'/'+entry.name);
      if(entry.isDirectory()){
        if(!/^[a-z0-9-]+$/.test(entry.name))throw Error('Invalid HTML edition directory: '+entry.name);
        await readDirectory(new URL(entry.name+'/',directory),relative?relative+'/'+entry.name:entry.name);
      }else if(entry.isFile()&&/^\d{3}\.html$/.test(entry.name))fragments.push(entry.name);
      else throw Error('Only ordered HTML fragments belong in the public edition: '+relative+'/'+entry.name);
    }
    if(!fragments.length)return;
    if(relative!=='named-polynomials'&&!relative.startsWith('named-polynomials/'))throw Error('Unexpected named-section page: '+relative);
    for(const [i,name]of fragments.entries()){
      if(name!==String(i+1).padStart(3,'0')+'.html')throw Error('Missing or unordered HTML fragment: '+relative+'/'+name);
    }
    const html=(await Promise.all(fragments.map(name=>readFile(new URL(name,directory),'utf8')))).join('');
    if(!/^<!doctype html>/i.test(html)||!/<\/html>\s*$/i.test(html))throw Error('Incomplete HTML page: '+relative);
    const title=html.match(/<title>([\s\S]*?)<\/title>/i)?.[1];
    if(!title)throw Error('Missing HTML page title: '+relative);
    const file=relative+'.html';
    pages[file]=()=>html;
    titles[file]=decode(title).replace(/ · Polynomial Arithmetic Atlas$/,'');
  }

  await readDirectory(publication,'');
  await applyNamedUpdates({root,pages,titles,layout,math,siteURL});
  const organization=await organizeFamilies({root,pages,titles,layout,math,siteURL});
  for(const file of ['named-polynomials.html',...['contributions','proofs','sources','review'].map(name=>'named-polynomials/'+name+'.html')]){
    if(!pages[file])throw Error('Missing finished named-section page: '+file);
  }
  const counts={
    entries:[...pages['named-polynomials.html']().matchAll(/<article\b[^>]*\bdata-named-entry(?=[\s>])/g)].length,
    chapters:organization.proofNotes,
    families:organization.families,
    sourceURLs:[...pages['named-polynomials/sources.html']().matchAll(/<li\b[^>]*\bid="source-\d+"/g)].length
  };
  if(!counts.entries||!counts.chapters||!counts.sourceURLs)throw Error('The finished named-section edition is empty or incomplete.');
  return {pages,titles,counts,organization};
}
