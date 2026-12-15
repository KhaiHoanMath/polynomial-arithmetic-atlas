// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Family ownership is editorial data. Original proof sources remain immutable;
// the public edition moves each source interval exactly once and routes its IDs.
import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {posix} from 'node:path';
import {parseFragment} from 'parse5';
import {auditContent} from './galois-ii.mjs';
import {typesetLegacy} from './family-typography.mjs';
import {noteReader} from './note-reader.mjs';

const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const decode=s=>String(s).replace(/&(?:amp|lt|gt|quot|#39|nbsp);/g,e=>({'&amp;':'&','&lt;':'<','&gt;':'>','&quot;':'"','&#39;':"'",'&nbsp;':' '}[e]));
const plain=s=>decode(String(s).replace(/<span class="katex-html"[\s\S]*?(?=<\/span>)/g,'').replace(/<[^>]+>/g,' ')).replace(/\s+/g,' ').trim();
const countNoun=(value,singular,plural=singular+'s')=>value===1?singular:plural;
const countMarkup=(value,attribute,singular,plural=singular+'s')=>`<span ${attribute}>${value}</span> <span data-count-label="${esc(singular)}" data-count-plural="${esc(plural)}">${countNoun(value,singular,plural)}</span>`;
const finished=html=>()=>html;
const notePath=slug=>`named-polynomials/notes/${slug}.html`;
const familyPath=id=>`named-polynomials/families/${id}.html`;
const hash=s=>createHash('sha256').update(s).digest('hex');
const expressions=s=>[...s.matchAll(/<annotation encoding="application\/x-tex">([\s\S]*?)<\/annotation>/g)].map(m=>m[1]);
const ids=s=>[...s.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
export const proofFingerprint=s=>hash(s.replace(/\bhref="[^"]*"/g,'href=""').replace(/ data-original-proof-heading hidden aria-hidden="true"/g,'').replace(/<(\/?)(h)[2-6]\b/g,'<$1h'));

// Preserve the former full record's searchable text, including examples,
// references and TeX annotations, without retaining its rendered math on the
// catalogue index. A short-lived HTML tree gives actual textContent semantics.
export function catalogueSearchText(html){
  const text=node=>node.nodeName==='#text'?node.value:(node.childNodes??[]).map(text).join('');
  return text(parseFragment(html));
}

export function elementRange(html,start){
  const opening=html.slice(start).match(/^<([a-z][\w-]*)\b[^>]*>/i);
  if(!opening)throw Error('Expected an element at '+start);
  const tag=opening[1],tokens=new RegExp(`<\\/?${tag}\\b[^>]*>`,'gi');
  tokens.lastIndex=start;let depth=0,m;
  while((m=tokens.exec(html))){
    if(m[0].startsWith('</'))depth--;else if(!m[0].endsWith('/>'))depth++;
    if(depth===0)return {start,openEnd:start+opening[0].length,endStart:m.index,end:tokens.lastIndex,opening:opening[0]};
  }
  throw Error('Unclosed '+tag+' at '+start);
}
export function proofBody(html){
  const m=/<div\b[^>]*class="[^"]*\bnamed-proof-body\b[^"]*"[^>]*>/.exec(html);
  if(!m)throw Error('Missing proof body');
  const r=elementRange(html,m.index);return {...r,html:html.slice(r.openEnd,r.endStart)};
}
export function position(body,section,end=false){
  const key=end?'to':'from',matchKey=key+'Match';
  if(section[matchKey]){
    const re=new RegExp(section[matchKey],'g'),matches=[...body.matchAll(re)];
    if(matches.length!==1)throw Error(`Expected one ${matchKey} ${section[matchKey]}; got ${matches.length} in ${section.note}`);
    return matches[0].index;
  }
  if(section[key]===null||section[key]===undefined)return end?body.length:0;
  const safe=String(section[key]).replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
  const matches=[...body.matchAll(new RegExp(`<[^>]+\\bid="${safe}"[^>]*>`,'g'))];
  if(matches.length!==1)throw Error(`Expected one boundary ${section.note}#${section[key]}; got ${matches.length}`);
  const offset=matches[0].index;
  const wrapper=/<section\b[^>]*>\s*$/.exec(body.slice(0,offset));
  return wrapper?wrapper.index:offset;
}
function metadata(html,page,title,description,siteURL){
  const canonical=esc(new URL(page,siteURL).href);
  return html.replace('</head>',`<link rel="canonical" href="${canonical}"><meta property="og:type" content="website"><meta property="og:site_name" content="Polynomial Arithmetic Atlas"><meta property="og:title" content="${esc(title)} · Polynomial Arithmetic Atlas"><meta property="og:description" content="${esc(description)}"><meta property="og:url" content="${canonical}"></head>`);
}
function pageBuilder(context,page,title,summary,body,eyebrow='Polynomial families'){
  const base='../'.repeat(page.split('/').length-1);
  const content=`<section class="page-banner"><div class="container"><p class="eyebrow">${esc(eyebrow)}</p><h1>${typesetLegacy(esc(title),context.math)}</h1><p class="page-summary">${typesetLegacy(context.math(esc(summary)),context.math)}</p></div></section>${body}`;
  return metadata(context.layout({title,description:plain(summary),content,base,active:'named'}),page,title,plain(summary),context.siteURL);
}
function rebase(html,from,to,routes=new Map(),defaults=new Map()){
  return html.replace(/\bhref="([^"]+)"/g,(whole,raw)=>{
    const href=decode(raw);if(/^(?:[a-z]+:|\/\/|\/)/i.test(href))return whole;
    const [pathPart,fragment='']=href.split('#'),[path,query='']=pathPart.split('?');
    const resolved=path?posix.normalize(posix.join(posix.dirname(from),path)):from;
    const destination=routes.get(resolved+'#'+fragment)??(!fragment?defaults.get(resolved):null)??{page:resolved,anchor:fragment};
    let target=posix.relative(posix.dirname(to),destination.page)||posix.basename(to);
    if(destination.page===to)target='';
    if(query)target+='?'+query;
    if(destination.anchor)target+='#'+destination.anchor;
    return `href="${esc(target||posix.basename(to))}"`;
  });
}
export function familyLinkRewriter(audit){
  const routes=new Map(audit.routes.map(({source,page,anchor})=>[source,{page,anchor}]));
  return (html,page)=>rebase(html,page,page,routes);
}
function headings(body){return [...body.matchAll(/<h([2-6])\b([^>]*)>([\s\S]*?)<\/h\1>/g)].filter(m=>!m[2].includes('data-original-proof-heading')).map(m=>({level:Number(m[1]),id:m[2].match(/\bid="([^"]+)"/)?.[1],title:m[3]}));}
function normalizeHeadings(body){
  // A compound source title is retained for fidelity and old anchors, while the
  // family-specific page title supplies its visible replacement.
  const first=/<h2\b([^>]*)>[\s\S]*?<\/h2>/.exec(body);
  if(first&&!body.slice(0,first.index).replace(/<(?:section|div)\b[^>]*>/g,'').trim())body=body.slice(0,first.index)+body.slice(first.index).replace('<h2','<h2 data-original-proof-heading hidden aria-hidden="true"');
  let previous=1;
  return body.replace(/<h([2-6])\b([^>]*)>([\s\S]*?)<\/h\1>/g,(_,old,attrs,content)=>{const level=Math.min(Number(old),previous+1);previous=level;return `<h${level}${attrs}>${content}</h${level}>`;});
}
function proofContexts(body,boundaries){
  // A family paragraph may lie inside a shared SECTION or list. Re-create only
  // those structural ancestors around it; the exact source stays between the
  // integrity markers, and copied ancestors never create a second source ID.
  const tokens=/<!--[\s\S]*?-->|<\/?([a-z][\w:-]*)\b[^>]*>/gi;
  const voids=new Set(['area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr']);
  const result=new Map(),stack=[];let next=tokens.exec(body);
  for(const boundary of [...new Set(boundaries)].sort((a,b)=>a-b)){
    while(next&&next.index<boundary){
      if(tokens.lastIndex>boundary)throw Error('Proof boundary cuts an HTML tag at '+boundary);
      if(next[1]){
        const tag=next[1].toLowerCase();
        if(!voids.has(tag)&&!next[0].endsWith('/>')){
          if(next[0].startsWith('</')){const old=stack.pop();if(!old||old.tag!==tag)throw Error('Unbalanced source HTML near '+next.index+': '+tag);}
          else stack.push({tag,opening:next[0]});
        }
      }
      next=tokens.exec(body);
    }
    result.set(boundary,{before:stack.map(t=>t.opening.replace(/\s(?:id|aria-labelledby)="[^"]*"/g,'')).join(''),after:[...stack].reverse().map(t=>`</${t.tag}>`).join('')});
  }
  return result;
}
function preservedPart(part,content){
  return `${part.contextBefore??''}<!--family-proof-begin-->${content}<!--family-proof-end-->${part.contextAfter??''}`;
}
function nav(base='../'){
  return `<nav class="named-section-nav" aria-label="Family navigation"><a href="${base}proofs.html">Families and proofs</a><a href="${base}contributions.html#new-results">New results</a><a href="${base}scopes.html">Scope index</a><a href="${base}../named-polynomials.html">Catalogue</a><a href="${base}group-audit.html">Galois review</a><a href="${base}../methods.html">Methods</a></nav>`;
}
function catalogueRecords(html){
  return [...html.matchAll(/<article\b[^>]*\bdata-named-entry[\s\S]*?<\/article>/g)].map(([body])=>{
    const id=body.match(/\bid="item-([^"]+)"/)[1],title=body.match(/<h2\b[^>]*>([\s\S]*?)<\/h2>/)[1].replace(/<a[^>]*>|<\/a>/g,'');
    const results=[...body.matchAll(/<div class="named-result">/g)].map(m=>{const r=elementRange(body,m.index);return body.slice(r.openEnd,r.endStart)});
    const definitionStart=body.indexOf('<div class="named-definition">');
    const definitionRange=definitionStart>=0?elementRange(body,definitionStart):null;
    const definition=definitionRange?body.slice(definitionRange.openEnd,definitionRange.endStart):'';
    return {id,title:plain(title),titleHtml:title,body,definition,results,topic:decode(body.match(/data-topic="([^"]*)"/)?.[1]??''),irr:body.match(/data-irr="([^"]+)"/)?.[1],gal:body.match(/data-gal="([^"]+)"/)?.[1],outcome:decode(body.match(/data-outcome="([^"]*)"/)?.[1]??''),review:decode(body.match(/data-review="([^"]*)"/)?.[1]??''),proofs:[...body.matchAll(/href="(named-polynomials\/notes\/[^"#]+\.html)(?:#([^"]+))?"/g)].map(m=>({page:m[1],anchor:m[2]??''}))};
  });
}
function mergeFamily(map,f){
  f={...f,group:f.group==='basic-hypergeometric'?'q-orthogonal':f.group};
  if(!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(f.id))throw Error('Invalid family ID '+f.id);
  const previous=map.get(f.id);
  if(!previous){map.set(f.id,{...f,primary:[...(f.primary??[])],currentProofs:[...(f.currentProofs??[])],sections:[...(f.sections??[])],applicationNotes:[...(f.applicationNotes??[])],formerHighlights:[...(f.formerHighlights??[])],entryIds:[...(f.entryIds??[])],introHtml:f.introHtml??'',patterns:f.entryPattern?[f.entryPattern]:[],shared:[...(f.shared??[])],notes:[]});return;}
  previous.primary.push(...(f.primary??[]));previous.sections.push(...(f.sections??[]));previous.entryIds.push(...(f.entryIds??[]));
  previous.currentProofs.push(...(f.currentProofs??[]));
  previous.applicationNotes.push(...(f.applicationNotes??[]));
  previous.formerHighlights.push(...(f.formerHighlights??[]));
  if(f.entryPattern)previous.patterns.push(f.entryPattern);
  if(f.currentIntro)previous.introHtml=f.currentIntro;
  if(f.introHtml)previous.introHtml+='\n'+f.introHtml;
  previous.shared.push(...(f.shared??[]));
}
const scopeLabels={'whole-family':'Whole families','finite-exceptions':'Whole families with finitely many exceptions','uniform-classification':'Uniform classifications','major-subfamily':'Substantial subfamilies'};
export const groupTitles={orthogonal:'Classical orthogonal families','q-orthogonal':'Basic hypergeometric families',taylor:'Taylor and factorial sections',arithmetic:'Arithmetic and sparse families',combinatorial:'Combinatorial families',graphs:'Graphs and statistical mechanics',dynamics:'Dynamics and iteration',geometry:'Geometry, elimination and knots','finite-fields':'Finite fields and modular families',random:'Random polynomials and matrices',methods:'Shared proof methods',sources:'Sources and verification'};
const groupDescriptions={
  orthogonal:'Jacobi, Laguerre, Hermite and their classical relatives.',
  'q-orthogonal':'The q-orthogonal families, with their parameter and base restrictions.',
  taylor:'Finite series, factorial sections and their power substitutions.',
  arithmetic:'Sparse polynomials, recurrences, divisor sums and explicit fields.',
  combinatorial:'Symmetric functions, enumerative polynomials and generating functions.',
  graphs:'Tutte, matching and independence polynomials; Ising, Potts and partition functions.',
  dynamics:'Dynatomic polynomials, iterated maps, critical orbits and beta iterates.',
  geometry:'Discriminants, resultants, tensors, elliptic curves and knot A-polynomials.',
  'finite-fields':'Additive polynomials, Moore determinants, modular families and elliptic summation.',
  random:'Random coefficients, random matrices and probabilistic models.',
  methods:'Arguments shared by several polynomial families.'
};

const scopeExplanations={
  'whole-family':'Complete factorization or irreducibility and a determined Galois action throughout the stated family.',
  'finite-exceptions':'A uniform theorem with an explicit finite exceptional set.',
  'uniform-classification':'A classification throughout a specified parameter range, with every case accounted for.',
  'major-subfamily':'A substantial subfamily with a common theorem in all stated degrees.'
};
function resultAliases(h){
  return (h.aliases??[]).map(id=>`<span id="result-${esc(id)}" data-moved-proof="#result-${esc(h.id)}"></span>`).join('');
}
function proofLinks(h,base){
  return h.proofs.map(p=>`<a href="${base}named-polynomials/notes/${p.slug}.html${p.anchor?'#'+p.anchor:''}">${esc(p.label??'Proof')}</a>`).join(' · ');
}
function resultStatements(h,math){
  return `<dl class="family-result-status"><div><dt>Irreducibility / factorization</dt><dd>${math(esc(h.irreducibility))}</dd></div><div><dt>Galois group</dt><dd>${math(esc(h.galois))}</dd></div></dl>`;
}
function highlightMarkup(highlights,{base='',compact=false,math,asDetails=false,families,byMember}={}){
  const grouped=new Map();
  for(const h of highlights){
    const family=families.get(h.family),topic=byMember.get(h.family)?.group??family.group??'arithmetic';
    if(!grouped.has(topic))grouped.set(topic,new Map());
    const members=grouped.get(topic);
    if(!members.has(h.family))members.set(h.family,{family,items:[]});
    members.get(h.family).items.push(h);
  }
  const groups=Object.keys(groupTitles).filter(id=>grouped.has(id)).map(id=>({
    id,families:[...grouped.get(id).values()].sort((a,b)=>a.family.title.localeCompare(b.family.title,'en'))
  }));
  for(const group of groups)group.items=group.families.flatMap(f=>f.items);
  const jumps=groups.map(g=>`<a href="#results-${g.id}">${groupTitles[g.id]} <span>${g.items.length}</span></a>`).join('');
  const card=h=>{
    const entries=h.entryIds.map((id,i)=>`<a href="${base}named-polynomials.html#item-${id}">Catalogue${h.entryIds.length>1?' '+(i+1):''}</a>`).join(' · ');
    const href=`${base}named-polynomials/families/${h.family}.html#result-${h.id}`;
    const search=[families.get(h.family).title,h.family,h.title,h.scope,h.irreducibility,h.galois,h.category].join(' ');
    return `<article class="family-highlight" id="result-${h.id}" data-highlight-id="${esc(h.id)}" data-highlight-category="${h.category}" data-family-id="${h.family}" data-result-search="${esc(search)}">${resultAliases(h)}
      <h3><a href="${href}">${esc(h.title)}</a></h3>
      <p class="family-highlight-scope">${math(esc(h.scope))}</p>
      ${compact?'':resultStatements(h,math)}
      <p class="family-highlight-links">${proofLinks(h,base)}${compact?'':` · <a href="${base}methods.html#application-${esc(h.id)}">Method</a> · ${entries}`}</p>
      <span class="result-scope-label" title="${esc(scopeExplanations[h.category])}">${scopeLabels[h.category]}</span>
    </article>`;
  };
  const familyPanel=({family,items:results})=>`<details class="result-family-group" data-result-family="${family.id}" id="results-family-${family.id}"><summary><span class="result-family-name">${typesetLegacy(esc(family.title),math)}</span><span class="browse-counts">${countMarkup(results.length,'data-result-family-total','result')}</span><span class="result-family-preview">${results.slice(0,2).map(h=>esc(h.title)).join(' · ')}${results.length>2?' · '+(results.length-2)+' more':''}</span></summary><p class="browse-family-link"><a href="${base}named-polynomials/families/${family.id}.html">Family guide, all scopes and proofs</a></p><div class="family-result-list">${results.map(card).join('')}</div></details>`;
  const sections=groups.map(({id,items,families:members})=>{
    const related=new Map();
    for(const member of members){
      const collection=byMember.get(member.family.id);
      const key=collection?.id??member.family.id;
      if(!related.has(key))related.set(key,{collection,members:[]});
      related.get(key).members.push(member);
    }
    const clusters=[...related].sort(([,a],[,b])=>(a.collection?.title??a.members[0].family.title).localeCompare(b.collection?.title??b.members[0].family.title,'en'));
    const headings=clusters.map(([key,{collection,members:children}])=>{
      if(collection)children.sort((a,b)=>collection.members.indexOf(a.family.id)-collection.members.indexOf(b.family.id));
      const title=collection?.title??children[0].family.title;
      const destination=collection?`collections/${collection.id}`:`families/${children[0].family.id}`;
      const total=children.reduce((sum,child)=>sum+child.items.length,0);
      return `<details class="result-collection" data-result-collection="${key}" id="results-collection-${key}"><summary class="result-collection-heading"><span class="result-collection-title">${typesetLegacy(esc(title),math)}</span><span class="browse-counts">${countMarkup(children.length,'data-result-collection-count','family','families')} · ${countMarkup(total,'data-result-collection-total','result')}</span><span class="result-collection-preview">${children.slice(0,5).map(child=>typesetLegacy(esc(child.family.title),math)).join(' · ')}${children.length>5?' · '+(children.length-5)+' more':''}</span></summary><p class="browse-family-link"><a data-result-collection-guide href="${base}named-polynomials/${destination}.html">Family overview, all scopes and proofs</a></p><div class="result-family-grid">${children.map(familyPanel).join('')}</div></details>`;
    }).join('');
    return `<details class="named-result-group browse-topic" id="results-${id}" data-result-topic="${id}">
    <summary><span class="browse-topic-heading">${groupTitles[id]}</span><span class="browse-counts">${countMarkup(members.length,'data-result-family-count','family','families')} · ${countMarkup(items.length,'class="named-group-count"','result')}</span><span class="browse-topic-preview">${esc(groupDescriptions[id]??'')}</span></summary>
    <div class="result-family-groups">${headings}</div><div class="browse-subject-footer"><button type="button" class="browse-clear" data-browse-close hidden>Back to subjects</button></div>
  </details>`;
  }).join('');
  const intro=`<p class="family-selection">Choose a subject, then a group of related families. This selection contains complete classifications and substantial subfamilies with both factorization and Galois groups determined in the stated scope. Open a family for the precise parameter field, exceptions and proof. ${compact?'<a href="named-polynomials/contributions.html#new-results">Read factorization and Galois conclusions side by side.</a>':'<a href="scopes.html">Compare the exact conclusions in a table.</a> <a href="../methods.html#methods-by-result">Browse the arguments by method.</a>'}</p>
    <form class="family-search result-search" data-highlight-search hidden role="search" aria-label="New results">
      <label for="results-query">Find a result by family or scope</label>
      <input id="results-query" type="search" autocomplete="off" placeholder="For example, Hahn or Taylor">
      <label class="result-category-label" for="results-category">Result scope</label><select id="results-category" name="category"><option value="">All substantial results</option>${Object.entries(scopeLabels).map(([id,label])=>`<option value="${id}">${label}</option>`).join('')}</select>
      <div class="result-search-footer"><p data-result-count role="status" aria-live="polite">${highlights.length} ${countNoun(highlights.length,'result')} in ${grouped.size} ${countNoun(grouped.size,'mathematical group')}</p><button type="reset" class="browse-clear">Clear search</button></div>
    </form>`;
  const legacy=Object.keys(scopeLabels).map(category=>`<span id="results-${category}" data-result-category-link="${category}"></span><span id="results-${category}-title" data-result-category-link="${category}"></span>`).join('');
  const controls='<div class="browse-controls" data-result-controls hidden><button type="button" data-result-action="expand">Show related-family groups</button><button type="button" data-result-action="collapse">Collapse all</button></div>';
  const content=`${intro}${legacy}<nav class="named-group-nav result-topic-nav" aria-label="Results by mathematical family">${jumps}</nav>${controls}<div class="family-subject-grid result-family-subject-grid">${sections}</div>`;
  return asDetails?`<details class="named-reader named-at-glance" id="new-results"><summary><h2 class="named-reader-heading">New results at a glance</h2></summary>${content}</details>`:`<section id="new-results" class="family-highlights"><h2>New results at a glance</h2>${content}</section>`;
}

export async function organizeFamilies(context){
  const {root,pages,titles,math}=context;
  const configurations=await Promise.all(['family-organization','family-organization-classical','family-organization-q','family-organization-groups','family-organization-classifications','family-organization-actions','family-organization-ii','family-organization-20261213','family-organization-galois-completion','family-organization-omitted-20261213','family-organization-galois-continuation','family-organization-classical-omissions-20261213','family-organization-completions-20261213','family-organization-algebra-norms-20261213','family-organization-galois-further','family-organization-rounds34-20261213','family-organization-partial-completions-20261214','family-organization-factored-20261214','family-organization-factorization-20261214','family-organization-necklace-20261214','family-organization-rudin-shapiro-20261214','family-organization-galois-round2-20261215','family-organization-coefficient-fields-20261215'].map(async name=>JSON.parse(await readFile(new URL('content/'+name+'.json',root),'utf8'))));
  const editionDate=configurations.map(c=>c.date).filter(Boolean).sort().at(-1);
  const editionDateLabel=new Date(editionDate+'T00:00:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'});
  const highlightsData=JSON.parse(await readFile(new URL('content/family-highlights.json',root),'utf8'));
  const highlights=Array.isArray(highlightsData)?highlightsData:highlightsData.highlights;
  const reader=await noteReader(context,highlights,{esc,notePath,headings,proofBody});
  const families=new Map(),noteOwners=new Map(),routes=new Map(),defaults=new Map(),audit=[];
  for(const c of configurations)for(const f of [...(c.families??[]),...(c.shared??[]).map(f=>({...f,group:'methods',kind:'method'}))])mergeFamily(families,f);
  // Both editorial formats describe the same historical URLs. Merge them before
  // assigning ownership or emitting aliases, with an explicit edition scope first.
  const retiredByFamily=new Map();
  for(const retired of [
    ...configurations.flatMap(config=>config.retiredHighlights??[]),
    ...[...families.values()].flatMap(family=>family.formerHighlights.map(result=>({...result,family:family.id})))
  ]){
    const key=retired.family+':'+retired.id,previous=retiredByFamily.get(key);
    const entryIds=retired.entryIds??[retired.entryId];
    if(previous){
      previous.entryIds=[...new Set([...previous.entryIds,...entryIds])];
      previous.aliases=[...new Set([...previous.aliases,...(retired.aliases??[])])];
    }else retiredByFamily.set(key,{...retired,entryIds:[...entryIds],aliases:[...(retired.aliases??[])]});
  }
  const retiredHighlights=[...retiredByFamily.values()];
  const collections=JSON.parse(await readFile(new URL('content/family-collections.json',root),'utf8'));
  const byMember=new Map();
  for(const c of collections){
    if(!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(c.id)||c.members.length<2)throw Error('Invalid family overview '+c.id);
    for(const id of c.members){
      if(!families.has(id)||families.get(id).kind==='method'||byMember.has(id))throw Error('Unknown or repeated member '+id);
      byMember.set(id,c);
    }
  }
  const parentLink=id=>{
    const c=byMember.get(id);
    return c?`<p class="family-breadcrumb">Compare related families in <a href="../collections/${c.id}.html#guide-${id}">${esc(c.title)}</a>.</p>`:'';
  };
  if(new Set(highlights.map(h=>h.id)).size!==highlights.length)throw Error('Duplicate highlight ID');
  // Normalize older source typography before computing any migration offsets.
  // A snapshot of all renderers would retain every old page while its replacement
  // is built. Keep only the page names, and release each replaced renderer.
  for(const page of Object.keys(pages)){
    const html=typesetLegacy(pages[page](),math);
    pages[page]=finished(html);
  }
  const records=catalogueRecords(pages['named-polynomials.html']());
  const recordsById=new Map(records.map(r=>[r.id,r]));
  const originalNotes=new Map(Object.entries(pages).filter(([p])=>/^named-polynomials\/notes\/[^/]+\.html$/.test(p)).map(([p,render])=>[p,{title:titles[p],html:render()}]));
  const originalNoteCount=originalNotes.size;
  const sourceRanges=new Map();
  for(const f of families.values()){
    f.primary=[...new Set(f.primary)];
    for(const slug of f.primary){
      if(!originalNotes.has(notePath(slug)))throw Error('Missing primary note '+slug+' for '+f.id);
      const owners=noteOwners.get(notePath(slug))??[];if(!owners.includes(f.id))owners.push(f.id);noteOwners.set(notePath(slug),owners);
    }
    for(const s of f.sections){
      if(!originalNotes.has(notePath(s.note)))throw Error('Missing split source '+s.note);
      const r=sourceRanges.get(s.note)??[];r.push({...s,family:f.id});sourceRanges.set(s.note,r);
    }
  }
  const splitTargets=new Map();
  for(const [slug,selections] of sourceRanges){
    const source=originalNotes.get(notePath(slug)),body=proofBody(source.html).html;
    const selected=selections.map(s=>({...s,start:position(body,s),end:position(body,s,true)})).sort((a,b)=>a.start-b.start);
    let cursor=0;const parts=[];
    for(const s of selected){
      if(s.start<cursor||s.end<=s.start)throw Error('Overlapping or empty proof range '+slug+' / '+s.family+' at '+s.from);
      if(s.start>cursor)parts.push({start:cursor,end:s.start,page:notePath(slug),family:null});
      const target=s.slug??`${s.family}-${slug}`;
      if(target===slug)throw Error('A split note needs a distinct target: '+slug);
      if(originalNotes.has(notePath(target)))throw Error('Split target already exists: '+target);
      const page=notePath(target),prior=splitTargets.get(page);
      if(prior&&prior.family!==s.family)throw Error('Two families own '+target);
      const targetData=prior??{family:s.family,title:reader.edition[target]?.title??s.title??families.get(s.family).title+' — '+source.title,parts:[],intros:[]};
      if(s.introHtml&&!targetData.intros.includes(s.introHtml))targetData.intros.push(s.introHtml);
      const part={start:s.start,end:s.end,page,family:s.family,source:slug,html:body.slice(s.start,s.end)};
      targetData.parts.push(part);splitTargets.set(page,targetData);parts.push(part);cursor=s.end;
      for(const id of ids(part.html))routes.set(notePath(slug)+'#'+id,{page,anchor:id});
    }
    if(cursor<body.length)parts.push({start:cursor,end:body.length,page:notePath(slug),family:null});
    const contexts=proofContexts(body,parts.flatMap(p=>[p.start,p.end]));
    for(const p of parts){p.contextBefore=contexts.get(p.start).before;p.contextAfter=contexts.get(p.end).after;}
    const restored=parts.map(p=>body.slice(p.start,p.end)).join('');
    if(restored!==body)throw Error('Proof partition is not lossless: '+slug);
    audit.push({source:slug,sha256:hash(body),expressions:expressions(body).length,parts:parts.map(p=>{const content=body.slice(p.start,p.end);return {start:p.start,end:p.end,page:p.page,family:p.family,sha256:hash(content),fingerprint:proofFingerprint(content),expressions:expressions(content).length,mathSha256:hash(expressions(content).join('\n')),anchors:ids(content)}})});
    const owners=[...new Set(selected.map(s=>s.family))];noteOwners.set(notePath(slug),owners);
    const wholeId=proofBody(source.html).opening.match(/\bid="([^"]+)"/)?.[1];
    const leftover=parts.filter(p=>!p.family).map(p=>`<div data-proof-source="${slug}" data-proof-start="${p.start}">${preservedPart(p,body.slice(p.start,p.end))}</div>`).join('');
    const moved=[...routes].filter(([key])=>key.startsWith(notePath(slug)+'#'));
    const links=owners.map(id=>`<li><a href="../families/${id}.html">${typesetLegacy(esc(families.get(id).title),math)}</a><ul>${[...new Set(selected.filter(s=>s.family===id).map(s=>s.slug??`${id}-${slug}`))].map(target=>`<li><a href="${target}.html">${esc(splitTargets.get(notePath(target)).title)}</a></li>`).join('')}</ul></li>`).join('');
    const aliases=moved.map(([key,d])=>`<span id="${esc(key.split('#')[1])}" data-moved-proof="${esc(posix.basename(d.page)+'#'+d.anchor)}"></span>`).join('');
    const title='Family notes from '+source.title.replace(/^(?:Further |New |Complete )/,'');
    const content=`<div class="container narrow page-content family-compatibility" data-family-compatibility>${nav()}<p>The results formerly collected here are now organized by family. Existing section links open the corresponding proof.</p><ul class="family-moved-list">${links}</ul>${aliases}<details class="family-source-context"><summary>Shared setup and source references</summary><div class="named-proof-body"${wholeId?` id="${wholeId}"`:''}>${leftover}</div></details></div>`;
    pages[notePath(slug)]=finished(pageBuilder(context,notePath(slug),title,'Find the family statement, its exact scope, and the proof at its current location.',content,'Proof correspondence'));
    titles[notePath(slug)]=title;
  }
  for(const [page,target] of splitTargets){
    const f=families.get(target.family);f.notes.push(page);noteOwners.set(page,[f.id]);
    const bodies=target.parts.map(p=>`<div class="family-proof-section" data-proof-source="${p.source}" data-proof-start="${p.start}">${preservedPart(p,normalizeHeadings(rebase(p.html,notePath(p.source),page,routes,defaults)))}</div>`).join('\n');
    const contents=headings(bodies).filter(h=>h.id&&h.level===2).map(h=>`<li><a href="#${h.id}">${h.title}</a></li>`).join('');
    const shared=[...new Set(target.parts.map(p=>p.source))];
    const setup=shared.map(slug=>`<a href="${slug}.html">${shared.length===1?'Notation and references':typesetLegacy(esc(originalNotes.get(notePath(slug)).title),math)}</a>`).join(' · ');
    const intro=target.intros.length?`<aside class="family-note-setup prose-page">${typesetLegacy(math(target.intros.join('\n')),math)}</aside>`:'';
    const dependencies=[...new Set(f.shared)].map(id=>`<a href="../families/${id}.html">${typesetLegacy(esc(families.get(id)?.title??id),math)}</a>`).join(' · ');
    const body=`<div class="container narrow page-content"><p class="family-breadcrumb"><a href="../families/${f.id}.html">${typesetLegacy(esc(f.title),math)}</a> · <a href="../proofs.html">All families</a></p>${intro}${contents?`<nav class="named-note-toc" aria-label="Proof contents"><h2>Contents</h2><ul>${contents}</ul></nav>`:''}<div class="prose-page named-prose named-proof-body">${bodies}</div>${dependencies?`<p class="family-proof-context"><strong>Shared methods.</strong> ${dependencies}</p>`:''}<p class="family-proof-context">${setup}</p>${nav()}</div>`;
    pages[page]=finished(pageBuilder(context,page,target.title,'Statements, exceptions and proofs for '+f.title+'.',body,f.kind==='method'?'Shared proof method':'Family proof note'));titles[page]=target.title;
  }
  // Whole-family chapters are owned explicitly or by a declared prefix rule.
  for(const [page,source] of originalNotes){
    if(sourceRanges.has(posix.basename(page,'.html')))continue;
    const slug=posix.basename(page,'.html');
    if(!noteOwners.has(page))for(const c of configurations)for(const rule of c.noteRules??[]){
      if(new RegExp(rule.pattern).test(slug)){if(!families.has(rule.family))throw Error('Unknown rule family '+rule.family);noteOwners.set(page,[rule.family]);break;}
    }
    for(const id of noteOwners.get(page)??[])families.get(id).notes.push(page);
  }
  // A common proof may serve distinct polynomial constructions. Give each
  // construction its own exact statement and deduction, while keeping the
  // shared argument at one canonical location.
  for(const f of families.values())for(const note of f.applicationNotes){
    if(!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(note.slug)||!note.title||!note.bodyHtml)throw Error('Invalid application note for '+f.id);
    const page=notePath(note.slug);if(pages[page])throw Error('Duplicate application note '+note.slug);
    const body=`<div class="container narrow page-content"><p class="family-breadcrumb"><a href="../families/${f.id}.html">${typesetLegacy(esc(f.title),math)}</a> · <a href="../proofs.html">All families</a></p><div class="prose-page named-prose named-proof-body">${typesetLegacy(math(note.bodyHtml),math)}</div>${nav()}</div>`;
    pages[page]=finished(pageBuilder(context,page,note.title,'Exact family statement and deduction from the shared proof.',body,'Family proof note'));
    titles[page]=note.title;noteOwners.set(page,[f.id]);f.notes.push(page);f.primary.push(note.slug);
  }
  // Proof references identify most records; explicit rules resolve shared proofs.
  const recordOwners=new Map();
  for(const f of families.values())for(const id of f.entryIds){if(!recordsById.has(id))throw Error('Unknown family record '+id);const list=recordOwners.get(id)??[];list.push(f.id);recordOwners.set(id,[...new Set(list)]);}
  for(const r of records){
    if(!recordOwners.has(r.id)){
      const matches=[...families.values()].filter(f=>f.patterns.some(pattern=>new RegExp(pattern).test(r.id)));
      if(matches.length)recordOwners.set(r.id,matches.map(f=>f.id));
    }
    if(!recordOwners.has(r.id)){
      const counts=new Map();for(const p of r.proofs){const route=routes.get(p.page+'#'+p.anchor);const owners=route?noteOwners.get(route.page):noteOwners.get(p.page);for(const id of owners??[])if(families.get(id).kind!=='method')counts.set(id,(counts.get(id)??0)+1);}
      const sorted=[...counts].sort((a,b)=>b[1]-a[1]);if(sorted.length&&(!sorted[1]||sorted[0][1]>sorted[1][1]))recordOwners.set(r.id,[sorted[0][0]]);
    }
  }
  // Removing a scope from the selection does not remove it from its family
  // guide or invalidate an older public result link.
  for(const retired of retiredHighlights){
    const entryIds=retired.entryIds??[retired.entryId];
    if(!families.has(retired.family)||!retired.id||!entryIds.length)throw Error('Invalid retired result '+retired.id);
    for(const id of entryIds){
      if(!recordsById.has(id))throw Error('Unknown retired result record '+id);
      recordOwners.set(id,[...new Set([retired.family,...(recordOwners.get(id)??[])])]);
    }
  }
  for(const h of highlights){
    if(!families.has(h.family))throw Error('Unknown highlighted family '+h.family);
    if(!Object.hasOwn(scopeLabels,h.category))throw Error('Invalid highlight scope '+h.id);
    if(!h.reason||!h.scope||!h.irreducibility||!h.galois)throw Error('Incomplete highlight '+h.id);
    for(const id of h.entryIds){
      const record=recordsById.get(id);
      if(!record)throw Error('Unknown highlight record '+id);
      if(record.irr!=='Proved'||record.gal!=='Proved')throw Error('Incomplete factorization or Galois action in selected highlight '+h.id+': '+id);
      const owners=recordOwners.get(id)??[];recordOwners.set(id,[...new Set([h.family,...owners])]);
    }
    for(const p of h.proofs){
      if(!pages[notePath(p.slug)])throw Error('Missing highlight proof '+p.slug);
      const route=p.anchor?routes.get(notePath(p.slug)+'#'+p.anchor):null;
      if(route){p.slug=posix.basename(route.page,'.html');p.anchor=route.anchor;}
      else if(sourceRanges.has(p.slug)){
        const destination=[...splitTargets].find(([,t])=>t.family===h.family&&t.parts.some(part=>part.source===p.slug));
        if(destination){p.slug=posix.basename(destination[0],'.html');if(p.anchor&&!ids(pages[destination[0]]()).includes(p.anchor))delete p.anchor;}
      }
    }
  }
  for(const [slug,edit] of Object.entries(reader.edition)){
    if(edit.title)titles[notePath(slug)]=edit.title;
  }
  const groups=new Map();
  const earlier=new Map();
  for(const record of configurations.flatMap(c=>c.superseded??[])){
    const previous=earlier.get(record.note);
    earlier.set(record.note,{...record,by:[...new Set([previous?.by??[],record.by].flat())]});
  }
  for(const f of families.values()){
    f.primary=f.primary.flatMap(slug=>sourceRanges.has(slug)?[...splitTargets].filter(([,t])=>t.family===f.id&&t.parts.some(p=>p.source===slug)).map(([page])=>posix.basename(page,'.html')):[slug]);
    f.primary.push(...highlights.filter(h=>h.family===f.id).flatMap(h=>h.proofs.map(p=>p.slug)));
    f.primary=[...new Set(f.primary)].filter(slug=>pages[notePath(slug)]);
    f.notes=[...new Set([...f.primary.map(notePath),...f.notes])].filter(p=>!sourceRanges.has(posix.basename(p,'.html')));
    f.records=records.filter(r=>recordOwners.get(r.id)?.includes(f.id));
    const group=f.group??'arithmetic';if(!groups.has(group))groups.set(group,[]);groups.get(group).push(f);
    if(f.kind==='method'&&!f.notes.length&&!f.records.length)continue;
    const current=highlights.filter(h=>h.family===f.id);
    const latest=current.length?`<section class="family-current"><h2>Current complete and uniform results</h2>${current.map(h=>`<article id="result-${h.id}">${resultAliases(h)}<h3>${esc(h.title)}</h3><p>${math(esc(h.scope))}</p>${resultStatements(h,math)}<p class="family-highlight-links">${proofLinks(h,'../../')}</p></article>`).join('')}</section>`:'';
    const isEarlier=p=>{
      const sources=splitTargets.get(p)?.parts.map(part=>part.source)??[posix.basename(p,'.html')];
      return sources.some(slug=>{
        const superseded=earlier.get(slug);if(!superseded)return false;
        if(slug==='all-shape-meixner-powers'&&f.id!=='meixner')return false;
        return [superseded.by].flat().some(replacement=>sourceRanges.has(replacement)?[...splitTargets.values()].some(t=>t.family===f.id&&t.parts.some(part=>part.source===replacement)):(noteOwners.get(notePath(replacement))??[]).includes(f.id));
      });
    };
    const highlightedNotes=[...new Set(current.flatMap(h=>h.proofs.map(p=>notePath(p.slug))))];
    const preferred=f.notes.filter(p=>f.primary.includes(posix.basename(p,'.html'))&&!isEarlier(p));
    const currentNotes=[...new Set([...highlightedNotes,...f.currentProofs.map(notePath)])];
    for(const p of currentNotes)if(!f.notes.includes(p))throw Error('Current proof is not owned by family '+f.id+': '+p);
    const visibleNotes=currentNotes.length?currentNotes.filter(p=>!isEarlier(p)||highlightedNotes.includes(p)):(preferred.length?preferred:f.notes.filter(p=>!isEarlier(p))).slice(0,5);
    const moreNotes=f.notes.filter(p=>!visibleNotes.includes(p));
    const proofItem=p=>`<li><a href="../notes/${posix.basename(p)}">${typesetLegacy(esc(titles[p]),math)}</a></li>`;
    const proofList=visibleNotes.map(proofItem).join('');
    const earlierList=moreNotes.map(proofItem).join('');
    // The guide is the complete record: retain definitions, both conclusions,
    // examples, references, attribution and any interactive content together.
    const selectedScopeIds=new Set(current.flatMap(h=>h.entryIds));
    const readingOrder=[...f.records.filter(r=>selectedScopeIds.has(r.id)),
      ...f.records.filter(r=>!selectedScopeIds.has(r.id))];
    const entries=readingOrder.map(r=>{
      const body=r.body.replace(`href="#item-${r.id}"`,`href="${familyPath(f.id)}#item-${r.id}"`);
      return `<details class="family-scope-record" id="scope-${r.id}" data-source-record="${r.id}"><summary><span>${r.titleHtml}</span><span class="family-scope-badges"><span class="named-status status-${r.irr.toLowerCase().replaceAll(' ','-')}">Irreducibility: ${esc(r.irr)}</span><span class="named-status status-${r.gal.toLowerCase().replaceAll(' ','-')}">Galois: ${esc(r.gal)}</span></span></summary><div class="family-record-content">${body}</div><p class="family-record-links"><a data-catalogue-index href="named-polynomials.html#item-${r.id}">Catalogue index</a></p></details>`;
    }).join('');
    const page=familyPath(f.id),summary=f.summary??`Irreducibility, factorization and Galois groups for ${f.title}, with the field and parameter range stated for each result.`;
    const sharedLinks=[...new Set(f.shared)].map(id=>{if(!families.has(id))throw Error('Missing shared method '+id);return `<li><a href="${id}.html">${typesetLegacy(esc(families.get(id).title),math)}</a></li>`}).join('');
    const content=`<div class="container narrow page-content family-page" data-family="${f.id}">${nav()}${parentLink(f.id)}${f.introHtml?`<div class="prose-page family-intro">${typesetLegacy(math(f.introHtml),math)}</div>`:''}${latest}${entries?`<section id="family-scopes"><h2>Results and exact scopes</h2><p>Open a record for its definition, base field, exceptional cases and separate conclusions.</p>${rebase(entries,'named-polynomials.html',page,routes,defaults)}</section>`:''}<section id="family-proofs"><h2>Proofs and supporting arguments</h2><ol class="family-proof-list">${proofList||'<li>See the catalogue records above for the cited sources.</li>'}</ol>${earlierList?`<details class="family-earlier-proofs"><summary>Further arguments, earlier proofs and smaller ranges (${moreNotes.length})</summary><ol class="family-proof-list">${earlierList}</ol></details>`:''}</section>${sharedLinks?`<section><h2>Shared methods used here</h2><ul>${sharedLinks}</ul></section>`:''}</div>`;
    pages[page]=finished(pageBuilder(context,page,f.title,summary,content,f.kind==='method'?'Shared proof method':'Polynomial family'));titles[page]=f.title;
  }
  // A guide has one home. A comparison page lists the scopes once and links
  // back to the full statements on the guides, where proof links are canonical.
  const familyGroups=[...groups].filter(([id])=>!['methods','sources'].includes(id));
  const missingHomes=familyGroups.flatMap(([,members])=>members.filter(family=>!byMember.has(family.id)).map(family=>family.id));
  if(missingHomes.length)throw Error('Every polynomial family needs one related-family collection: '+missingHomes.join(', '));
  const topics=new Map(familyGroups.map(([id])=>[id,[]]));
  const formatTitle=f=>typesetLegacy(esc(f.title),math);
  const guideLink=f=>`<a href="../families/${f.id}.html">${formatTitle(f)}</a>`;
  const badge=s=>`<span class="named-status status-${s.toLowerCase().replaceAll(' ','-')}">${esc(s)}</span>`;
  for(const c of collections){
    const members=c.members.map(id=>families.get(id));
    const page=`named-polynomials/collections/${c.id}.html`;
    if(pages[page]||!topics.has(c.group))throw Error('Invalid collection '+c.id);
    topics.get(c.group).push({...c,members});
    const jumps=members.map(f=>`<a href="#guide-${f.id}">${formatTitle(f)}</a>`).join('');
    const seen=new Set();
    const rows=members.map(f=>{
      const link=`../families/${f.id}.html`;
      const results=highlights.filter(h=>h.family===f.id);
      const current=results.map(h=>`<li><a href="${link}#result-${h.id}">${esc(h.title)}</a></li>`).join('');
      const items=f.records.filter(r=>!seen.has(r.id)&&seen.add(r.id)).map(r=>
        `<tr><th scope="row"><a href="${link}#scope-${r.id}">${r.titleHtml}</a></th><td>${badge(r.irr)}</td><td>${badge(r.gal)}</td></tr>`).join('');
      return `<section id="guide-${f.id}" class="collection-guide">
        <h2>${guideLink(f)}</h2>
        ${current?`<ul class="collection-results">${current}</ul>`:''}
        ${items?`<div class="table-scroll"><table><thead><tr><th scope="col">Parameter range or family</th><th scope="col">Factorization</th><th scope="col">Galois group</th></tr></thead><tbody>${items}</tbody></table></div>`:''}
        <p><a href="${link}#family-proofs">Proofs and supporting arguments</a></p></section>`;
    }).join('');
    const content=`<div class="container narrow page-content family-collection" data-collection="${c.id}">${nav()}
      <nav class="named-group-nav" aria-label="In this family">${jumps}</nav>
      <p>Choose a row for the polynomial, base field and precise conclusion. The first status covers irreducibility or a specified factorization. The second covers the Galois action.</p>${rows}</div>`;
    pages[page]=finished(pageBuilder(context,page,c.title,c.description,content,'Family overview'));
    titles[page]=c.title;
    for(const alias of c.aliases??[]){
      const former=`named-polynomials/collections/${alias}.html`;
      if(!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(alias)||pages[former]||collections.some(item=>item.id===alias))throw Error('Invalid former collection '+alias);
      const links=members.map(f=>{
        const anchor='guide-'+f.id;
        routes.set(former+'#'+anchor,{page,anchor});
        return `<li id="${anchor}" data-moved-proof="${c.id}.html#${anchor}"><a href="${c.id}.html#${anchor}">${formatTitle(f)}</a></li>`;
      }).join('');
      routes.set(former+'#',{page,anchor:''});defaults.set(former,{page,anchor:''});
      pages[former]=finished(pageBuilder(context,former,c.title,'This group is now part of the combined family overview.',`<div class="container narrow page-content family-collection-compatibility">${nav()}<p>Continue to <a href="${c.id}.html">${esc(c.title)}</a> for related families, exact statements and proofs.</p><ul>${links}</ul></div>`,'Family overview'));
      titles[former]=c.title;
    }
  }
  const topicOrder=Object.keys(groupTitles);
  const activeTopics=[...topics].filter(([,fs])=>fs.length).sort(([a],[b])=>topicOrder.indexOf(a)-topicOrder.indexOf(b));
  const groupNav=activeTopics.map(([id,fs])=>`<a href="#family-group-${id}">${esc(groupTitles[id]??id)} (${fs.length})</a>`).join('');
  const directoryItem=f=>{
    const children=f.members??[f];
    const search=[f.title,...children.flatMap(child=>[child.id,child.title,...child.records.map(r=>r.title)])].join(' ');
    const url=f.members?`collections/${f.id}.html`:`families/${f.id}.html`;
    const links=f.members?children.map(child=>`<a data-family-member href="families/${child.id}.html">${formatTitle(child)}</a>`).join(' · '):
      `${f.records.length} scoped record${f.records.length===1?'':'s'} · ${f.notes.length} proof note${f.notes.length===1?'':'s'}`;
    return `<li data-family-card data-search="${esc(search)}"><a href="${url}">${formatTitle(f)}</a><div class="family-children">${links}</div></li>`;
  };
  const directory=activeTopics.map(([id,fs])=>`<details class="family-directory-group browse-topic" id="family-group-${id}" data-family-group><summary><span class="browse-topic-heading">${esc(groupTitles[id]??id)}</span><span class="browse-counts">${countMarkup(fs.length,'data-directory-group-count','family heading')}</span><span class="browse-topic-preview">${esc(groupDescriptions[id]??'')}</span></summary><ul class="family-directory-list">${fs.sort((a,b)=>a.title.localeCompare(b.title,'en')).map(directoryItem).join('')}</ul></details>`).join('');
  const methods=(groups.get('methods')??[]).map(f=>`<li><a href="families/${f.id}.html">${typesetLegacy(esc(f.title),math)}</a></li>`).join('');
  const sourceSlugs=new Set(configurations.flatMap(c=>c.sourceNotes??[]));
  const unassigned=[...originalNotes].filter(([p])=>!noteOwners.has(p)&&!sourceSlugs.has(posix.basename(p,'.html')));
  const support=[...sourceSlugs].map(slug=>`<li><a href="notes/${slug}.html">${esc(titles[notePath(slug)])}</a></li>`).join('');
  const proofContent=`<div class="container page-content family-directory">${nav('')}<div class="family-directory-intro"><p>Open a subject, then choose a family. Each overview compares related families and leads to exact statements, proofs and open questions.</p><form class="family-search" data-family-search hidden role="search"><label for="family-query">Find a family</label><input id="family-query" type="search" placeholder="Laguerre, necklace, graph, q-Jacobi…" autocomplete="off"><p data-family-count role="status" aria-live="polite">${activeTopics.reduce((n,[,fs])=>n+fs.length,0)} ${countNoun(activeTopics.reduce((n,[,fs])=>n+fs.length,0),'family heading')} in ${activeTopics.length} ${countNoun(activeTopics.length,'subject')}</p></form></div><nav class="named-group-nav family-directory-jumps" aria-label="Family groups">${groupNav}</nav><div class="browse-controls" data-directory-controls hidden><button type="button" data-directory-action="expand">Show all family headings</button><button type="button" data-directory-action="collapse">Collapse all</button></div><div class="family-subject-grid directory-family-subject-grid">${directory}</div><section id="shared-methods"><h2>Shared proof methods</h2><ul class="family-method-list">${methods}</ul><p><a href="../methods.html">Methods and their source comparisons</a></p></section><details class="family-source-directory"><summary>Verification guides and source correspondence</summary><ul>${support}</ul></details></div>`;
  pages['named-polynomials/proofs.html']=finished(pageBuilder(context,'named-polynomials/proofs.html','Families and proofs',`${familyGroups.reduce((n,[,fs])=>n+fs.length,0)} guides are arranged under ${activeTopics.reduce((n,[,fs])=>n+fs.length,0)} headings. Compare factorization and Galois groups by family.`,proofContent));titles['named-polynomials/proofs.html']='Families and proofs';
  const oldContributions=pages['named-polynomials/contributions.html']();
  const methodStart=oldContributions.indexOf('<section class="named-reader" id="uniform-methods-panel"');
  const methodPanel=methodStart>=0?oldContributions.slice(methodStart,elementRange(oldContributions,methodStart).end)
    .replace('</h2>','</h2><p><a href="../methods.html#methods-by-result">Find the method for any selected result</a> or compare these examples of uniform arguments.</p>')
    .replace('</tbody>',`<tr><td><a href="notes/hahn-fixed-shape-irreducibility.html#negative-sum">Hahn pivots with a decreasing tail</a></td><td>A derivative estimate at the first zero treats the negative shape sum. The cutoff remains an indeterminate.</td><td>The negative-sum argument uses unequal real shapes above −1. Equal shapes have a separate factorization.</td></tr>
      <tr><td><a href="notes/integral-morse-power-actions.html#odd-powers">Reciprocal coefficients of a proposed radical</a></td><td>Almost equal root moduli give an exact identity between integer coefficients. Comparing the remaining terms excludes cubes in a sextic root field.</td><td>This step handles the cubic obstruction at the specified levels. Square classes require a separate test.</td></tr>
      <tr><td><a href="notes/jones-winding-five.html#section-3">Small inertia and block fields</a></td><td>Compare a norm on pairs or triples of roots with a discriminant lower bound to rule out an imprimitive action.</td><td>The block estimate here concerns winding five and odd partners coprime to five.</td></tr>
      <tr><td><a href="notes/elliptic-trace-actions.html#ref-ec-g">A table of Frobenius traces</a></td><td>For a non-CM elliptic curve over the rationals, quadratic characters detect the depth of each exceptional image at primes greater than 37.</td><td>The torsion and modular actions have different kernels. Mixed levels require a separate argument.</td></tr>
      <tr><td><a href="notes/rational-substitution-actions.html">Lifts through a cyclic quotient</a></td><td>Determine how powering the parameter restricts the generators of a covering group.</td><td>One needs the actual branch permutations and continuation paths. A full wreath product requires more.</td></tr>
      <tr><td><a href="notes/monomial-symmetric-all-shapes.html#monomial-symmetric-middle">Repeated exponents on Newton faces</a></td><td>Comparing extreme powers rules out two opposing simplex factors when all middle parts agree.</td><td>Remove the common monomial first. Two variables and equal exponents have separate descriptions.</td></tr>
      <tr><td><a href="notes/legendre-shifted-power-groups.html#square-relations">Square classes of paired roots</a></td><td>Two prime intervals separate the signs of a folded root and its shift. The finite exceptions use residue characters.</td><td>The test concerns the shifted Legendre residual. Include the extra binomial for odd degree.</td></tr>
      <tr><td><a href="notes/taylor-signed-norm-groups.html#signed-norm-formula">Radicals of a signed root product</a></td><td>Compatibility on the product radical and the sign field determines the action after power substitution.</td><td>The argument first establishes all rotations with total shift zero in the stated range.</td></tr>
      <tr><td><a href="notes/hahn-fixed-cutoff-groups.html">A single finite root at a degeneration</a></td><td>After inertia at infinity, the one remaining finite inverse image supplies the quotient needed for arbitrary rational maps.</td><td>The finite root must generate the full residue field, and the other blocks must split in the quotient.</td></tr></tbody>`):'';
  const contributionContent=`<div class="container page-content family-contributions">${nav('')}${highlightMarkup(highlights,{base:'../',math,families,byMember})}<section class="family-highlight-policy" id="selection-policy"><h2>What belongs in this list</h2><p>A selected classification determines both irreducibility or factorization and the Galois group throughout its stated scope. Whole families, uniform coefficient regions and substantial subfamilies retain their defining parameter fields and restrictions. Finitely exceptional theorems account for every exception. Partial group determinations, isolated examples, finite certificate lists and provisional claims remain on their family pages.</p><p>The list concerns the mathematical scope proved here; it makes no claim of historical priority. Each proof retains its attribution and published inputs.</p></section>${methodPanel}<p><a href="../methods.html">All methods at a glance</a> · <a href="proofs.html">Every family and proof</a></p></div>`;
  pages['named-polynomials/contributions.html']=finished(pageBuilder(context,'named-polynomials/contributions.html','New results by family','Complete families, exact classifications and substantial uniform subfamilies, with independent irreducibility and Galois conclusions.',contributionContent));titles['named-polynomials/contributions.html']='New results by family';
  let catalogue=pages['named-polynomials.html']();
  const oldIndex=catalogue.indexOf('<details class="named-reader named-at-glance" id="new-results"');
  if(oldIndex<0)throw Error('Missing old result list');
  const oldRange=elementRange(catalogue,oldIndex);
  catalogue=catalogue.slice(0,oldIndex)+highlightMarkup(highlights,{math,compact:true,asDetails:true,families,byMember})+catalogue.slice(oldRange.end);
  catalogue=catalogue.replace(/<aside class="named-latest-result"><p><strong>Uniform classifications\.<\/strong>[\s\S]*?<\/aside>/,'<nav class="family-catalogue-links" aria-label="Catalogue reading guides"><a href="named-polynomials/proofs.html">Families and proofs</a><a href="named-polynomials/scopes.html">Exact scope index</a><a href="#catalogue-reading-guide">Scope and status</a></nav>');
  // Keep the catalogue entrance short: definitions of statuses remain one click
  // away, after the subject overview, without delaying the actual family tiles.
  let catalogueGuidance='';
  const guidanceStart=catalogue.indexOf('<details class="named-reader"><summary>Scope, status and notation</summary>');
  if(guidanceStart>=0){
    const guidance=elementRange(catalogue,guidanceStart);
    catalogueGuidance=catalogue.slice(guidance.start,guidance.end).replace('<details class="named-reader">','<details class="named-reader catalogue-reading-guide" id="catalogue-reading-guide">');
    catalogue=catalogue.slice(0,guidance.start)+catalogue.slice(guidance.end);
  }
  catalogue=catalogue.replace('<main id="main">','<main id="main" class="family-catalogue-main">');
  // The index contains one compact row per record. Complete records live in
  // the family guides, while all previous hashes and search terms remain here.
  const views=activeTopics.flatMap(([topic,items])=>items
    .sort((a,b)=>a.title.localeCompare(b.title,'en')).map(f=>({...f,topic})));
  views.push({id:'methods',title:'Shared proof methods',method:true,topic:'methods'});
  const buckets=new Map(views.map(f=>[f.id,[]]));
  const open='<div class="named-entries">';
  const start=catalogue.indexOf(open);
  if(start<0)throw Error('Missing catalogue records');
  const range=elementRange(catalogue,start);
  const seenIds=new Set(),catalogueRecordAudit=[];
  for(const record of records){
    const {id,body}=record;
    if(seenIds.has(id))throw Error('Duplicate scoped entry '+id);
    seenIds.add(id);
    const owners=recordOwners.get(id)??[];
    if(!owners.length)throw Error('Unassigned family record '+id);
    const guide=owners.find(owner=>id.startsWith('trinomial-')&&owner==='prime-power-level-trinomials')
      ??owners.find(owner=>families.get(owner).kind!=='method')??owners[0];
    const section=families.get(guide).kind==='method'?'methods':byMember.get(guide)?.id??guide;
    if(!buckets.has(section))throw Error('Missing catalogue group for '+id);
    const legacyLinks=owners.map(owner=>{
      const family=families.get(owner);
      return `<a href="${familyPath(owner)}">${typesetLegacy(esc(family.title),math)} · ${family.kind==='method'?'method':'family'} guide</a>`;
    }).join(' · ');
    const legacyBody=body.replace('<div class="named-entry-footer">',()=>`<div class="named-entry-footer"><p class="named-family-guide">${legacyLinks}</p>`);
    const searchText=catalogueSearchText(legacyBody);
    const opening=body.match(/^<article\b[^>]*>/)[0];
    const inner=body.slice(opening.length,body.lastIndexOf('</article>'));
    const mathExpressions=expressions(inner);
    catalogueRecordAudit.push({id,family:guide,page:familyPath(guide),anchor:'scope-'+id,fingerprint:proofFingerprint(inner),mathCount:mathExpressions.length,mathHash:hash(JSON.stringify(mathExpressions)),externalLinks:[...inner.matchAll(/\bhref="((?:[a-z]+:|\/\/)[^"]*)"/gi)].map(match=>match[1]),searchTextHash:hash(searchText)});
    buckets.get(section).push({id,guide,record,opening,searchText});
  }
  if(seenIds.size!==records.length)throw Error('Incomplete catalogue grouping');
  const featured=new Set(highlights.flatMap(h=>h.entryIds));
  const catalogueTopics=new Map([...activeTopics.map(([id])=>[id,[]]),['methods',[]]]);
  const headingOptions=new Map();
  for(const f of views){
    const bucket=buckets.get(f.id);
    if(!bucket.length)continue;
    const members=f.members?.map(m=>m.id)??[f.id];
    bucket.sort((a,b)=>members.indexOf(a.guide)-members.indexOf(b.guide)
      ||Number(featured.has(b.id))-Number(featured.has(a.id)));
    const path=f.method?'proofs.html#shared-methods':(f.members?'collections/':'families/')+f.id+'.html';
    const sectionId='catalogue-'+f.id;
    if(!headingOptions.has(f.topic))headingOptions.set(f.topic,[]);
    headingOptions.get(f.topic).push(`<option value="${f.id}">${esc(f.title)} (${bucket.length})</option>`);
    const actualMembers=[...new Set(bucket.map(row=>row.guide))];
    const memberPreview=f.members?`<span class="catalogue-family-preview">${actualMembers.slice(0,5).map(id=>typesetLegacy(esc(families.get(id).title),math)).join(' · ')}${actualMembers.length>5?' · '+(actualMembers.length-5)+' more':''}</span>`:'';
    const header=`<summary><span class="catalogue-family-title">${formatTitle(f)}</span><span class="browse-counts">${f.members?`${countMarkup(actualMembers.length,'data-catalogue-member-total','family','families')} · `:''}${countMarkup(bucket.length,'class="named-group-count"','scoped record')}</span>${memberPreview}</summary>`;
    const scopeRow=row=>{
      const {record,guide,searchText}=row;
      const opening=row.opening.replace(/\bclass="[^"]*"/,'class="catalogue-record catalogue-index-entry"').replace(/>$/,()=>` data-family="${f.id}" data-guide="${guide}" data-catalogue-record="${record.id}" data-search-text="${esc(searchText)}">`);
      return `${opening}<div class="catalogue-index-heading"><h3 class="catalogue-record-title"><a data-complete-record href="${familyPath(guide)}#scope-${record.id}">${record.titleHtml}</a></h3><div class="catalogue-record-status"><span class="named-status status-${record.irr.toLowerCase().replaceAll(' ','-')}">Factors: ${esc(record.irr)}</span><span class="named-status status-${record.gal.toLowerCase().replaceAll(' ','-')}">Galois: ${esc(record.gal)}</span></div></div><p class="catalogue-index-meta"><span>${esc(record.outcome)}</span><span>Review: ${esc(record.review)}</span><span class="catalogue-index-hint">Full statement and proof →</span></p></article>`;
    };
    const memberLinks=f.members&&actualMembers.length>3?`<nav class="catalogue-member-jumps" aria-label="Families in ${esc(f.title)}">${actualMembers.map(id=>`<a href="#catalogue-member-${id}" data-catalogue-member-jump="${id}">${formatTitle(families.get(id))}</a>`).join('')}</nav>`:'';
    const scopedRows=f.members&&actualMembers.length>1?`${memberLinks}<div class="catalogue-members">${actualMembers.map(id=>{
      const member=families.get(id),rows=bucket.filter(row=>row.guide===id);
      return `<details class="catalogue-member" data-catalogue-member="${id}" id="catalogue-member-${id}"><summary><span class="catalogue-member-title">${formatTitle(member)}</span><span class="browse-counts">${countMarkup(rows.length,'data-catalogue-member-count','record')}</span></summary><p class="browse-family-link"><a href="named-polynomials/families/${id}.html">${formatTitle(member)}: statements and proofs</a></p><div class="catalogue-records">${rows.map(scopeRow).join('')}</div></details>`;
    }).join('')}</div>`:`<div class="catalogue-records">${bucket.map(scopeRow).join('')}</div>`;
    catalogueTopics.get(f.topic).push({f,count:bucket.length,html:`<details id="${sectionId}" class="catalogue-family" data-catalogue-group="${f.id}">${header}<p class="browse-family-link"><a href="named-polynomials/${path}">${f.method?'Shared method guides':'Family overview and proofs'}</a></p>${f.description?`<p class="catalogue-family-description">${esc(f.description)}</p>`:''}${scopedRows}</details>`});
  }
  const activeCatalogueTopics=[...catalogueTopics].filter(([,fs])=>fs.length);
  const catalogueJumps=activeCatalogueTopics.map(([id,fs])=>`<a href="#catalogue-topic-${id}" data-catalogue-jump="${id}">${esc(groupTitles[id]??id)} <span>${fs.length}</span></a>`).join('');
  const browseIntro=`<div class="catalogue-browse-intro"><h2 id="browse-polynomial-families">Browse by subject</h2><p>Start with a field, choose a group of related families, then open a family for its exact scopes. Each scoped title leads to the complete definition, coefficient field, exceptional cases, Galois action and proof.</p><div class="browse-controls" data-catalogue-controls hidden><button type="button" data-catalogue-action="expand">Show related-family groups</button><button type="button" data-catalogue-action="collapse">Collapse all</button></div><noscript><p>Open a subject and family, then follow a scoped title to its complete statement and proofs. Every record is available without JavaScript.</p></noscript></div><nav class="named-group-nav catalogue-topic-nav" aria-label="Catalogue subjects">${catalogueJumps}</nav>`;
  const sections=activeCatalogueTopics.map(([id,fs])=>`<details id="catalogue-topic-${id}" class="catalogue-topic browse-topic" data-catalogue-topic="${id}"><summary><span class="browse-topic-heading">${esc(groupTitles[id]??id)}</span><span class="browse-counts">${countMarkup(fs.length,'data-catalogue-family-count','family heading')} · ${countMarkup(fs.reduce((n,f)=>n+f.count,0),'data-catalogue-topic-count','record')}</span><span class="browse-topic-preview">${esc(groupDescriptions[id]??'')}</span></summary><div class="catalogue-families">${fs.map(f=>f.html).join('')}</div><div class="browse-subject-footer"><button type="button" class="browse-clear" data-browse-close hidden>Back to subjects</button></div></details>`).join('');
  const selector=`<label class="family-picker">Family group<select name="family"><option value="">All families</option>${[...headingOptions].map(([topic,options])=>`<optgroup label="${esc(groupTitles[topic]??topic)}">${options.join('')}</optgroup>`).join('')}</select></label>`;
  catalogue=catalogue.slice(0,range.openEnd).replace('<label class="named-search">',selector+'<label class="named-search">')
    +browseIntro+`<div class="family-subject-grid catalogue-family-subject-grid">${sections}</div>`+catalogueGuidance+catalogue.slice(range.endStart);
  catalogue=catalogue.replace(/<form\b[^>]*\bid="named-filters"[^>]*>/,tag=>tag.replace('>',' hidden>'));
  const statusFilters=[];
  catalogue=catalogue.replace(/<label>[^<]*<select name="(?:irr|gal)">[\s\S]*?<\/select><\/label>/g,label=>{statusFilters.push(label);return '';});
  if(statusFilters.length!==2)throw Error('Missing catalogue status filters');
  catalogue=catalogue.replace('<summary>More filters</summary><div class="named-extra-filters">','<summary>Status and more filters</summary><div class="named-extra-filters">'+statusFilters.join(''));
  pages['named-polynomials.html']=finished(catalogue);

  const scopeContent=`<div class="container page-content family-scope-index">${nav('')}<p>Browse the family guide for the full statement, base field, exceptional factors and proof. “Proved” in one column does not change the other column.</p><div class="table-scroll"><table><thead><tr><th scope="col">Family and scope</th><th scope="col">Irreducibility / factorization</th><th scope="col">Galois group</th></tr></thead><tbody>${highlights.map(h=>`<tr><th scope="row"><a href="families/${h.family}.html#result-${h.id}">${esc(h.title)}</a><p>${math(esc(h.scope))}</p><span class="family-highlight-links">${proofLinks(h,'../')}</span></th><td>${math(esc(h.irreducibility))}</td><td>${math(esc(h.galois))}</td></tr>`).join('')}</tbody></table></div><p><a href="proofs.html">All family guides</a> include partial results, manuscript claims and finite examples with their own labels.</p></div>`;
  pages['named-polynomials/scopes.html']=finished(pageBuilder(context,'named-polynomials/scopes.html','Family scope index','Exact scope of the complete and substantial uniform classifications.',scopeContent));titles['named-polynomials/scopes.html']='Family scope index';
  // The frequently cited scope URL now opens the current family index. Its
  // dated comparison is retained once as an explicitly historical source record.
  const oldScope=notePath('uniform-families-scope-index');
  const scopeSource='named-polynomials/source-records/uniform-families-scope-index.html';
  const sourceHTML=originalNotes.get(oldScope).html;
  const scopeSourceBody=proofBody(sourceHTML).html;
  pages[scopeSource]=finished(pageBuilder(context,scopeSource,'Source correspondence for the uniform-family reports','The original comparison with the catalogue snapshot of 11 December 2026.',`<div class="container narrow page-content">${nav()}<p><a href="../scopes.html">Read the current family scope index</a>.</p><div class="named-prose named-proof-body">${rebase(scopeSourceBody,oldScope,scopeSource,routes,defaults)}</div></div>`,'Source record'));titles[scopeSource]='Uniform-family source correspondence';
  const scopeAliases=ids(scopeSourceBody).map(id=>`<span id="${id}" data-moved-proof="../scopes.html"></span>`).join('');
  pages[oldScope]=finished(pageBuilder(context,oldScope,'Family scope index','Complete classifications and substantial uniform results, organized by family.',`<div data-family-compatibility>${scopeAliases}${rebase(scopeContent,'named-polynomials/scopes.html',oldScope,routes,defaults)}<div class="container narrow"><p><a href="../source-records/uniform-families-scope-index.html">Original report correspondence and source record</a></p></div></div>`));titles[oldScope]='Family scope index';
  // The current review summarizes the release. Historical comparisons are
  // preserved in one archive instead of repeating every catalogue statement.
  const auditPage='named-polynomials/group-audit.html';
  const auditTitle='Galois groups by family';
  pages[auditPage]=finished(pageBuilder(context,auditPage,auditTitle,
    'Compare the original 110 questions with the current results and open cases.',
    auditContent({byId:recordsById,owners:recordOwners,nav,esc,titles}),'Second volume'));
  titles[auditPage]=auditTitle;
  const oldReview=pages['named-polynomials/review.html']();
  const reviewHistory='named-polynomials/review-history.html';
  pages[reviewHistory]=finished(oldReview.replace(/(<link rel="canonical" href=")[^"]+/,`$1${new URL(reviewHistory,context.siteURL).href}`).replace(/(<meta property="og:url" content=")[^"]+/,`$1${new URL(reviewHistory,context.siteURL).href}`));titles[reviewHistory]='Earlier editorial reviews';
  const determinationTable=oldReview.match(/<table><caption>Determinations in the stated scope<\/caption>[\s\S]*?<\/table>/)?.[0];
  const currentReview=configurations.map(config=>config.currentReviewHtml??'').join('\n');
  const reviewContent=`<div class="container narrow page-content prose-page">${nav('')}<h2>Family organization and scope review</h2><p>The edition of ${editionDateLabel} organizes the ${records.length} scoped catalogue records by mathematical family. ${sourceRanges.size} mixed proof notes have been separated into ${splitTargets.size} family and method notes. The original proof text, formulas, exceptional cases and source references are preserved. The previous URLs lead to the corresponding arguments.</p>${typesetLegacy(math(currentReview),math)}<h2 id="galois-ii">Second volume of Galois groups</h2>
  <p>The <a href="group-audit.html">Galois review</a> compares 110 earlier records with the current catalogue. The eighteen articles range from uniform group formulas to procedures that require extra information about a cover or a starting field. Only conclusions proved for the stated parameters enter the group status.</p>
  <p>See the <a href="notes/gould-hopper-scaled-powers.html">Gould–Hopper classification</a>, the <a href="notes/natural-factorial-group-actions.html">exponential sections</a> of steps two through twelve and the <a href="notes/elliptic-trace-actions.html">finite trace test</a> for a fixed elliptic curve. Try the discriminant tests for <a href="notes/stern-offset-seven-actions.html#discriminant-test">Stern polynomials</a> and <a href="notes/jones-winding-five.html#discriminant-test">Jones polynomials</a>.</p>
  <p>The <a href="https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/galois_ii">verification guide</a> describes the finite calculations, including the Gould–Hopper exceptions, the necklace tests and the first 398 folded Jones polynomials. Earlier Atlas results used in these arguments are identified in the individual proofs.</p>
  <h2 id="galois-actions">First volume of Galois groups</h2>
  <p>Eight research manuscripts contribute 27 proof notes. The <a href="collections/hermite.html">Hermite</a>, <a href="collections/laguerre.html">Laguerre</a>, <a href="collections/jacobi.html">Jacobi</a>, <a href="collections/lucas-stern.html">Lucas and Stern</a>, <a href="collections/sparse-trinomials.html">trinomial</a> and <a href="collections/symmetric-functions.html">symmetric polynomial</a> overviews give the exact ranges. The <a href="families/necklace.html">necklace guide</a> distinguishes prime-power indices from mixed indices.</p>
  <p>The review compared the hypotheses with the earlier Atlas, checked the reductions and reran the eleven verification programs. The independent checks include the exceptional Hermite partition with rows of lengths eleven and five, character comparisons at good primes and complete cubic action tables. The <a href="https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/galois_actions">verification guide</a> specifies each finite calculation. The trinomial calculator requires an irreducible seed whose group contains the alternating group.</p>
  <p>These are research proofs. “Proof audited” denotes the scope of the Atlas review. Publication here carries no claim of external peer review, formal verification or priority. The Jacobi and Zernike arguments use earlier Atlas theorems. The broad two-row Hermite and mixed-index necklace questions retain their separate partial statuses.</p><h2>New classifications and extensions</h2><p>The <a href="families/hahn.html">Hahn guide</a> separates the Iliev–Xu factorization from results for a transcendental cutoff, fixed real shapes and generic parameters. The complete centered and endpoint group determinations have different parameter ranges. A general real-shape Galois classification remains open.</p><p>Each of the nineteen generic rational compositions has its own statement and verification. The group acts on blocks of preimages and the arithmetic action respects the common field of constants. Fixed cutoffs and native parameter powers have separate statements. See <a href="families/meixner.html">Meixner</a>, <a href="families/q-hahn.html">q-Hahn</a> and <a href="families/big-q-jacobi.html">big q-Jacobi</a>.</p><p>For fixed parameters, consult <a href="families/laguerre.html">Laguerre</a>, <a href="families/gegenbauer.html">Gegenbauer</a>, <a href="families/legendre.html">Legendre</a>, <a href="families/binomial-taylor.html">binomial Taylor sections</a> and <a href="families/necklace.html">necklace levels</a>. The proofs distinguish a full action on power roots from the group on the base roots. Earlier results with the same parameter range are linked from the updated record.</p><p>The separate verification report in <code>literature/reviews/2026-12-12-classifications.md</code> reconciles the two source collections, identifies deductions added in this edition and describes the finite computations. Source comparisons and numerical diagnostics do not by themselves certify an infinite theorem.</p><h2>Earlier group determinations</h2><p>An earlier review produced 33 family chapters and four shared method chapters. That review updated 24 existing group determinations. Three distinct records cover native-coordinate Carlitz powers, native-coordinate Charlier powers, and rook polynomials with independent cell activities. The broader Carlitz monomial and Charlier affine-substitution records retain partial group status.</p><p>The new proofs distinguish geometric and arithmetic groups, their actual root actions, constant fields, unit cases and forced factors. The review corrects the count to eighteen ordered Hahn endpoint shapes and retains the base variable in the reciprocal splitting-field formula. The source check compares all 5,810 mathematical expressions with the revised Markdown. Stern and Hahn finite proof inputs are replayed exhaustively; finite diagnostic samples are labelled separately from infinite-range proofs. The detailed repository review is <code>literature/reviews/2026-12-12-family-groups.md</code>.</p><h2>Selection of prominent results</h2><p>The <a href="contributions.html#new-results">${highlights.length} selected results</a> cover complete families, finitely exceptional families, full coefficient regions, or substantial uniform subfamilies. Partial statements, finite examples and proposed theorems remain in their family pages. The first-glance list requires both factorization and Galois conclusions throughout its selected range.</p><h2>Current catalogue determinations</h2><div class="table-scroll">${determinationTable}</div><h2>Proof and source verification</h2><p>The mathematical sources and finite certificates retain their existing verification requirements. The organization check additionally compares every moved proof interval, its formulas and anchors with the original rendered argument, and checks the compatibility links. The <a href="sources.html">source register</a> records attribution; the <a href="review-history.html">earlier editorial reviews</a> retain their dated proof assessments and literature comparisons.</p><p><a href="proofs.html">Families and proofs</a> · <a href="scopes.html">Exact scopes</a> · <a href="../methods.html">Methods</a></p></div>`;
  pages['named-polynomials/review.html']=finished(pageBuilder(context,'named-polynomials/review.html','Review and verification','Mathematical scopes, source attribution and preservation of the family proofs.',reviewContent));titles['named-polynomials/review.html']='Review and verification';
  // Readers following a report URL land on the relevant family guides.
  // Retain the dated source comparison once, with all of its old fragments.
  const reportIndexes=new Set(['selected-polynomial-families','polynomial-arithmetic-continuation','orthogonal-complete-irreducibility',
    'whole-polynomial-families','further-arithmetic-families','further-composition-families','uniform-classifications-overview',
    'uniform-methods-overview','rational-composition-family-index','source-audit']);
  const archives=new Set([reviewHistory,scopeSource,oldScope,...[...sourceRanges.keys()].map(notePath),...collections.flatMap(c=>(c.aliases??[]).map(alias=>`named-polynomials/collections/${alias}.html`))]);
  for(const slug of sourceSlugs){
    if(slug==='uniform-families-scope-index')continue;
    const page=notePath(slug);
    if(!pages[page])throw Error('Missing source guide '+slug);
    let html=pages[page]();
    if(reportIndexes.has(slug)){
      const owners=new Set();
      for(const [,href] of proofBody(html).html.matchAll(/\bhref="([^"]+)"/g)){
        if(/^(?:https?:|#)/i.test(href))continue;
        const [path,anchor]=href.split('#');
        const target=posix.normalize(posix.join(posix.dirname(page),path));
        const destination=routes.get(target+'#'+anchor)?.page??target;
        for(const id of noteOwners.get(destination)??recordOwners.get(anchor?.replace(/^item-/,''))??[])owners.add(id);
      }
      if(slug==='rational-composition-family-index'){
        for(const h of highlights)if(/rational-composition|fixed-cutoff-groups|fixed-third-groups/.test(h.id))owners.add(h.family);
        owners.add('laguerre');owners.add('jacobi');
      }
      if(slug==='source-audit')for(const id of ['legendre','gegenbauer','jacobi','fekete'])owners.add(id);
      const topics=[...owners].map(id=>families.get(id)).filter(f=>f&&f.kind!=='method').sort((a,b)=>a.title.localeCompare(b.title,'en'));
      if(!topics.length)throw Error('No corresponding families for '+slug);
      const guides=topics.map(f=>`<li><a href="../families/${f.id}.html">${typesetLegacy(esc(f.title),math)}</a></li>`).join('');
      const main=html.match(/<main\b[^>]*>/);
      if(!main)throw Error('Missing source page body '+slug);
      const old=html.slice(main.index+main[0].length,html.indexOf('</main>'));
      const title='Family guide to '+titles[page].replace(/^(?:Further |New |Complete )/,'');
      const body=`<div class="container narrow page-content">${nav()}<h2>Families in this report</h2><ul class="family-method-list">${guides}</ul></div>
        <details class="family-archive"><summary class="container narrow">Original report, verification and sources</summary>${old.replace(/<h1\b/g,'<h2').replaceAll('</h1>','</h2>')}</details>`;
      // The archived heading has its own legacy fragments, so do not throw it away.
      html=pageBuilder(context,page,title,'Choose a family for the current statement, proof and exceptional cases. The earlier report is preserved below for reference.',body,'Source correspondence');
      archives.add(page);
    }else{
      html=html.replace(/(<div class="container (?:narrow page-content|named-page named-prose named-note-page)">)/,'$1<aside class="named-reader family-source-notice"><p><a href="../proofs.html">Browse by family</a> · <a href="../scopes.html">Current scope index</a>. This record preserves the source report and its proof correspondence.</p></aside>');
    }
    pages[page]=finished(html);
  }
  for(const page of archives){
    const html=pages[page]().replace('</head>','<meta name="robots" content="noindex,follow"></head>');
    pages[page]=finished(html);
  }
  for(const [page,source] of originalNotes){if(sourceRanges.has(posix.basename(page,'.html'))||sourceSlugs.has(posix.basename(page,'.html')))continue;const owners=noteOwners.get(page)??[];if(!owners.length)continue;let html=pages[page]();const links=owners.map(id=>`<a href="../families/${id}.html">${typesetLegacy(esc(families.get(id).title),math)}</a>`).join(' · ');html=html.replace(/(<div class="container (?:narrow page-content|named-page named-prose named-note-page)">)/,`$1<nav class="family-breadcrumb" aria-label="Family guide">${links} · <a href="../proofs.html">All families</a></nav>`);html=html.replace(/<p class="eyebrow">Proof notes · [^<]+<\/p>/,'<p class="eyebrow">'+(owners.every(id=>families.get(id).kind==='method')?'Shared proof method':'Family proof note')+'</p>');pages[page]=finished(html);}
  // Every source interval has been audited and all original-note links resolved.
  // Release source pages before the final rewrite creates the published strings.
  originalNotes.clear();
  // Put current destinations outside preserved proof intervals. Earlier proofs
  // retain their original mathematics and anchors without competing as the
  // current statement of a theorem that has since been completed.
  for(const page of Object.keys(pages)){
    if(!page.startsWith('named-polynomials/notes/'))continue;
    const slug=posix.basename(page,'.html');
    const sources=splitTargets.get(page)?.parts.map(part=>part.source)??[slug];
    const owners=noteOwners.get(page)??[];
    const replacements=[...new Set(sources.flatMap(source=>[earlier.get(source)?.by??[]].flat()))]
      .filter(replacement=>replacement!==slug&&pages[notePath(replacement)]&&
        (sourceRanges.has(slug)||(noteOwners.get(notePath(replacement))??[]).some(id=>owners.includes(id))));
    if(!replacements.length)continue;
    const links=replacements.map(replacement=>`<a href="${replacement}.html">${typesetLegacy(esc(titles[notePath(replacement)]),math)}</a>`).join(' · ');
    const notice=`<aside class="named-reader family-current-proof-notice"><p><strong>Earlier proof.</strong> For the current statement and proof, see ${links}.</p></aside>`;
    const html=pages[page]().replace(/(<div class="container (?:narrow page-content|named-page named-prose named-note-page)[^"]*">)/,opening=>opening+notice);
    pages[page]=finished(html);
  }
  // Current-proof notices are the last consumer of the large source fragments.
  const splitNoteCount=splitTargets.size;
  splitTargets.clear();
  // A second split can also move anchors from a previously split page.
  // Keep those aliases outside the exact source intervals.
  const formerRoutes=new Set(),pendingAliases=new Map(),anchorCache=new Map();
  const pageAnchors=page=>{
    if(!anchorCache.has(page))anchorCache.set(page,new Set(ids(pages[page]())));
    return anchorCache.get(page);
  };
  function oldFragment(from,anchor,page,newAnchor=anchor){
    const route={source:from+'#'+anchor,page,anchor:newAnchor};
    if(!pages[from]||!pages[page]||!pageAnchors(page).has(newAnchor))
      throw Error('Invalid former section '+route.source);
    const href=posix.relative(posix.dirname(from),page)+'#'+newAnchor;
    if(pageAnchors(from).has(anchor)){
      const pending=pendingAliases.get(from)?.get(anchor);
      if(pending!==undefined?pending!==href:!pages[from]().includes(`id="${esc(anchor)}" data-moved-proof="${esc(href)}"`))
        throw Error('Conflicting former section '+route.source);
    }else{
      if(!pendingAliases.has(from))pendingAliases.set(from,new Map());
      pendingAliases.get(from).set(anchor,href);
      pageAnchors(from).add(anchor);
    }
    routes.set(route.source,{page,anchor:newAnchor});
    formerRoutes.add(route.source);
  }
  const currentResultIds=new Map(highlights.flatMap(result=>[result.id,...(result.aliases??[])].map(id=>[id,result])));
  for(const retired of retiredHighlights){
    const scope=retired.entryId??retired.entryIds[0],destination=familyPath(retired.family);
    for(const id of [retired.id,...(retired.aliases??[])]){
      const current=currentResultIds.get(id);
      if(current){
        if(current.family!==retired.family)oldFragment(destination,'result-'+id,familyPath(current.family),'result-'+current.id);
        continue;
      }
      for(const from of ['named-polynomials.html','named-polynomials/contributions.html',destination])oldFragment(from,'result-'+id,destination,'scope-'+scope);
    }
  }
  for(const c of configurations)for(const [source,fragments] of Object.entries(c.formerSections??{})){
    for(const [anchor,target] of Object.entries(fragments))oldFragment(notePath(source),anchor,notePath(target));
  }
  oldFragment(familyPath('zernike'),'scope-legendre-parity',familyPath('legendre'));
  oldFragment(familyPath('q-bateman-fourier'),'scope-q-bateman-and-q-pasternack-polynomials-multiplicative-fourier-coordinate',
    familyPath('q-pasternack'));
  // Append once per page. Repeatedly scanning and rewriting the large catalogue
  // can retain a full intermediate string for every compatibility fragment.
  for(const [page,aliases] of pendingAliases){
    const markup=[...aliases].map(([anchor,href])=>`<span id="${esc(anchor)}" data-moved-proof="${esc(href)}"></span>`).join('');
    pages[page]=finished(pages[page]().replace('</main>',markup+'</main>'));
  }
  pendingAliases.clear();anchorCache.clear();
  const activeNotes=new Set([...families.values()].flatMap(f=>f.notes));
  reader.publish(pages,activeNotes,routes);
  for(const page of Object.keys(pages))pages[page]=finished(rebase(pages[page](),page,page,routes,defaults));
  const report={collections:collections.length,directoryItems:activeTopics.reduce((n,[,fs])=>n+fs.length,0),formerRoutes:[...formerRoutes],archives:[...archives].sort(),date:editionDate,originalNotes:originalNoteCount,splitSources:sourceRanges.size,splitNotes:splitNoteCount,proofNotes:activeNotes.size,families:familyGroups.reduce((n,[,fs])=>n+fs.length,0),sharedMethods:(groups.get('methods')??[]).length,highlights:highlights.length,scopedRecords:records.length,mappedRecords:recordOwners.size,unassignedNotes:unassigned.map(([p])=>p),unassignedRecords:records.filter(r=>!recordOwners.has(r.id)).map(r=>({id:r.id,title:r.title})),catalogueRecords:catalogueRecordAudit,sources:audit,routes:[...routes].map(([source,target])=>({source,...target}))};
  pages['named-polynomials.html']=finished(pages['named-polynomials.html']().replace(/\b\d+ proof chapters\b/,`${report.families} family guides · ${report.proofNotes} proof chapters`));
  await mkdir(new URL('.build/',root),{recursive:true});await writeFile(new URL('.build/family-organization-audit.json',root),JSON.stringify(report,null,2)+'\n');
  console.log(`Organized ${report.families} families; split ${report.splitSources} composite notes into ${report.splitNotes} family notes; curated ${report.highlights} results.`);
  return report;
}
