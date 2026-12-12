// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
import { cp, mkdir, readFile, readdir, rm, writeFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import katex from 'katex';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
import { validateContent, QUESTION_STATUSES, resolveQuestionAliases } from './validate-content.mjs';
import { loadComments, renderComments } from './comments.mjs';
import { loadDiagrams } from './validate-diagrams.mjs';
import { renderDiagram } from './diagrams.mjs';
import { loadNamedPolynomials } from './named-polynomials.mjs';
import { familyLinkRewriter } from './family-organization.mjs';
import { loadSubjectGuides, referenceSubjectMap } from './subject-guides.mjs';

const owner = 'Khai-Hoan Nguyen-Dang';
const copyright = `© 2026 ${owner}. All rights reserved.`;
const root = new URL('../', import.meta.url);
const commentsConfig = await loadComments(root);
const siteURL = new URL(process.env.SITE_URL ?? 'https://khaihoanmath.github.io/polynomial-arithmetic-atlas/');
if (!['http:', 'https:'].includes(siteURL.protocol)) throw Error('SITE_URL must use HTTP or HTTPS');
if (!siteURL.pathname.endsWith('/')) siteURL.pathname += '/';
await validateContent(fileURLToPath(root));
const path = name => new URL(name, root);
const read = async name => JSON.parse(await readFile(path(name), 'utf8'));
const subjects = await read('content/subjects.json');
const subjectGuides = await loadSubjectGuides(fileURLToPath(root));
const guideBySubject = new Map(subjectGuides.map(guide=>[guide.id,guide]));
const catalogue = await read('content/references.json');
const refs = catalogue.references;
const byRef = new Map(refs.map(r => [r.id, r]));
const files = (await readdir(path('content/articles'))).filter(f => f.endsWith('.json')).sort();
const articleOrder=['foundations','field-extensions','galois-correspondence','modular-irreducibility','eisenstein-dumas','newton-polygons','archimedean-criteria','integer-values','finite-fibre-traces','sparse-gaps','capelli-composition','frobenius','discriminants','ramification-inertia','permutation-groups','resolvents','reciprocity','trinomials','taylor','taylor-prescriptions','laguerre','orthogonal-families','krawtchouk','kaneko-zagier','laguerre-negative-parameters','eulerian','bernoulli-euler','fekete','truncated-binomial','stern-polynomials','newman-pentanomials','touchard','chromatic-polynomials','tutte-polynomials','ehrhart-polynomials','hecke-polynomials','eisenstein-zero-polynomials','height-counting','random-models','littlewood','factor-reversal','random-matrices','random-reciprocal','twisted-reciprocity','specialization','exceptional-specializations','critical-points-monodromy','branched-covers','character-jet-interpolation','generic-polynomials','inverse-galois','composition-iteration','polynomial-decomposition','polynomial-stability','arboreal-galois','critical-parameter-polynomials','finite-field-structure','finite-field-irreducibility','finite-field-constructions','finite-field-bases','finite-field-factorization-statistics','sparse-finite-fields','multivariate-irreducibility','multivariate-newton-polytopes','separated-variable-polynomials','polynomial-fibers','multivariate-factorization','factorization-algorithms','sparse-factorization','galois-computation'];
const entries = resolveQuestionAliases((await Promise.all(files.map(f => read(`content/articles/${f}`)))).flat()).sort((a,b)=>(articleOrder.includes(a.id)?articleOrder.indexOf(a.id):999)-(articleOrder.includes(b.id)?articleOrder.indexOf(b.id):999));
const checked = [catalogue.checked_through, ...entries.map(e => e.checked ?? '')].sort().at(-1);
const byId = new Map(entries.map(e => [e.id, e]));
const diagrams = await loadDiagrams(fileURLToPath(root));
diagrams.sort((a,b)=>articleOrder.indexOf(a.placements[0].article)-articleOrder.indexOf(b.placements[0].article));
const diagramsAt = (article,section) => diagrams.filter(d=>d.placements.some(p=>p.article===article&&(!section||p.afterSection===section)));
const diagramURL = d => `articles/${d.placements[0].article}.html#diagram-${d.id}`;
const diagramConnections = article => diagrams.filter(d=>!diagramsAt(article).includes(d)&&(d.nodes.some(n=>n.article===article)||(d.related??[]).some(r=>r.article===article)));

const bySubject = new Map(subjects.map(s => [s.id, s]));
const allQuestions = entries.flatMap(e => (e.questions ?? []).map(q => ({ ...q, article: e.id, subject: e.subject })));
const questions = allQuestions.filter(q=>!q.aliasOf);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const text = s => {
  const blocks=[];
  const masked=String(s??'').replace(/\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)/g,m=>{blocks.push(m);return `@@M${blocks.length-1}@@`;});
  return masked.replace(/<[^>]*>/g,' ').replace(/@@M(\d+)@@/g,(_,i)=>blocks[Number(i)]).replace(/\s+/g,' ').trim();
};
const math = s => String(s ?? '').replace(/\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)/g, (_, display, inline) => katex.renderToString((display ?? inline).replace(/&(?:lt|gt|amp|quot|#39);/g, e=>({'&lt;':'<','&gt;':'>','&amp;':'&','&quot;':'"','&#39;':"'"}[e])), {displayMode: display !== undefined, throwOnError: true, strict:'error'}));
const prose = s => math(esc(String(s??'').replace(/\$([^$]+)\$/g,(_,m)=>'\\('+m+'\\)')));
const route = id => `articles/${id}.html`;
const date = d => new Intl.DateTimeFormat('en-GB', {day:'numeric', month:'short', year:'numeric', timeZone:'UTC'}).format(new Date(`${d}T00:00:00Z`));
const allCites = e => [...(e.sections ?? []).flatMap(s => s.citations ?? []), ...(e.questions ?? []).flatMap(q => q.citations ?? []), ...diagramsAt(e.id).flatMap(d=>d.sources)];
const uses = new Map(refs.map(r => [r.id, entries.filter(e => allCites(e).some(c => c.key === r.id))]));
const referenceSubjects = referenceSubjectMap(refs,subjects,entries,subjectGuides,allCites);
const guideUses = new Map(refs.map(r=>[r.id,subjectGuides.filter(guide=>[...guide.citations,...guide.featuredReferences].some(c=>c.key===r.id))]));
const editorText = r => r.editors ?? r.editor ?? '';
const creatorText = r => String(r.author_role==='editors'||!r.authors ? `${editorText(r)} (editors)` : r.authors).replace(/[{}]/g, '');
const editionText = r => r.edition ? `Edition ${r.edition}` : '';
const publicationText = r => [editorText(r)&&r.author_role!=='editors'&&r.authors ? `In ${editorText(r)} (editor${editorText(r).includes(' and ')?'s':''})` : '', r.venue, r.publisher && !r.venue?.includes(r.publisher) ? r.publisher : '', r.series && !r.venue?.includes(r.series) ? r.series : '', r.volume ? `${r.type==='book'?'vol. ':''}${r.volume}${r.issue ? `(${r.issue})` : ''}` : '', r.report_number ? `Report ${r.report_number}` : '', r.article ? `Article ${r.article}` : '', r.pages ? String(r.pages).replaceAll('--', '–') : '', r.year].filter(Boolean).join(', ');
const sentenceList = parts => parts.filter(Boolean).map(s=>String(s).replace(/\.+$/, '')).join('. ') + '.';
const citationText = r => sentenceList([creatorText(r), r.title, editionText(r), publicationText(r)]) + ' ' + (r.doi && r.doi_resolves !== false ? 'https://doi.org/'+r.doi : r.url);
const badges = e => `<span class="tag">${esc(e.kind)}</span><span>${esc(e.level)}</span><span>${prose(e.field)}</span>`;
const subjectRefs = s => refs.filter(r => referenceSubjects.get(r.id).has(s.id));
const articleSearch = e => [e.title, e.summary, e.kind, e.field, e.status, bySubject.get(e.subject)?.title, ...(e.questionsAnswered ?? []), ...diagramsAt(e.id).flatMap(d=>[d.title,d.summary,d.scope,...d.nodes.map(n=>n.label)]), ...e.sections.map(s => text(s.title)), ...allCites(e).map(c => c.key)].join(' ');
const citationLink = (c, base='') => {
  const r = byRef.get(c.key);
  if (!r) throw Error(`Unknown citation ${c.key}`);
  return `<li><a class="citation-key" href="${base}bibliography.html#${esc(c.key)}">${esc(c.key)}</a>${c.locator ? `<span class="citation-locator"> · ${prose(c.locator)}</span>` : ''}${c.note ? `<span class="citation-note">${prose(c.note)}</span>` : ''} <a class="source-external" href="${esc(r.url)}">${esc(r.url_label??'Source')} ↗</a></li>`;
};
const citations = (cs, base='') => cs?.length ? `<details class="section-citations"><summary>References <span>${cs.length}</span></summary><ul>${cs.map(c => citationLink(c,base)).join('')}</ul></details>` : '';
const anchor = id => esc(id);

if (byId.size !== entries.length) throw Error('Duplicate article IDs');
if (byRef.size !== refs.length) throw Error('Duplicate reference IDs');
for (const e of entries) {
  if (!bySubject.has(e.subject) || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(e.id)) throw Error(`Invalid article ${e.id}`);
  if (!e.sections?.length || !e.title || !e.summary) throw Error(`Incomplete article ${e.id}`);
  const ids = e.sections.map(s => s.id);
  if (new Set(ids).size !== ids.length) throw Error(`Duplicate section in ${e.id}`);
  for (const c of allCites(e)) if (!byRef.has(c.key)) throw Error(`Missing reference ${c.key} in ${e.id}`);
  for (const rel of [...(e.related ?? []).map(r => r.id), ...(e.prerequisites ?? [])]) if (!byId.has(rel)) throw Error(`Missing relation ${e.id} → ${rel}`);
}
if(new Set(questions.map(q=>q.id)).size !== questions.length) throw Error('Duplicate question IDs');

function brand(base='') {return `<a class="brand" href="${base}index.html"><span class="brand-mark" aria-hidden="true">𝑃</span><span>Polynomial<br>Arithmetic Atlas</span></a>`;}
function layout({title,description,content,base='',active='',home=false}) {
  const nav=[['subjects','subjects.html','Subjects'],['named','named-polynomials.html','Polynomial Families'],['methods','methods.html','Methods'],['questions','questions.html','Questions']];
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="${esc(description)}"><meta name="author" content="${owner}"><meta name="copyright" content="${copyright}"><meta name="theme-color" content="#112e2a"><title>${esc(title)} · Polynomial Arithmetic Atlas</title><link rel="icon" href="${base}assets/favicon.png"><link rel="stylesheet" href="${base}assets/vendor/katex.min.css"><link rel="stylesheet" href="${base}assets/site.css"><link rel="stylesheet" href="${base}assets/diagrams.css"><link rel="stylesheet" href="${base}assets/named-polynomials.css"><script defer src="${base}assets/named-polynomials.js"></script><script defer src="${base}assets/site.js"></script>${commentsConfig.enabled&&!home?`<link rel="stylesheet" href="${base}assets/comments.css"><script defer src="${base}assets/comments.js"></script>`:''}<noscript><style>.prime-panel[hidden]{display:block!important;margin-top:24px}.prime-options,.filter-form{display:none!important}</style></noscript></head><body class="${home?'home':'inner'}"><a class="skip-link" href="#main">Skip to content</a><header class="site-header"><div class="container header-inner">${brand(base)}<button class="nav-toggle" aria-expanded="false" aria-controls="main-nav">Menu</button><nav class="main-nav" id="main-nav" aria-label="Main navigation">${nav.map(([id,href,label])=>`<a href="${base}${href}"${active===id?' aria-current="page"':''}>${label}</a>`).join('')}<a class="search-link" href="${base}search.html">Search <span aria-hidden="true">⌕</span></a></nav></div></header><main id="main">${content}</main><footer class="site-footer"><div class="container footer-top">${brand(base)}<div><a href="${base}about.html">About</a><a href="${base}copyright.html">Copyright</a><a href="${base}bibliography.html"${active==='bibliography'?' aria-current="page"':''}>References</a></div></div><div class="container footer-bottom"><span>${copyright}<br>Literature checked through ${date(checked)}</span><a href="#main">Back to top ↑</a></div></footer></body></html>`.replaceAll('↗','<span class="arrow-up" aria-hidden="true"></span>');
}
function banner(title,summary='',eyebrow='') {return `<section class="page-banner"><div class="container">${eyebrow?`<p class="eyebrow">${esc(eyebrow)}</p>`:''}<h1>${prose(title)}</h1>${summary?`<p class="page-summary">${prose(summary)}</p>`:''}</div></section>`;}
function articleCard(e,base='',heading='h3') {return `<article class="entry-card" data-filter-item data-subject="${esc(e.subject)}" data-kind="${esc(e.kind)}" data-status="${esc(e.status === 'Preprint boundary' ? 'Preprint' : e.status)}" data-search="${esc(articleSearch(e))}"><div class="card-meta">${badges(e)}</div><${heading}><a href="${base}${route(e.id)}">${prose(e.title)}</a></${heading}><p>${prose(e.summary)}</p><a class="card-link" href="${base}${route(e.id)}">Article <span aria-hidden="true">↗</span></a></article>`;}
function searchControls({placeholder='Search articles…',subject=true,kind=false,statuses=[],noun='articles'}={}) {return `<form class="filter-form" data-filter-form data-noun="${esc(noun)}" role="search"><div class="filter-controls"><label class="search-field"><span class="visually-hidden">Search ${esc(noun)}</span><span aria-hidden="true">⌕</span><input type="search" name="q" placeholder="${esc(placeholder)}" autocomplete="off"></label>${subject?`<label><span class="visually-hidden">Subject</span><select name="subject"><option value="">All subjects</option>${subjects.map(s=>`<option value="${s.id}">${esc(s.title)}</option>`).join('')}</select></label>`:''}${kind?`<label><span class="visually-hidden">Type</span><select name="kind"><option value="">All types</option>${[...new Set((noun==='references'?refs:entries).map(e=>e.kind))].sort().map(k=>`<option>${k}</option>`).join('')}</select></label>`:''}${statuses.length?`<label><span class="visually-hidden">Status</span><select name="status"><option value="">All statuses</option>${statuses.map(s=>`<option>${esc(s)}</option>`).join('')}</select></label>`:''}<button type="reset" class="reset-button">Reset</button></div><div class="filter-status"><p data-filter-count role="status" aria-live="polite"></p><label class="sort-field">Sort <select name="sort"><option value="default">Recommended order</option><option value="title">Title A–Z</option>${noun==='references'?'<option value="newest">Newest first</option>':''}</select></label></div></form><p class="empty-state" data-empty hidden>No matches. Try fewer words or reset the filters.</p>`;}
function homePage(){
 return layout({home:true,title:'Polynomials and Galois groups',description:'Results, methods and references on polynomial irreducibility and Galois groups.',content:`
  <section class="home-intro"><div class="container">
   <h1>Polynomials<br>and Galois groups</h1>
   <p>Results, methods and references.</p>
   <div class="home-actions"><a class="button button-primary" href="subjects.html">Subjects</a><a class="button button-secondary" href="reading.html">Reading guide</a><a class="button button-secondary" href="named-polynomials.html">Status of polynomial families</a></div>
  </div></section>`});
}

function subjectPage(subject) {
 const list=entries.filter(e=>e.subject===subject.id);
 const references=subjectRefs(subject);
 const guide=guideBySubject.get(subject.id);
 const steps=guide.steps.map(step=>{
  const entry=step.article?byId.get(step.article):null;
  return `<li><a href="../${entry?route(entry.id):esc(step.page)}">${prose(entry?.title??step.title)}</a><p>${prose(step.why)}</p></li>`;
 }).join('');
 const selected=guide.featuredReferences.map(feature=>{
  const reference=byRef.get(feature.key);
  return `<li><a href="../bibliography.html#${esc(reference.id)}">${prose(reference.title)}</a><span class="reference-byline">${esc(creatorText(reference))}${reference.year?` · ${reference.year}`:''}</span><p>${prose(feature.why)}</p>${feature.locator?`<p class="reference-locator"><strong>Read:</strong> ${prose(feature.locator)}</p>`:''}<p class="reference-status">${esc(reference.status)}</p><a class="source-external" href="${esc(reference.url)}">${esc(reference.url_label??'Read the source')} ↗</a></li>`;
 }).join('');
 const connections=guide.connections.map(id=>bySubject.get(id));
 return layout({title:subject.title,description:subject.summary,base:'../',active:'subjects',content:
  banner(subject.title,subject.summary,`Subject ${String(subjects.indexOf(subject)+1).padStart(2,'0')} / ${subjects.length}`)+
  `<div class="container page-content"><nav class="subject-intro" aria-label="Subject sections"><div><a href="#reading-path">Reading path</a>${list.length?'<a href="#articles">Articles</a>':''}<a href="#selected-references">Selected references</a></div><a href="../bibliography.html?subject=${subject.id}">${references.length} linked sources →</a></nav>
  <section class="subject-overview" aria-label="Scope"><p>${prose(guide.intro)}</p></section>
  <div class="subject-guide-columns"><section class="subject-reading" id="reading-path"><h2>Where to begin</h2><ol>${steps}</ol></section><section class="subject-scope" id="scope-notes"><h2>Keep the hypotheses in view</h2><ul>${guide.pitfalls.map(p=>`<li>${prose(p)}</li>`).join('')}</ul>${citations(guide.citations,'../')}</section></div>
  ${list.length?`<section class="section-spaced" id="articles"><h2>Articles in this subject</h2><div class="entry-grid">${list.map(e=>articleCard(e,'../','h3')).join('')}</div></section>`:''}
  <section class="section-spaced subject-references" id="selected-references"><h2>Selected references</h2><p class="section-intro">The sources below provide a starting point. Their annotations explain the role of each text; the bibliography gives publication details and further links.</p><ol class="compact-reference-list">${selected}</ol><a class="text-link" href="../bibliography.html?subject=${subject.id}">Browse all ${references.length} sources linked to this subject →</a></section>
  <section class="section-spaced subject-connections"><h2>Continue to another subject</h2><div>${connections.map(s=>`<a href="${s.id}.html">${esc(s.title)}<span>${prose(s.summary)}</span></a>`).join('')}</div></section></div>`});
}
function subjectsPage(){return layout({title:'Subjects',description:'Twelve connected areas of polynomial arithmetic, from foundations to current research.',active:'subjects',content:banner('Subjects','Choose a subject for a reading path, precise scope cautions, and selected references.')+`<div class="container page-content subject-directory">${subjects.map((s,i)=>{const count=entries.filter(e=>e.subject===s.id).length;return `<article class="subject-row"><span class="subject-number">${String(i+1).padStart(2,'0')}</span><div><h2><a href="subjects/${s.id}.html">${esc(s.title)}</a></h2><p>${prose(s.summary)}</p><div class="subject-meta">${count?`${count} ${count===1?'article':'articles'} · `:''}Reading guide · ${subjectRefs(s).length} linked sources</div></div><a class="row-arrow" href="subjects/${s.id}.html" aria-label="Explore ${esc(s.title)}">↗</a></article>`;}).join('')}</div>`});}
function articlePage(e){
 const s=bySubject.get(e.subject);const connectedDiagrams=diagramConnections(e.id);const keys=[...new Set(allCites(e).map(c=>c.key))];const inbound=entries.filter(x=>(x.related??[]).some(r=>r.id===e.id)||(x.prerequisites??[]).includes(e.id));
 return layout({title:e.title,description:text(e.summary),base:'../',active:e.kind==='method'?'methods':'subjects',content:`<section class="article-banner"><div class="container"><a class="back-link" href="../subjects/${s.id}.html">← ${esc(s.title)}</a><div class="article-meta">${badges(e)}<span class="status-badge">${esc(e.status === 'Preprint boundary' ? 'Preprint' : e.status)}</span></div><h1>${prose(e.title)}</h1><p class="article-deck">${prose(e.summary)}</p><p class="review-date">Sources checked ${date([e.checked??checked,...diagramsAt(e.id).map(d=>d.checked)].sort().at(-1))} · ${Math.max(2,Math.ceil((e.sections.reduce((n,s)=>n+text(s.body).split(/\s+/).length,0)+diagramsAt(e.id).reduce((n,d)=>n+text(d.body).split(/\s+/).length,0))/190))} min read</p></div></section><div class="container article-layout"><aside class="article-aside"><nav aria-label="On this page"><p class="aside-label">On this page</p>${e.sections.map(s=>`<a href="#${anchor(s.id)}">${prose(s.title)}</a>${diagramsAt(e.id,s.id).map(d=>`<a class="aside-diagram" href="#diagram-${esc(d.id)}">↳ ${prose(d.title)}</a>`).join('')}`).join('')}${e.questions?.length?'<a href="#question-register">Questions</a>':''}<a href="#connections">Related topics</a><a href="#references">References</a></nav>${e.prerequisites?.length?`<div class="prerequisites"><p class="aside-label">Prerequisites</p>${e.prerequisites.map(id=>`<a href="${id}.html">${prose(byId.get(id).title)}</a>`).join('')}</div>`:''}</aside><article class="article-body">${e.questionsAnswered?.length?`<section class="article-orientation"><p class="aside-label">Overview</p><ul>${e.questionsAnswered.map(q=>`<li>${prose(q)}</li>`).join('')}</ul></section>`:''}${e.sections.map(s=>`<section class="article-section" id="${anchor(s.id)}"><h2>${prose(s.title)}</h2>${math(s.body)}${lab.filter(l=>l.article===e.id&&l.section===s.id).map(articleExample).join('')}${citations(s.citations,'../')}${diagramsAt(e.id,s.id).map(d=>renderDiagram(d,{base:'../',byRef,byId,prose,math,svgHref:`../assets/diagrams/${d.id}.svg`})).join('')}</section>`).join('')}${e.questions?.length?`<section class="article-section" id="question-register"><h2>Questions</h2>${e.questions.map(q=>questionCard({...q,article:e.id,subject:e.subject},'../',false)).join('')}</section>`:''}<section class="article-section connections-section" id="connections"><h2>Related topics</h2>${connectedDiagrams.length?`<div class="diagram-backlinks"><h3>Connected diagrams</h3><ul>${connectedDiagrams.map(d=>`<li><a href="../${diagramURL(d)}">${prose(d.title)}</a><span> · ${esc(d.status)}</span></li>`).join('')}</ul><a class="text-link" href="../diagrams.html">Browse all diagrams →</a></div>`:''}<div class="connection-list">${(e.related??[]).map(r=>`<a href="${r.id}.html"><span>${esc(r.relation)}</span><h3>${prose(byId.get(r.id).title)}</h3><p>${prose(r.why)}</p></a>`).join('')}</div>${inbound.length?`<details class="backlinks"><summary>Linked from ${inbound.length} articles</summary><ul>${inbound.map(x=>`<li><a href="${x.id}.html">${prose(x.title)}</a></li>`).join('')}</ul></details>`:''}</section><section class="article-section source-section" id="references"><h2>References</h2><ol>${keys.map(key=>{const r=byRef.get(key);return `<li><a href="../bibliography.html#${esc(key)}">${prose(r.title)}</a><p>${esc(sentenceList([creatorText(r), editionText(r), publicationText(r)]))}</p><a class="text-link" href="${esc(r.url)}">${esc(r.url_label??'Read the source')} ↗</a></li>`;}).join('')}${!keys.length?(e.sources??[]).map(r=>`<li><a href="${esc(r.url)}">${esc(r.label)}</a><p>${esc(r.detail)}</p></li>`).join(''):''}</ol></section></article></div>`});}
function diagramsPage(){
 return layout({title:'Diagrams',description:'Linked arguments connecting polynomial families, proof methods, and exact theorem references.',active:'diagrams',content:banner('Diagrams','Follow the connections between objects, methods, and results.')+`<div class="container page-content"><div class="diagram-introduction"><p>Each diagram sits beside its mathematical explanation. Follow a node to the relevant article, or an arrow label to the exact source and hypotheses.</p><p><strong>→</strong> Deduction or flow of information. <strong>↔</strong> Equivalence. <strong>AND</strong> Joint requirements. <strong>OR</strong> Alternatives. Dashed arrows depend on a preprint claim; they keep the same logical direction.</p><p>Scope and publication status are stated separately. Proved denotes an argument independently audited in its stated scope; the source type is recorded separately. A checked citation by itself records source inspection, rather than a full proof audit.</p></div>${searchControls({noun:'diagrams',placeholder:'Search objects, methods, results, or sources…',statuses:['Classical','Published','Proved','Claimed','Conditional']})}<div class="entry-grid diagram-directory" data-filter-list>${diagrams.map((d,i)=>{const a=byId.get(d.placements[0].article);return `<article class="entry-card diagram-card" id="map-${esc(d.id)}" data-filter-item data-subject="${esc(a.subject)}" data-status="${esc(d.status)}" data-search="${esc([d.title,d.summary,d.scope,d.status,a.title,...d.nodes.map(n=>n.label),...d.sources.map(r=>r.key)].join(' '))}"><div class="card-meta"><span class="tag">${esc(d.status)}</span><span>${String(i+1).padStart(2,'0')}</span></div><h2><a href="${diagramURL(d)}">${prose(d.title)}</a></h2><p>${prose(d.summary)}</p><p class="diagram-card-home">In <a href="${route(a.id)}">${prose(a.title)}</a></p><a class="card-link" href="${diagramURL(d)}">Explore the diagram <span aria-hidden="true">↗</span></a></article>`;}).join('')}</div></div>`});
}

function questionCard(q,base='',filter=true){const heading=filter?'h2':'h3';return `<article class="question-card" id="question-${esc(q.id)}"${filter?` data-filter-item data-subject="${esc(q.subject)}" data-status="${esc(q.status)}" data-search="${esc([q.title,q.scope,text(q.body),q.status].join(' '))}"`:''}>${filter?allQuestions.filter(a=>a.aliasOf===q.id).map(a=>`<span id="question-${esc(a.id)}" aria-hidden="true"></span>`).join(''):''}<div class="question-meta"><span class="status-badge ${q.status==='Open'?'status-open':''}">${esc(q.status)}</span><span>${esc(bySubject.get(q.subject)?.title)}</span></div><${heading}>${prose(q.title)}</${heading}><p class="question-scope"><strong>Scope.</strong> ${prose(q.scope)}</p><div class="question-body">${math(q.body)}</div>${citations(q.citations,base)}${filter?`<a class="text-link" href="${base}${route(q.article)}#question-${esc(q.id)}">Related article →</a>`:''}${commentsConfig.enabled?`<a class="text-link question-discuss" href="${base}comments.html?thread=${encodeURIComponent('question:'+q.id)}#comments">Discuss this question →</a>`:''}</article>`;}
function questionsPage(){return layout({title:'Questions',description:'Open questions, conjectures, and known results, with references.',active:'questions',content:banner('Questions','Known results, conjectures, and open problems.')+`<div class="container page-content"><div class="search-tabs"><span aria-current="page">All questions</span><a href="problems.html">Browse by family</a></div><div class="editor-note"><strong>Settled:</strong> proved in published work. <strong>Claimed:</strong> a proof is given or claimed in a preprint or unpublished work. <strong>Open:</strong> an unresolved question or conjecture in published work or a preprint. <strong>Research direction:</strong> a suggested topic for further study. Status reflects the cited sources.</div>${searchControls({noun:'questions',placeholder:'Search questions…',statuses:QUESTION_STATUSES})}<div class="question-list" data-filter-list>${questions.map(q=>questionCard(q)).join('')}</div></div>`});}

function problemsPage(){
 const statuses=new Set(['Open','Claimed']);
 const families=entries.map(e=>({entry:e,problems:(e.questions??[]).filter(q=>statuses.has(q.status)&&q.citations?.length)})).filter(({problems})=>problems.length);
 const cards=families.map(({entry:e,problems})=>{
  const search=[articleSearch(e),...problems.flatMap(q=>[q.title,q.scope,text(q.body),q.status,...q.citations.map(c=>{const r=byRef.get(c.key);return [c.key,c.locator,r.authors,r.title].join(' ');})])].join(' ');
  return `<article class="question-card problem-family" id="${esc(e.id)}" data-filter-item data-subject="${esc(e.subject)}" data-title="${esc(e.title)}" data-search="${esc(search)}"><div class="question-meta"><span>${esc(bySubject.get(e.subject)?.title)}</span><span>Sources checked ${date(e.checked??checked)}</span></div><h2><a href="${route(e.id)}">${prose(e.title)}</a></h2>${problems.map(q=>`<section class="question-body"><span class="status-badge ${q.status==='Open'?'status-open':''}">${esc(q.status)}</span><h3><a href="${route(e.id)}#question-${esc(q.id)}">${prose(q.title)}</a></h3><p class="question-scope"><strong>Scope.</strong> ${prose(q.scope)}</p>${citations(q.citations)}</section>`).join('')}</article>`;
 }).join('');
 return layout({title:'Questions by family',description:'Source-attributed questions and conjectures on polynomial families and related topics.',active:'questions',content:banner('Questions by family','Questions on polynomial families and related topics.')+`<div class="container page-content"><div class="search-tabs"><a href="questions.html">All questions</a><span aria-current="page">Browse by family</span></div><div class="editor-note">Open includes questions and conjectures. Claimed means a proof is given or claimed in a preprint or unpublished work. Sources checked through ${date(checked)}; later work may change a question’s status.</div>${searchControls({noun:'topics',placeholder:'Search by family or theorem…'})}<div class="question-list" data-filter-list>${cards}</div></div>`});
}
function referenceCard(r) {
 const used=uses.get(r.id)??[];
 const selectedIn=guideUses.get(r.id)??[];
 const linkedSubjects=subjects.filter(subject=>referenceSubjects.get(r.id).has(subject.id));
 const urls=[...new Set(r.verification_urls??[])];
 return `<article class="reference" id="${esc(r.id)}" data-filter-item data-subject="${linkedSubjects.map(subject=>subject.id).join(' ')}" data-kind="${esc(r.kind)}" data-year="${r.year??0}" data-title="${esc(r.title)}" data-search="${esc([r.id,r.authors,r.editors,r.editor,r.title,r.year,r.venue,r.publisher,r.series,r.annotation,r.doi,r.arxiv,r.status,r.group,...linkedSubjects.map(subject=>subject.title)].join(' '))}"><div class="reference-number">${String(r.number??refs.indexOf(r)+1).padStart(3,'0')}</div><div class="reference-content"><div class="reference-top"><span class="tag">${esc(r.kind)}</span><span>${r.year??'Undated'}</span><code>${esc(r.id)}</code></div><h2>${prose(r.title)}</h2><p class="citation-text">${esc(sentenceList([creatorText(r), editionText(r), publicationText(r)]))}</p><p class="reference-annotation">${prose(r.annotation)}</p>
  <div class="reference-links"><a href="${esc(r.url)}">${esc(r.url_label??'Source')} ↗</a>${r.doi?(r.doi_resolves===false?`<span>DOI: <code>${esc(r.doi)}</code></span>`:`<a href="https://doi.org/${esc(r.doi)}">DOI</a>`):''}${r.open_url&&r.open_url!==r.url?`<a href="${esc(r.open_url)}">Open text ↗</a>`:''}${r.arxiv&&!r.url.includes('arxiv.org')?`<a href="https://arxiv.org/abs/${esc(r.arxiv)}">arXiv ↗</a>`:''}<button type="button" class="copy-citation" data-copy="${esc(citationText(r))}">Copy citation</button><a href="#${esc(r.id)}" class="permalink" aria-label="Permanent link to ${esc(r.id)}">#</a></div>
  <details class="reference-details"><summary>Publication status, source checks, and related reading</summary><p><strong>Status:</strong> ${esc(r.status)}${r.accessed?` · source checked ${esc(r.accessed)}`:''}</p>${r.note?`<p>${prose(r.note)}</p>`:''}${r.metadata_note?`<p>${prose(r.metadata_note)}</p>`:''}${urls.length?`<ul>${urls.map(u=>`<li><a href="${esc(u)}">${esc(u)}</a></li>`).join('')}</ul>`:''}<p><strong>Subjects:</strong> ${linkedSubjects.map(subject=>`<a href="subjects/${subject.id}.html">${esc(subject.title)}</a>`).join(' · ')}</p>${used.length?`<p><strong>Cited in articles:</strong> ${used.map(e=>`<a href="${route(e.id)}">${prose(e.title)}</a>`).join(' · ')}</p>`:''}${selectedIn.length?`<p><strong>Used in subject guides:</strong> ${selectedIn.map(guide=>`<a href="subjects/${guide.id}.html#${guide.featuredReferences.some(reference=>reference.key===r.id)?'selected-references':'scope-notes'}">${esc(bySubject.get(guide.id).title)}</a>`).join(' · ')}</p>`:''}</details></div></article>`;
}
function bibliographyPage(){return layout({title:'Annotated bibliography',description:`${refs.length} annotated references on polynomial irreducibility, Galois groups, and related methods.`,active:'bibliography',content:banner('References',`${refs.length} books, papers, notes, databases, and software sources.`)+`<div class="container page-content"><div class="catalogue-note"><p>Each record gives an annotation, publication details, and source links. Expand it for publication status, the edition or record checked, and related reading. Full-text access depends on the provider.</p><p>Subject filters include a reference’s original category and the subjects that cite or recommend it. A reference may therefore appear under several subjects. <a href="subjects.html">Browse the subject guides →</a></p></div>${searchControls({placeholder:'Search authors, titles, theorems, or citation keys…',kind:true,noun:'references'})}<div class="reference-list" data-filter-list>${refs.map(referenceCard).join('')}</div></div>`});}
function searchPage(){return layout({title:'Search the atlas',description:'Search explanatory articles by method, subject, field, theorem, or citation key.',content:banner('Search')+`<div class="container page-content"><div class="search-tabs"><span aria-current="page">Articles</span><a href="named-polynomials.html">Polynomial Families</a><a href="diagrams.html">Diagrams</a><a href="bibliography.html">References</a><a href="questions.html">Questions</a></div>${searchControls({kind:true})}<div class="entry-grid" data-filter-list>${entries.map(e=>articleCard(e,'','h2')).join('')}</div></div>`});}

let navigation={};try{navigation=await read('content/navigation.json');}catch{}
function methodsPage(){
 const methods=entries.filter(e=>['method','algorithm'].includes(e.kind));
 const matrix=navigation.methods??navigation.methodSelection??[];
 const contributions=navigation.methodContributions??[];
 const highlights=contributions.length?`
 <section aria-labelledby="new-methods">
  <header class="section-heading"><div><h2 id="new-methods">New methods at a glance</h2></div></header>
  <p>Each entry distinguishes the argument developed in the notes from its cited classical inputs, and gives the hypotheses needed for its applications.</p>
  <div class="method-contributions">${contributions.map(m=>`
   <article class="entry-card" id="method-${esc(m.id)}">
    <h3><a href="${route(m.article)}#${esc(m.anchor)}">${prose(m.title)}</a></h3>
    <p>${prose(m.body)}</p>
    <p class="method-scope"><strong>Scope.</strong> ${prose(m.scope)}</p>
    ${citations(m.citations)}
    <a class="card-link" href="${route(m.article)}#${esc(m.anchor)}">Statement, proof and sources <span aria-hidden="true">↗</span></a>
   </article>`).join('')}
  </div>
 </section>`:'';
 return layout({
  title:'Methods',
  description:'New methodological contributions, classical proof techniques, exact hypotheses, and sources for polynomial arithmetic.',
  active:'methods',
  content:banner('Methods')+`<div class="container page-content">${highlights}
   <section aria-labelledby="choose-method">
    <header class="section-heading section-spaced"><div><h2 id="choose-method">Choose a method</h2></div></header>
    <p class="diagram-guide-link"><a href="diagrams.html">Follow the arguments in linked diagrams →</a></p>
    ${matrix.length?`<div class="table-wrap"><table class="method-table"><thead><tr><th scope="col">Given</th><th scope="col">Method</th><th scope="col">Conclusion</th><th scope="col">Limitations</th></tr></thead><tbody>${matrix.map(m=>`<tr><td>${prose(m.input??m.question??'')}</td><td><a href="${route(m.article??m.id)}">${prose(m.method??m.title)}</a></td><td>${prose(m.output??m.conclusion??'')}</td><td>${prose(m.boundary??m.caution??'')}</td></tr>`).join('')}</tbody></table></div>`:''}
   </section>
   <section aria-labelledby="method-articles">
    <header class="section-heading section-spaced"><div><h2 id="method-articles">Method articles</h2></div></header>
    ${searchControls({subject:true,noun:'methods'})}<div class="entry-grid" data-filter-list>${methods.map(e=>articleCard(e)).join('')}</div>
   </section>
  </div>`
 });
}
function routeReferences(r){
 const stepKeys=new Set((r.steps??[]).flatMap(s=>s.references??[]));
 const keys=[...new Set(r.references??[])].filter(k=>!stepKeys.has(k));
 return keys.length?`<div class="reading-references"><h3>References</h3><ul>${keys.map(k=>`<li><a href="bibliography.html#${esc(k)}">${prose(byRef.get(k).title)}</a></li>`).join('')}</ul></div>`:'';
}
function readingPage(){const routes=navigation.routes??[];const books=navigation.books??[];return layout({title:'Reading guide',description:'Books and reading guides on polynomial irreducibility and Galois groups.',content:banner('Reading guide')+`<div class="container page-content"><p class="diagram-guide-link"><a href="diagrams.html">Explore diagrams connecting objects, methods, and theorems →</a></p><div class="reading-routes">${routes.map((r,i)=>`<section class="reading-route" id="reading-${esc(r.id)}"><span class="route-number">${String(i+1).padStart(2,'0')}</span><h2>${prose(r.title)}</h2><ol>${(r.steps??[]).map(s=>`<li>${s.article?`<a href="${route(s.article)}">${prose(s.title??byId.get(s.article)?.title??s.article)}</a>`:`<strong>${prose(s.title??'Read')}</strong>`}<p>${prose(s.note??s.why??'')}</p>${s.references?.length?`<div class="reading-cites">${s.references.map(k=>`<a href="bibliography.html#${esc(k)}">${esc(k)}</a>`).join(' · ')}</div>`:''}</li>`).join('')}</ol>${routeReferences(r)}</section>`).join('')}</div><section class="section-spaced"><h2>Books</h2><div class="book-grid">${(books.length?books:refs.filter(r=>r.kind==='Book').slice(0,8).map(r=>({key:r.id,role:r.annotation}))).map(b=>{const r=byRef.get(b.key);if(!r)throw Error(`Unknown book ${b.key}`);return `<article class="book-card"><p class="eyebrow">${esc(b.level??r.year)}</p><h3><a href="bibliography.html#${esc(b.key)}">${prose(r.title)}</a></h3><p class="book-author">${esc(creatorText(r))}</p><p>${prose(b.role??b.note??r.annotation)}</p><a class="text-link" href="${esc(r.url)}">${esc(r.url_label??'Source')} ↗</a></article>`;}).join('')}</div></section></div>`});}
function aboutPage(){return layout({title:'About',description:'Scope, question status, updates, and copyright.',content:banner('About')+`<div class="container narrow page-content prose-page">
<section><h2>Scope</h2><p>The atlas covers polynomial irreducibility and Galois groups over the rationals, number fields, and finite fields. Related topics include specialization, iteration, and absolute irreducibility in several variables. It contains ${entries.length} articles and ${refs.length} references in twelve subjects.</p></section>
<section><h2>Named polynomial catalogue and research notes</h2><p>The <a href="named-polynomials.html">named-polynomial catalogue</a> adds ${named.counts.entries} scoped records for named families and classical constructions. Each records its polynomial, base field, irreducibility or factorization, and Galois action. The <a href="named-polynomials/proofs.html">${named.counts.chapters} proof chapters</a> and <a href="named-polynomials/contributions.html">contribution register</a> are authored by Khai-Hoan Nguyen-Dang, with earlier theorems credited to their sources.</p><p>The catalogue’s “Proved” label includes complete arguments supplied in the notes. Its independent status columns and <a href="named-polynomials/review.html">review record</a> distinguish manuscript claims, partial results, open questions and finite certificates. The source comparisons, exact checks and publication changes are described in the <a href="named-polynomials/review.html">public edition review</a>.</p></section>
<section><h2>Reading the proof notes</h2><p>The <a href="named-polynomials/proofs.html">proof directory</a> organizes statements and arguments by family. Each theorem specifies its base field, parameter range and exceptions. Published inputs have precise citations, and finite computations have reproducible certificates. The <a href="named-polynomials/sources.html">source register</a> and <a href="named-polynomials/review.html">review record</a> explain the attribution and verification.</p></section>
<section><h2>Question status</h2><dl class="status-definitions"><dt>Settled</dt><dd>Proved in published work.</dd><dt>Claimed</dt><dd>A proof is given or claimed in a preprint or unpublished work.</dd><dt>Open</dt><dd>An unresolved question or conjecture in published work or a preprint.</dd><dt>Research direction</dt><dd>A suggested topic for further study.</dd></dl><p>Status reflects the cited sources; later work may change it.</p></section>
<section id="literature-watch"><h2>Literature watch</h2>
<p><a href="bibliography.html#KarapetyanHambardzumyan2026Fermat">Karapetyan and Hambardzumyan</a> prove that removing all factors ${prose('$X^2-X+1$')} from ${prose('$X^n+(1-X)^n+1$')} leaves an irreducible polynomial over the rationals for ${prose('$n=2p$')} with ${prose('$p$')} an odd prime and for ${prose('$n=4p$')} with ${prose('$p$')} any prime. For every even ${prose('$n\\ge6$')} with ${prose('$n\\not\\equiv4\\pmod{12}$')}, the Galois group of this residual over the rationals contains an odd permutation.</p>
<p>The 6 December 2026 follow-up records a <a href="questions.html#question-fekete-principal-equidistribution">counterexample to the principal Fekete equidistribution conjecture</a> that follows from a published factorization. A December preprint gives a <a href="articles/fekete.html#principal-cyclotomic-criterion">replacement criterion for the cyclotomic factors</a>.</p>
<p>The <a href="questions.html#question-stern-half-plane">half-plane conjecture for Stern polynomials</a> and the <a href="questions.html#question-mathieu-m23-realization">realization of the Mathieu group M₂₃ over the rationals</a> have preprint proofs. The corresponding articles give the source versions and scope of these claims.</p></section>
<section><h2>Updates and corrections</h2><p>The literature review is dated ${date(checked)}. Updates are made manually. New entries should record the source version, hypotheses, exceptions, and relevant errata.</p><p>Readers can submit corrections and discuss individual articles and questions through the moderated <a href="comments.html">comments</a>.</p></section>
<section><h2>Copyright</h2><p>${copyright}</p><p>See the <a href="copyright.html">copyright notice</a> for permissions and third-party rights.</p></section>
</div>`});}

function copyrightPage(){return layout({title:'Copyright',description:`Copyright and permissions for the Polynomial Arithmetic Atlas by ${owner}.`,content:banner('Copyright')+`<div class="container narrow page-content prose-page"><section><h2>${owner}</h2><p>${copyright}</p><p>This notice applies to the original exposition, annotations, selection and arrangement of material, design, and site code, to the extent protected by law.</p><p>Except as permitted by law or a separate licence, reproduction, republication, redistribution, or adaptation requires prior written permission from ${owner}. Acknowledging the source does not by itself grant permission.</p></section><section><h2>Sources and third-party material</h2><p>Mathematical facts, theorems, and methods are not claimed as exclusive property. Cited works remain with their authors or other rights holders. Links to papers and books do not grant rights to reproduce them.</p><p>KaTeX and the included typefaces retain their own licences: <a href="assets/vendor/katex-LICENSE.txt">KaTeX</a>, <a href="assets/vendor/dm-sans-LICENSE.txt">DM Sans</a>, and <a href="assets/vendor/instrument-serif-LICENSE.txt">Instrument Serif</a>.</p></section><section><h2>Citation</h2><p>When referring to this atlas, give the title, ${owner}, the article or section URL, and your access date.</p></section></div>`});}

const exampleSections={selmer:'quintic',cyclotomic:'all-primes-limit',eulerian:'quartic',exponential:'exponential-six',residual:'residual-polynomial'};
const lab=(await read('content/data/laboratory.json')).map(l=>({...l,section:exampleSections[l.id]}));
for(const l of lab)if(!byId.get(l.article)?.sections.some(s=>s.id===l.section))throw Error(`Unknown example section: ${l.id}`);
function newtonSVG(n,exampleId){
 const w=460,h=250,left=45,right=20,top=24,bottom=38;
 const xmax=Math.max(...n.points.map(p=>p[0])),ymax=Math.max(...n.points.map(p=>p[1]),1);
 const x=a=>left+a*(w-left-right)/xmax,y=b=>h-bottom-b*(h-top-bottom)/ymax;
 const vertex=new Set(n.vertices.map(p=>p.join(',')));
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" role="img" aria-labelledby="np-title-${exampleId}-${n.prime} np-desc-${exampleId}-${n.prime}"><title id="np-title-${exampleId}-${n.prime}">Newton polygon at ${n.prime}</title><desc id="np-desc-${exampleId}-${n.prime}">Coefficient valuation points with lower convex hull through ${n.vertices.map(p=>p.join(',')).join('; ')}. Exact slopes ${n.slopes.join(', ')}.</desc><rect width="${w}" height="${h}" fill="#f5f7ef"/>${Array.from({length:ymax+1},(_,b)=>`<line x1="${left}" x2="${w-right}" y1="${y(b)}" y2="${y(b)}" stroke="#dbe3d2"/><text x="${left-13}" y="${y(b)+4}" text-anchor="end" fill="#586c4a" font-size="12" font-family="sans-serif">${b}</text>`).join('')}${Array.from({length:xmax+1},(_,a)=>`<line x1="${x(a)}" x2="${x(a)}" y1="${top}" y2="${h-bottom}" stroke="#e0e7d8"/><text x="${x(a)}" y="${h-bottom+21}" text-anchor="middle" fill="#586c4a" font-size="12" font-family="sans-serif">${a}</text>`).join('')}<line x1="${left}" x2="${w-right}" y1="${h-bottom}" y2="${h-bottom}" stroke="#8b9f7b"/><line x1="${left}" x2="${left}" y1="${top}" y2="${h-bottom}" stroke="#8b9f7b"/><polyline points="${n.vertices.map(p=>`${x(p[0])},${y(p[1])}`).join(' ')}" fill="none" stroke="#2e6946" stroke-width="3"/>${n.points.map(p=>`<circle cx="${x(p[0])}" cy="${y(p[1])}" r="${vertex.has(p.join(','))?5:3.5}" fill="${vertex.has(p.join(','))?'#a7732c':'#819874'}" stroke="#fffefa" stroke-width="1.5"><title>(${p[0]}, ${p[1]})</title></circle>`).join('')}<text x="${w-right}" y="${h-5}" text-anchor="end" fill="#3a5f3a" font-size="12" font-family="sans-serif">coefficient index i</text><text x="${left}" y="14" fill="#3a5f3a" font-size="12" font-family="sans-serif">valuation at ${n.prime}</text></svg>`;
}
function articleExample(l){
 const polygons=l.newton?`<div class="newton-section"><h3>Newton polygons</h3><p>Coordinates are ${math('\\((i,v_p(a_i))\\)')}.</p><div class="article-newton-grid">${l.newton.map(n=>`<div class="newton-card"><h4>At ${math(`\\(p=${n.prime}\\)`)}</h4>${newtonSVG(n,l.id)}<p>Vertices: ${math(`\\(${n.vertices.map(v=>`(${v.join(',')})`).join(',\\ ')}\\)`)}</p><p>Slopes: ${math(`\\(${n.slopes.join(',\\ ')}\\)`)}</p><p>Possible proper factor degrees from the slopes: ${n.allowed.join(', ')||'none'}.</p></div>`).join('')}</div></div>`:'';
 return `<div class="article-example" data-lab-example="${esc(l.id)}" role="group" aria-label="${esc(l.title)}">${polygons}<h3>Modular factorizations</h3><div class="prime-options" role="group" aria-label="Choose a prime for ${esc(l.title)}">${l.primes.map((p,j)=>`<button type="button" data-prime-select="${p.prime}" aria-controls="example-${l.id}-prime-${p.prime}" aria-pressed="${j===0}">${p.prime}</button>`).join('')}</div>${l.primes.map((p,j)=>`<div class="prime-panel" id="example-${l.id}-prime-${p.prime}" data-prime-panel="${p.prime}"${j?' hidden':''}><p class="eyebrow">Modulo ${p.prime}</p><div class="lab-equation">${math(`\\[${p.latex}\\]`)}</div><dl class="lab-facts"><dt>Factor degrees</dt><dd>${p.degrees.join(' + ')}</dd><dt>Squarefree reduction</dt><dd>${p.squarefree?'Yes':'No'}</dd><dt>Possible proper factor degrees</dt><dd>${p.allowed.length?p.allowed.join(', '):'None'}</dd></dl><p class="lab-inference">${prose(p.conclusion)}</p></div>`).join('')}${l.id==='eulerian'?`<div class="math-block proof"><p class="block-label">Proof by reduction modulo primes</p>${math(l.result)}</div>`:''}${l.id==='residual'?'<p>For the Galois group of this polynomial, see <a href="#limits">Slope denominators and cycle lengths</a>.</p>':''}</div>`;
}
// Retain old example URLs; the calculations now appear beside their proofs.
function laboratoryPage(){return layout({title:'Examples',description:'Links to examples in the corresponding articles.',content:banner('Examples')+`<div class="container narrow page-content prose-page"><p>Examples are now included in the corresponding articles.</p><ol>${lab.map(l=>`<li><a id="${esc(l.id)}" data-example-destination href="${route(l.article)}#${esc(l.section)}">${prose(l.title)}</a> · ${prose(byId.get(l.article).title)}</li>`).join('')}</ol></div>`});}

const named = await loadNamedPolynomials({root,layout,math,siteURL});
const output=path('dist/');await rm(output,{recursive:true,force:true});await mkdir(path('dist/articles'),{recursive:true});await mkdir(path('dist/subjects'),{recursive:true});await mkdir(path('dist/assets'),{recursive:true});for(const name of ['site.css','diagrams.css','site.js','named-polynomials.css','named-polynomials.js','favicon.png',...(commentsConfig.enabled?['comments.css','comments.js']:[])])await cp(path(`static/assets/${name}`),path(`dist/assets/${name}`));await mkdir(path('dist/assets/vendor/fonts'),{recursive:true});
await cp(path('node_modules/katex/dist/katex.min.css'),path('dist/assets/vendor/katex.min.css'));await cp(path('node_modules/katex/dist/fonts'),path('dist/assets/vendor/fonts'),{recursive:true});
for(const[name,names]of Object.entries({'dm-sans':['dm-sans-latin-400-normal.woff2','dm-sans-latin-500-normal.woff2','dm-sans-latin-600-normal.woff2','dm-sans-latin-700-normal.woff2'],'instrument-serif':['instrument-serif-latin-400-normal.woff2']})){for(const file of names)await cp(path(`node_modules/@fontsource/${name}/files/${file}`),path(`dist/assets/vendor/${file}`));await cp(path(`node_modules/@fontsource/${name}/LICENSE`),path(`dist/assets/vendor/${name}-LICENSE.txt`));}await cp(path('node_modules/katex/LICENSE'),path('dist/assets/vendor/katex-LICENSE.txt'));
const pages={'diagrams.html':diagramsPage,'index.html':homePage,'subjects.html':subjectsPage,'methods.html':methodsPage,'questions.html':questionsPage,'problems.html':problemsPage,'bibliography.html':bibliographyPage,'search.html':searchPage,'reading.html':readingPage,'about.html':aboutPage,'laboratory.html':laboratoryPage,'copyright.html':copyrightPage};
Object.assign(pages,named.pages);
const generalThread = {id:'page:general',title:'General comments',url:new URL('comments.html',siteURL).href,group:'General'};
const mainPageTitles = {'diagrams.html':'Diagrams','index.html':'Home','subjects.html':'Subjects','methods.html':'Methods','questions.html':'Questions','problems.html':'Problems by family','bibliography.html':'References','search.html':'Search','reading.html':'Reading guide','about.html':'About','laboratory.html':'Examples','copyright.html':'Copyright'};
Object.assign(mainPageTitles,named.titles);
const commentsThreads = [generalThread,
  ...Object.entries(mainPageTitles).map(([file,title])=>({id:'page:'+file.replace(/\.html$/,'').replaceAll('/',':'),title,url:new URL(file,siteURL).href,group:'Pages',file})),
  ...subjects.map(s=>({id:'page:subjects:'+s.id,title:s.title,url:new URL(`subjects/${s.id}.html`,siteURL).href,group:'Subjects',file:`subjects/${s.id}.html`})),
  ...entries.map(e=>({id:'article:'+e.id,title:text(e.title),url:new URL(route(e.id),siteURL).href,group:'Articles',file:route(e.id)})),
  ...allQuestions.map(q=>({id:'question:'+q.id,title:text(q.title),url:new URL(q.aliasOf?`${route(q.article)}#question-${q.id}`:`questions.html#question-${q.id}`,siteURL).href,group:'Questions'}))
];
if(commentsConfig.enabled)pages['comments.html']=()=>layout({title:'Comments',description:'Corrections, references, updates, and mathematical discussion.',content:banner('Comments')+renderComments(commentsConfig,{...generalThread,threads:commentsThreads})});
const versionedAssets=['site.css','diagrams.css','site.js','named-polynomials.css','named-polynomials.js','vendor/katex.min.css',...(commentsConfig.enabled?['comments.css','comments.js']:[])];
const assetVersions=new Map(await Promise.all(versionedAssets.map(async name=>[
 `assets/${name}`,createHash('sha256').update(await readFile(path(`dist/assets/${name}`))).digest('hex').slice(0,12)
])));
const rewriteFamilyLinks=familyLinkRewriter(named.organization);
async function writePage(file, html) {
  html=rewriteFamilyLinks(html,file);
  html=html.replace(/(\b(?:href|src)=")((?:\.\.\/)*)(assets\/[^"?]+\.(?:css|js))"/g,
    (attribute,start,base,asset)=>assetVersions.has(asset)?`${start}${base}${asset}?v=${assetVersions.get(asset)}"`:attribute);
  // Finished named-section pages already contain their metadata and page chrome.
  // Align the edition date without inserting comments or metadata twice.
  if(Object.hasOwn(named.pages,file)){
    html = html.replace(/Literature checked through \d{1,2} [A-Za-z]{3} \d{4}/g, `Literature checked through ${date(checked)}`);
    await mkdir(new URL('.',path(`dist/${file}`)),{recursive:true});
    await writeFile(path(`dist/${file}`),html);
    return;
  }
  // Retain reference labels without publishing links to editable author files.
  const authorFile = /^https:\/\/(?:github\.com\/KhaiHoanMath\/polynomial-arithmetic-atlas\/(?:blob|raw|archive)\/|raw\.githubusercontent\.com\/KhaiHoanMath\/polynomial-arithmetic-atlas\/)/i;
  html = html.replace(/<a\b[^>]*href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/g,
    (link, href, label) => authorFile.test(href) ? label : link);
  html = html.replace(/<p class="named-source-url">([^<]+)<\/p>/g,
    (paragraph, url) => authorFile.test(url) ? '' : paragraph);
  const canonical = esc(new URL(file === 'index.html' ? './' : file, siteURL).href);
  const title = html.match(/<title>(.*?)<\/title>/s)[1];
  const description = html.match(/<meta name="description" content="([^"]*)">/)[1];
  const metadata = `<link rel="canonical" href="${canonical}"><meta property="og:type" content="website"><meta property="og:site_name" content="Polynomial Arithmetic Atlas"><meta property="og:title" content="${title}"><meta property="og:description" content="${description}"><meta property="og:url" content="${canonical}">`;
  if(commentsConfig.enabled && file!=='comments.html' && file!=='index.html') {
    const thread=commentsThreads.find(t=>t.file===file);
    if(!thread)throw Error(`Missing comment thread: ${file}`);
    html=html.replace('</main>',renderComments(commentsConfig,thread)+'</main>');
  }
  await mkdir(new URL('.',path(`dist/${file}`)),{recursive:true});
  await writeFile(path(`dist/${file}`), html.replace('</head>', metadata + '</head>'));
}
for(const[file,fn]of Object.entries(pages))await writePage(file,fn());
for(const s of subjects)await writePage(`subjects/${s.id}.html`,subjectPage(s));
for(const e of entries)await writePage(route(e.id),articlePage(e));
const archivePages=new Set(named.organization.archives);
const pagePaths=[...Object.keys(pages).filter(page=>!archivePages.has(page)),...subjects.map(s=>`subjects/${s.id}.html`),...entries.map(e=>route(e.id))];
await writeFile(path('dist/sitemap.xml'),`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${pagePaths.map(p=>`<url><loc>${esc(new URL(p==='index.html'?'./':p,siteURL).href)}</loc></url>`).join('')}</urlset>\n`);
console.log(`Built ${entries.length} articles, ${subjects.length} subject hubs, ${refs.length} references, ${questions.length} questions, ${diagrams.length} diagrams, ${named.counts.entries} named-family records and ${named.counts.chapters} proof chapters in ${resolve(output.pathname)}`);
