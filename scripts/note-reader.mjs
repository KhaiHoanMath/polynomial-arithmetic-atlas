// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Compose the reader's introduction outside the proof. In particular, none
// of this layer is included in the source-interval and ordered-TeX digests.
import {readFile} from 'node:fs/promises';
import {posix} from 'node:path';
import {typesetLegacy} from './family-typography.mjs';

const boilerplate=/^(?:Complete statements and proofs, with precise parameter ranges and primary-source attribution\.|Statements, exceptions and proofs for [\s\S]+\.|Exact family statement and deduction from the shared proof\.)$/;
const proofKey=p=>p.slug+(p.anchor?'#'+p.anchor:'');

export async function noteReader({root,math,titles},highlights,{esc,notePath,headings,proofBody}){
  const load=async name=>JSON.parse(await readFile(new URL('content/'+name+'.json',root),'utf8'));
  const [edition,applications,groups]=await Promise.all(['note-edition','method-applications','method-guides'].map(load));
  const byId=new Map(applications.map(a=>[a.id,a]));
  // The family organizer subsequently changes the slug and anchor on the
  // same objects. Remember which proof the methods page actually cites.
  const principal=new Set();
  for(const h of highlights){
    const a=byId.get(h.id);
    const p=h.proofs.find(p=>proofKey(p)===a?.proof);
    if(!p)throw Error('No primary method destination for '+h.id);
    principal.add(p);
  }
  const label=value=>typesetLegacy(esc(value),math);
  const link=(href,title)=>`<a href="${esc(href)}">${label(title)}</a>`;

  function contents(prefix,body){
    const old=/<nav class="named-note-toc"[^>]*>[\s\S]*?<\/nav>/.exec(prefix);
    let items=old?.[0].match(/<li>[\s\S]*?<\/li>/g)??[];
    if(items.length<2){
      // Split chapters sometimes begin directly at subsection level.
      // Copy only unlinked headings, never their ids or embedded footnotes.
      const available=headings(proofBody(body).html).filter(h=>h.id&&h.level<=3&&!/<a\b| id=|<sup\b/.test(h.title));
      if(available.length>items.length)items=available.map(h=>`<li><a href="#${esc(h.id)}">${h.title}</a></li>`);
    }
    const list=`<ul>${items.join('')}</ul>`;
    const outline=items.length>6
      ?`<details><summary>Sections in this note (${items.length})</summary>${list}</details>`
      :`<h2>In this note</h2>${list}`;
    const nav=items.length<2?'':`<nav class="named-note-toc" aria-label="Sections in this note">${outline}</nav>`;
    return old?prefix.replace(old[0],()=>nav):prefix+nav;
  }

  function publish(pages,active,routes){
    const info=new Map([...active].map(page=>[page,{results:new Map(),guides:new Map()}]));
    for(const [slug,edit] of Object.entries(edition)){
      if(!info.has(notePath(slug)))throw Error('Unknown edited note '+slug);
      const related=new Set([slug]);
      for(const {slug:target,label} of edit.see??[]){
        if(!label||related.has(target)||!info.has(notePath(target)))throw Error('Invalid companion '+slug+' → '+target);
        related.add(target);
      }
    }
    for(const h of highlights)for(const p of h.proofs){
      const entry=info.get(notePath(p.slug));
      if(!entry)throw Error('Unassigned result proof '+p.slug);
      entry.results.set(h.id,h);
      if(principal.has(p))(entry.primary??=[]).push(byId.get(h.id));
    }
    for(const g of groups)for(const m of g.guides)for(const proof of m.proofs){
      const [slug,anchor='']=proof.target.split('#');
      const page=notePath(slug);
      const dest=routes.get(page+'#'+anchor)?.page??page;
      if(!info.has(dest))throw Error('Unassigned guide proof '+dest);
      info.get(dest).guides.set(m.id,m);
    }
    for(const [page,{results,guides,primary=[]}] of info){
      const slug=posix.basename(page,'.html');
      const edit=edition[slug]??{};
      const html=pages[page]();
      const start=html.search(/<div class="(?:prose-page named-prose )?named-proof-body"/);
      if(start<0)throw Error('Missing published proof '+slug);
      let prefix=html.slice(0,start);
      let rest=html.slice(start);
      prefix=prefix.replace('<body class="inner">','<body class="inner proof-note">');
      if(edit.title){
        const siteTitle=esc(edit.title)+' · Polynomial Arithmetic Atlas';
        prefix=prefix.replace(/<title>[\s\S]*?<\/title>/,()=>`<title>${siteTitle}</title>`)
          .replace(/<meta property="og:title" content="[^"]*">/,()=>`<meta property="og:title" content="${siteTitle}">`)
          .replace(/<h1>[\s\S]*?<\/h1>/,()=>`<h1>${label(edit.title)}</h1>`);
      }
      // A method summary belongs only to its primary proof. For a supporting
      // proof or a chapter used for several results, link the scopes instead.
      const lead=edit.lead??(primary.length===1&&results.size===1?primary[0].use:'');
      prefix=prefix.replace(/<p class="page-summary">([\s\S]*?)<\/p>/g, (original,summary)=>{
        if(!edit.lead&&!boilerplate.test(summary))return original;
        return lead?`<p class="page-summary note-lead">${math(esc(lead))}</p>`:'';
      });
      prefix=prefix.replace(/(<meta (?:name="description"|property="og:description") content=")([^"]*)(">)/g,
        (original,open,text,close)=>boilerplate.test(text)?open+esc(lead||titles[page])+close:original);

      const related=[];
      for(const h of results.values()){
        const a=byId.get(h.id);
        related.push(`<li><span>Result</span>${link('../contributions.html#result-'+h.id,h.title)} · ${link('../../methods.html#application-'+h.id,a.method)}</li>`);
      }
      if(guides.size)related.push(`<li><span>${guides.size===1?'Method':'Methods'}</span>${[...guides.values()].map(m=>link('../../methods.html#method-'+m.id,m.title)).join(' · ')}</li>`);
      if(edit.see)related.push(`<li><span>See also</span>${edit.see.map(p=>link(p.slug+'.html',p.label)).join(' · ')}</li>`);
      if(related.length){
        const list=`<ul>${related.join('')}</ul>`;
        const nav=`<nav class="note-links" aria-label="Related results and proofs">${related.length>3?`<details><summary>Related results and proofs</summary>${list}</details>`:list}</nav>`;
        const trail=/<(nav|p) class="family-breadcrumb"[^>]*>[\s\S]*?<\/\1>/;
        prefix=trail.test(prefix)?prefix.replace(trail,original=>original+nav):prefix+nav;
      }
      // Separate long lists of prerequisites from mathematical notation.
      prefix=prefix.replace(/<p class="note-tools"><strong>Related proofs<\/strong> · (.*?)<\/p>/g,(original,links)=>
        (links.match(/<a /g)??[]).length<3?original:
          `<details class="note-prerequisites"><summary>Related proofs</summary><p>${links}</p></details>`);
      prefix=contents(prefix,rest);
      if(related.length||prefix.includes('family-note-setup')||prefix.includes('<summary>Sections in this note')){
        const opening=rest.slice(0,rest.indexOf('>')+1);
        const existing=opening.match(/\bid="([^"]+)"/)?.[1];
        const trail=/(<(nav|p) class="family-breadcrumb"[^>]*>[\s\S]*?)(<\/\2>)/;
        if(trail.test(prefix)){
          if(!existing)rest=rest.replace('>',' id="note-text">');
          prefix=prefix.replace(trail,(_,begin,tag,end)=>
            `${begin} · <a class="note-skip" href="#${esc(existing??'note-text')}">Skip to text ↓</a>${end}`);
        }
      }
      const rendered=prefix+rest;
      pages[page]=()=>rendered;
    }
  }
  return {edition,publish};
}
