// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Every application belongs to a selected result. Its scope, family and proof
// destinations remain under the control of the family catalogue.
import {groupTitles} from './family-organization.mjs';

const proofKey=p=>p.slug+(p.anchor?'#'+p.anchor:'');
const note=target=>'named-polynomials/notes/'+target.replace(/^[^#]+/,slug=>slug+'.html');
function requireValue(value,context){
  if(!value)throw Error('Methods: '+context);
}
function indexed(rows,kind){
  const map=new Map();
  for(const row of rows){
    requireValue(/^[a-z0-9][a-z0-9-]*$/.test(row.id??'')&&!map.has(row.id),`invalid or duplicate ${kind} ${row.id}`);
    map.set(row.id,row);
  }
  return map;
}
export function methodIndex({groups,applications,highlights,collections,navigation}){
  const topics=indexed(groups,'topic');
  const previous=indexed(navigation.methodContributions,'article guide');
  const used=new Set();
  const allGuides=groups.flatMap(g=>{
    requireValue(g.title&&g.question&&g.guides.length,g.id);
    requireValue(g.example?.title&&g.example.paragraphs?.length,'missing worked example for '+g.id);
    for(const m of g.guides){
      requireValue(m.title&&m.body&&m.scope&&m.proofs.length,'missing text or proof for '+m.id);
      for(const source of m.sources??[])requireValue(source.label&&new URL(source.href).protocol==='https:','invalid source for '+m.id);
      for(const p of m.proofs)requireValue(p.label&&/^[\w-]+(#[\w.:~-]+)?$/.test(p.target??''),'invalid proof for '+m.id);
    }
    return g.guides.concat(g.legacy.map(id=>{
      requireValue(previous.has(id),'unknown article guide '+id);
      used.add(id);
      return previous.get(id);
    }));
  });
  indexed(allGuides,'guide');
  requireValue(used.size===previous.size,'ungrouped article guide');
  const areas=new Map(collections.flatMap(c=>c.members.map(id=>[id,c.group])));
  const selections=indexed(highlights,'selection'),byResult=indexed(applications,'application');
  const rows=highlights.map(h=>{
    const a=byResult.get(h.id),area=areas.get(h.family);
    requireValue(a,'missing application for '+h.id);
    requireValue(a.method?.trim()&&a.use?.trim()&&topics.has(a.topic),'unknown topic or incomplete method for '+h.id);
    requireValue(h.proofs.some(p=>a.proof===proofKey(p)),'proof outside selection '+h.id);
    requireValue(Object.hasOwn(groupTitles,area),'unknown direction for '+h.id);
    return {h,a,area};
  });
  for(const id of byResult.keys())requireValue(selections.has(id),'unselected application '+id);
  for(const m of navigation.methods)requireValue(m.group&&m.question&&m.input&&m.output&&m.boundary,'incomplete question '+m.article);
  return {rows,topics,previous};
}

export function methodsContent(data,helpers){
  const {esc,prose,route,citations,articleCard,searchControls,titles,articles}=helpers;
  const {groups,navigation}=data;
  const {rows,topics,previous}=methodIndex(data);
  const results='named-polynomials/contributions.html';
  const areaKeys=Object.keys(groupTitles).filter(k=>rows.some(r=>r.area===k));
  const familyTitle=h=>titles['named-polynomials/families/'+h.family+'.html']??h.family;
  const link=(label,href)=>`<a href="${esc(href)}">${esc(label)}</a>`;
  const perm=(id,title)=>`<a class="method-permalink" href="#${id}" aria-label="Permanent link to ${esc(title)}">#</a>`;
  const textLabel=(key,count)=>`${count} ${key}${count===1?'':'s'}`;
  const renderGuide=m=>{
    const id='method-'+m.id;
    const links=m.article?[link('Statement, proof and sources',route(m.article)+'#'+m.anchor)]:
      m.proofs.map(p=>link(p.label,note(p.target)));
    return `<article class="technique" id="${id}">
      <span class="method-label">${m.principle?'General principle':'Argument in the notes'}</span>
      <h3>${prose(m.title)} ${perm(id,m.title)}</h3>
      <p>${prose(m.body)}</p>
      <p class="technique-limit">${prose(m.scope)}</p>
      <div class="technique-proofs">${links.join('')}</div>
      ${(m.sources??[]).map(s=>`<p class="method-source">${link(s.label+' ↗',s.href)}</p>`).join('')}
      ${citations(m.citations)}
    </article>`;
  };
  const renderTopic=(g,i)=>{
    const items=g.guides.concat(g.legacy.map(id=>previous.get(id)));
    const count=rows.filter(r=>r.a.topic===g.id).length;
    return `<details class="method-topic" id="topic-${g.id}">
      <summary><span class="method-label">${String(i+1).padStart(2,'0')} &nbsp; / &nbsp; ${textLabel('guide',items.length)}</span>
      <span class="method-name">${esc(g.title)}</span><span class="method-question">${esc(g.question)}</span></summary>
      <article id="example-${g.id}" class="method-example">
        <div><span class="method-label">Worked example</span><h3>${esc(g.example.title)} ${perm('example-'+g.id,g.example.title)}</h3></div>
        <div>${g.example.paragraphs.map(line=>`<p>${prose(line)}</p>`).join('')}</div>
      </article>
      <div class="technique-list">${items.map(renderGuide).join('')}</div>
      <div class="method-further"><a href="#methods-by-result" data-examples="${g.id}">Browse ${textLabel('application',count)} →</a>${link('All topics','#new-methods')}</div>
    </details>`;
  };
  const renderRow=({h,a})=>{
    const id='application-'+h.id;
    const topic=topics.get(a.topic);
    const words=[familyTitle(h),h.family,h.title,a.method,a.use,topic.title].join(' ');
    return `<article class="method-application" id="${id}" data-technique="${a.topic}" data-words="${esc(words)}">
      <div><a class="method-family" href="named-polynomials/families/${h.family}.html">${prose(familyTitle(h))}</a>
      <h3>${link(h.title,results+'#result-'+h.id)} ${perm(id,h.title)}</h3>
      <a href="#topic-${topic.id}" class="method-category">${esc(topic.title)}</a></div>
      <div><h4>${prose(a.method)}</h4><p>${prose(a.use)}</p>
      <div class="technique-proofs">${link('Read proof',note(a.proof))}${link(h.proofs.length>1?'Scope and other proofs':'Result and scope',results+'#result-'+h.id)}</div></div>
    </article>`;
  };
  const renderArea=area=>{
    const selected=rows.filter(r=>r.area===area).sort((a,b)=>familyTitle(a.h).localeCompare(familyTitle(b.h),'en')||a.h.title.localeCompare(b.h.title,'en'));
    return `<details class="method-area" id="area-${area}" data-area="${area}">
      <summary><span>${esc(groupTitles[area])}</span><span class="method-total" data-area-count>${selected.length}</span></summary>
      ${selected.map(renderRow).join('')}
      <div class="method-further">${link('Find another result','#methods-by-result')}${link('All topics','#new-methods')}</div>
    </details>`;
  };
  const renderDecision=m=>`<article class="method-decision">
    <div><h3>${prose(m.question)}</h3><a href="${route(m.article)}">${prose(m.method)} →</a>${citations(m.references.map(key=>({key})))}</div>
    <dl><dt>Given</dt><dd>${prose(m.input)}</dd><dt>Conclusion</dt><dd>${prose(m.output)}</dd><dt>Limits</dt><dd>${prose(m.boundary)}</dd></dl>
  </article>`;
  const decisions=[...new Set(navigation.methods.map(m=>m.group))].map(name=>{
    const items=navigation.methods.filter(m=>m.group===name);
    return `<details class="method-area"><summary>${esc(name)}<span class="method-total">${items.length}</span></summary>${items.map(renderDecision).join('')}</details>`;
  });
  return `<div class="container page-content methods-page">
    <nav class="method-nav" aria-label="Methods on this page">
      <a href="#new-methods">At a glance</a><a href="#methods-by-result">Find a result</a><a href="#choose-method">Choose a method</a><a href="#method-articles">Method articles</a>
      <a href="diagrams.html">Diagrams ↗</a><a href="named-polynomials/proofs.html#shared-methods">Shared proofs ↗</a>
    </nav>
    <section aria-labelledby="new-methods">
      <h2 id="new-methods">New methods at a glance</h2>
      <p class="methods-intro">Each topic starts with a worked example, then gives the hypotheses, argument and proof links. These guides include classical tools as well as arguments developed in the Atlas notes.</p>
      <div class="method-topics">${groups.map(renderTopic).join('')}</div>
    </section>
    <section aria-labelledby="methods-by-result">
      <h2 id="methods-by-result">Methods by result</h2>
      <p class="methods-intro">One step from each of the ${rows.length} classifications in <a href="${results}#new-results">New results at a glance</a>. A step can concern a single case. Open the result for all parameter ranges, exceptions and group actions.</p>
      <form class="method-finder" role="search" aria-label="Find a result by family or method" hidden>
        <label>Family or technique<input type="search" name="find" placeholder="Hahn, inertia, Kummer…" autocomplete="off"></label>
        <label>Direction<select name="area"><option value="">All directions</option>${areaKeys.map(id=>`<option value="${id}">${esc(groupTitles[id])}</option>`).join('')}</select></label>
        <label>Method<select name="technique"><option value="">All methods</option>${groups.map(g=>`<option value="${g.id}">${esc(g.title)}</option>`).join('')}</select></label>
        <button type="reset">Reset</button>
        <p data-method-count role="status" aria-live="polite"></p>
      </form>
      <div class="method-areas">${areaKeys.map(renderArea).join('')}</div>
    </section>
    <section aria-labelledby="choose-method">
      <h2 id="choose-method">Choose a method</h2>
      <p class="methods-intro">Start with the information you have. Compare the conclusions and limits of ${navigation.methods.length} tests and constructions.</p>
      <div class="method-areas">${decisions.join('')}</div>
    </section>
    <details class="method-articles" id="method-articles">
      <summary><span>Method articles</span><span class="method-total">${articles.length}</span></summary>
      ${searchControls({subject:true,noun:'methods',placeholder:'Search method articles…'})}
      <div class="entry-grid" data-filter-list>${articles.map(e=>articleCard(e)).join('')}</div>
    </details>
  </div>`;
}
