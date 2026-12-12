// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Legacy editions include literal mathematical phrases in prose, headings,
// link labels and bibliographical annotations. Use reviewed whole phrases,
// never an attempt to infer mathematics from arbitrary numbers or variables.
import {readFile} from 'node:fs/promises';
const phrases=JSON.parse(await readFile(new URL('../content/family-typography.json',import.meta.url),'utf8'));
const quote=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
const spellings=new Map();
for(const [key,tex] of Object.entries(phrases)){
  spellings.set(key,tex);
  spellings.set(key.replaceAll('<','&lt;'),tex);
  spellings.set(key.replaceAll('>','&gt;'),tex);
  spellings.set(key.replaceAll('<','&lt;').replaceAll('>','&gt;'),tex);
}
const alternatives=[...spellings.keys()].sort((a,b)=>b.length-a.length).map(quote);
const word=String.raw`[\p{L}\p{N}_^]`;
const literal=new RegExp(`https?://[^\\s<>]+|(?<!${word})(?:${alternatives.join('|')})(?!${word})`,'gu');
const cached=new Map();

function typesetText(text,math){
  return text.replace(literal,original=>{
    const tex=spellings.get(original);
    if(!tex)return original;
    if(!cached.has(tex))cached.set(tex,math(`\\(${tex}\\)`));
    return cached.get(tex);
  });
}

export function typesetLegacy(html,math){
  // Never edit attributes, URLs, code, metadata or the internals of rendered
  // mathematics. Keep unchanged substrings byte identical, including existing
  // annotations used by the interval and formula checks.
  const token=/<!--[\s\S]*?-->|<\/?([a-z][\w:-]*)\b[^>]*>|(?:[^<]|<(?=[(\d]))+/gi;
  let skip='',depth=0,last=0,match;
  const output=[];
  while((match=token.exec(html))){
    const [piece,name]=match;
    if(skip){
      if(name===skip){
        if(piece.startsWith('</')){if(--depth===0)skip='';}
        else if(!piece.endsWith('/>'))depth++;
      }
      continue;
    }
    if(piece.startsWith('<')){
      if(name&&!piece.startsWith('</')&&(/^(?:head|script|style|textarea|code|pre|svg|math|template)$/i.test(name)||
         (name==='span'&&/^<span class="katex(?:-display)?"/.test(piece)))){
        skip=name;depth=1;
      }
      continue;
    }
    if(!piece.trim())continue;
    const result=typesetText(piece,math);
    if(piece!==result){output.push(html.slice(last,match.index),result);last=token.lastIndex;}
  }
  return last?output.join('')+html.slice(last):html;
}
