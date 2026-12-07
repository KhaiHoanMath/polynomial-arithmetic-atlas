// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Authored updates are build inputs. Only their rendered HTML enters dist/.
import {readFile} from 'node:fs/promises';

const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const plain=s=>String(s).replace(/<[^>]*>/g,' ').replace(/\\[\[\]()]/g,' ').replace(/\s+/g,' ').trim();
const once=(html,pattern,replacement,label)=>{
  const matches=[...html.matchAll(new RegExp(pattern.source,pattern.flags.includes('g')?pattern.flags:pattern.flags+'g'))];
  if(matches.length!==1)throw Error(`Expected one ${label}; found ${matches.length}`);
  return html.replace(pattern,replacement);
};
function insertSection(html,section){
  const marker=html.includes('<section id="comments"')?'<section id="comments"':'</main>';
  return html.replace(marker,section+marker);
}

export async function applyNamedUpdates({root,pages,titles,layout,math,siteURL}){
  const folder=new URL('content/named-updates/2026-12-07/',root);
  const update=JSON.parse(await readFile(new URL('entries.json',folder),'utf8'));
  const page='named-polynomials/notes/continuation-2026-12-07.html';
  const title='Prime-power Padé polynomials, Stern towers and further exact groups';
  const chapterCount=Object.keys(pages).filter(file=>/^named-polynomials\/notes\/[^/]+\.html$/.test(file)).length+1;
  let catalogue=pages['named-polynomials.html']();
  for(const row of update.entries){
    if(!/^[a-z0-9-]+$/.test(row.id))throw Error('Invalid update entry ID');
    const pattern=new RegExp(`<article\\b[^>]*\\bid="item-${row.id}"[^>]*>[\\s\\S]*?<\\/article>`,'g');
    catalogue=once(catalogue,pattern,article=>{
      for(const [key,label]of [['irreducibility','Irreducibility / factorization'],['galois','Galois group']]){
        if(!row[key])continue;
        const result=new RegExp(`(<div class="named-result"><h3>${label}<\\/h3><span[^>]*>[^<]*<\\/span><p>)[\\s\\S]*?(<\\/p><\\/div>)`);
        article=once(article,result,(_,a,b)=>a+math(row[key])+b,`${row.id} ${label}`);
      }
      if(row.note){
        if(article.includes('<p class="named-note">'))article=once(article,/(<p class="named-note">)[\s\S]*?(<\/p>)/,(_,a,b)=>a+math(row.note)+b,`${row.id} note`);
        else article=once(article,/<div class="named-entry-footer">/,x=>x+`<p class="named-note">${math(row.note)}</p>`,`${row.id} footer`);
      }
      article=once(article,/(<summary>Contribution and attribution<\/summary><p>)[\s\S]*?(<\/p>)/,(_,a,b)=>a+math(row.attribution)+b,`${row.id} attribution`);
      article=once(article,/(<p class="named-proof-links">)[\s\S]*?(<\/p>)/,whole=>whole.replace('</p>',' · '+row.sections.map(s=>`<a href="${page}#${s.id}">${esc(s.title)}</a>`).join(' · ')+'</p>'),`${row.id} proof links`);
      article=once(article,/(<p><strong>Review record:<\/strong>)[\s\S]*?(<\/p>)/,(_,a,b)=>a+' Proof audited. '+math(row.review)+b,`${row.id} review`);
      article=article.replace(/data-review="[^"]*"/,'data-review="Proof audited"');
      article=article.replace(/data-contribution="([^"]*)"/,(_,old)=>{
        const categories=JSON.parse(old.replaceAll('&quot;','"').replaceAll('&amp;','&'));
        if(!categories.includes('Proof in these notes'))categories.push('Proof in these notes');
        return `data-contribution="${esc(JSON.stringify(categories))}"`;
      });
      if(!article.includes('>Proof in these notes</span>'))article=article.replace('<div class="named-attribution">','<div class="named-attribution"><span class="named-status status-proved">Proof in these notes</span>');
      article=article.replace(/data-search="([^"]*)"/,(_,old)=>`data-search="${old} ${esc(plain([row.irreducibility,row.galois,row.note].filter(Boolean).join(' ')))}"`);
      // Broad family statuses retain their unresolved parameter ranges.
      return article;
    },row.id);
  }
  catalogue=catalogue.replace(/\d+ proof chapters/,`${chapterCount} proof chapters`);
  pages['named-polynomials.html']=()=>catalogue;

  const bodies=await Promise.all(update.proofFiles.map(file=>{
    if(!/^[a-z-]+\.html$/.test(file))throw Error('Invalid proof input filename');
    return readFile(new URL(file,folder),'utf8');
  }));
  for(const [i,body]of bodies.entries()){
    const delimiters=body.match(/\\[\[\]()]/g)??[];
    let expected=null;
    for(const token of delimiters){
      if(expected===null&&(token==='\\['||token==='\\('))expected=token==='\\['?'\\]':'\\)';
      else if(token===expected)expected=null;
      else throw Error(`Unbalanced mathematical delimiters in ${update.proofFiles[i]}`);
    }
    if(expected!==null)throw Error(`Unclosed mathematical expression in ${update.proofFiles[i]}`);
  }
  const headings=[...bodies.join('\n').matchAll(/<h2 id="([^"]+)">([\s\S]*?)<\/h2>/g)];
  const contents=`<section class="page-banner"><div class="container"><p class="eyebrow">Proof notes · 7 December 2026</p><h1>${title}</h1><p class="page-summary">Complete proofs for the parameter ranges stated below, with primary-source attribution and exact finite certificates.</p></div></section><div class="container narrow page-content"><nav class="named-note-toc" aria-label="Chapter contents"><h2>Contents</h2><ol>${headings.map(([,id,label])=>`<li><a href="#${id}">${label}</a></li>`).join('')}</ol></nav><div class="prose-page named-proof-body">${bodies.join('\n')}</div><section class="named-related"><h2>Catalogue entries</h2><ul>${update.entries.map(r=>`<li><a href="../../named-polynomials.html#item-${r.id}">${esc(r.title)}</a></li>`).join('')}</ul></section><p><a href="../proofs.html">All proof chapters</a></p></div>`;
  const description='Exact Galois groups for Stern dyadic towers, prime-power Padé polynomials, and further arithmetic and geometric ranges.';
  const canonical=esc(new URL(page,siteURL).href);
  const metadata=`<link rel="canonical" href="${canonical}"><meta property="og:type" content="website"><meta property="og:site_name" content="Polynomial Arithmetic Atlas"><meta property="og:title" content="${esc(title)} · Polynomial Arithmetic Atlas"><meta property="og:description" content="${esc(description)}"><meta property="og:url" content="${canonical}">`;
  const rendered=layout({title,description,content:math(contents),base:'../../',active:'named'}).replace('</head>',metadata+'</head>');
  pages[page]=()=>rendered;
  titles[page]=title;

  const summary=`<section class="container narrow page-content"><h2>Further proved ranges · 7 December 2026</h2><p>${math(update.summary)}</p><ul>${update.entries.map(r=>`<li><a href="../named-polynomials.html#item-${r.id}">${esc(r.title)}</a>: ${math(r.summary)}</li>`).join('')}</ul><p><a href="notes/continuation-2026-12-07.html">Complete statements, proofs and exact certificates</a>.</p><p>The conclusions apply to the displayed parameters. The broader family entries retain their remaining open or partial scopes.</p></section>`;
  for(const name of ['proofs','contributions','review']){
    const file=`named-polynomials/${name}.html`;
    let old=pages[file]();
    if(name==='proofs'){
      old=old.replace(/\b\d+ chapters\b/g,`${chapterCount} chapters`);
      old=once(old,/(<ol class="named-chapter-directory">[\s\S]*?)(<\/ol>)/,(_,a,b)=>a+`<li><span>${chapterCount}</span><a href="notes/continuation-2026-12-07.html">${esc(title)}</a></li>`+b,'proof chapter directory');
    }
    if(name==='review')old=old.replace('The public repository builds the family section from finished HTML; editable catalogue and proof inputs are kept out of the publication branch.','The repository retains the build inputs needed to maintain this edition; the published website contains the rendered pages and display assets.');
    pages[file]=()=>insertSection(old,summary);
  }
  const sources=`<section class="container narrow page-content"><h2>Sources checked for the 7 December continuation</h2><ul>${update.sources.map(s=>`<li><a href="${esc(s.url)}">${esc(s.label)}</a>. ${esc(s.scope)}</li>`).join('')}</ul><p><a href="notes/continuation-2026-12-07.html">Proofs and source comparisons</a>.</p></section>`;
  const sourcePage=pages['named-polynomials/sources.html']().replace(/\b\d+ distinct source URLs/g,'Source URLs');
  pages['named-polynomials/sources.html']=()=>insertSection(sourcePage,sources);
}
