// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
(() => {
  const countNoun=(value,singular,plural=singular+'s')=>value===1?singular:plural;
  function updateCount(counter,value){
    if(!counter)return;
    counter.textContent=value;
    const label=counter.nextElementSibling;
    if(label?.hasAttribute('data-count-label'))label.textContent=countNoun(value,label.dataset.countLabel,label.dataset.countPlural);
  }
  // Keep the rendered mathematics and its accessibility markup together.
  // textContent would concatenate KaTeX's MathML, TeX and painted glyphs.
  function updatePreview(preview,titles,limit){
    if(!preview)return;
    const content=document.createDocumentFragment();
    titles.slice(0,limit).forEach((title,index)=>{
      if(index)content.append(document.createTextNode(' · '));
      for(const child of title.childNodes)content.append(child.cloneNode(true));
    });
    if(titles.length>limit)content.append(document.createTextNode(' · '+(titles.length-limit)+' more'));
    preview.replaceChildren(content);
  }
  function hashTarget(){
    try{return document.getElementById(decodeURIComponent(location.hash.slice(1)));}catch{return null;}
  }
  function openAncestors(target){
    for(let current=target;current;current=current.parentElement)if(current.matches('details'))current.open=true;
  }
  document.addEventListener('click',event=>{
    const close=event.target.closest('[data-browse-close]');
    if(close){
      const subject=close.closest('[data-catalogue-topic],[data-result-topic]');
      if(subject){
        subject.open=false;
        const summary=subject.querySelector(':scope > summary');
        summary.focus({preventScroll:true});
        summary.scrollIntoView({block:'start'});
      }
      return;
    }
    const link=event.target.closest('a[href^="#"]');
    if(!link)return;
    let target;try{target=document.getElementById(decodeURIComponent(link.hash.slice(1)));}catch{return;}
    if(target)openAncestors(target);
  });
  for(const button of document.querySelectorAll('[data-browse-close]'))button.hidden=false;
  function followMovedProof(){
    let id;try{id=decodeURIComponent(location.hash.slice(1));}catch{return;}
    if(!id)return;
    const moved=document.getElementById(id)?.dataset.movedProof;
    if(!moved)return;
    const target=new URL(moved,location.href);
    if(target.origin===location.origin&&target.href!==location.href)location.replace(target.href);
  }
  followMovedProof();
  addEventListener('hashchange',followMovedProof);
  const auditForm=document.querySelector('[data-group-audit]');
  if(auditForm){
    const rows=[...document.querySelectorAll('[data-audit-row]')];
    const terms=value=>value.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);
    const text=rows.map(row=>terms(row.dataset.auditRow+' '+row.textContent).join(' '));
    const {query,assessment,status}=auditForm.elements;
    function updateAudit(){
      const words=terms(query.value);
      let visible=0;
      rows.forEach((row,i)=>{
        row.hidden=!!((assessment.value&&assessment.value!==row.dataset.assessment)||
          (status.value&&status.value!==row.dataset.status)||!words.every(w=>text[i].includes(w)));
        if(!row.hidden)visible++;
      });
      auditForm.querySelector('output').textContent=`${visible} of ${rows.length} ${countNoun(rows.length,'record')}`;
      document.querySelector('[data-audit-empty]').hidden=visible!==0;
    }
    auditForm.addEventListener('input',updateAudit);
    auditForm.addEventListener('change',updateAudit);
    auditForm.addEventListener('reset',()=>setTimeout(updateAudit,0));
    auditForm.addEventListener('submit',event=>event.preventDefault());
    updateAudit();
  }

  // For both tests X(X+a)H' is congruent to a cubic C modulo H.
  // If M is the companion matrix for C with leading coefficient c, then
  // det(c^deg(H) H(M)) = c^(2 deg(H)) Res(C,H). Work entirely over Z.
  function signDiscriminant(n,stern){
    const N=BigInt(n);
    const [c,b,a,d]=stern?[N-1n,3n*N-4n,3n*N-1n,2n*N]:[N-2n,2n*N-4n,2n*N-2n,N-1n];
    const mul=(x,y)=>x.map((v,i)=>{
      const row=i-i%3,j=i%3;
      return x[row]*y[j]+x[row+1]*y[3+j]+x[row+2]*y[6+j];
    });
    const I=[1n,0n,0n,0n,1n,0n,0n,0n,1n];
    const X=[0n,0n,-d,c,0n,-a,0n,c,-b],Y=mul(X,X);
    let power=I,base=X,k=stern?N:N-1n;
    for(let j=k;j>0n;j>>=1n){
      if(j&1n)power=mul(power,base);
      if(j>1n)base=mul(base,base);
    }
    const shift=stern?2n:1n;
    const top=mul(power,X.map((x,i)=>x+shift*c*I[i]));
    const scale=c**(k-1n);
    const A=top.map((x,i)=>x-scale*(Y[i]+c*X[i]+c*c*I[i]));
    const det=A[0]*(A[4]*A[8]-A[5]*A[7])-A[1]*(A[3]*A[8]-A[5]*A[6])+A[2]*(A[3]*A[7]-A[4]*A[6]);
    const r=k+1n,sign=r*(r+1n)/2n%2n===0n?1n:-1n;
    // For Stern, H=(X−1)(X+1)^[2|n] f_n and H(0)H(−2)=3.
    const divisor=stern?3n*(3n*N-2n)**2n*(N%2n?1n:((N-2n)/2n)**2n):1n;
    const denominator=c**(2n*r)*divisor;
    if(!det||det%denominator)throw Error('Expected a nonzero integral discriminant.');
    return sign*det/denominator;
  }
  function isSquare(x){
    if(x<0n)return false;
    if(x<2n)return true;
    let r=1n<<BigInt(Math.ceil(x.toString(2).length/2));
    for(;;){
      const s=(r+x/r)/2n;
      if(s>=r)return r*r===x;
      r=s;
    }
  }
  for(const form of document.querySelectorAll('[data-sign-test]')){
    form.hidden=false;
    const stern=form.dataset.signTest==='stern';
    const field=form.querySelector('input');
    const output=form.querySelector('[data-sign-output]');
    function show(){
      const index=field.valueAsNumber;
      if(!field.checkValidity()||!Number.isSafeInteger(index)){
        output.hidden=true;
        return;
      }
      const n=stern?index-2:index,degree=stern?n-1+n%2:n;
      const delta=signDiscriminant(n,stern),even=isSquare(delta);
      output.querySelector('[data-group-degree]').textContent=degree;
      output.querySelector('[data-sign-name]').textContent=even?'alternating':'symmetric';
      output.querySelector('[data-sign-class]').textContent=even?'a square':'a nonsquare';
      output.querySelector('[data-integer]').textContent=String(delta);
      for(const block of output.querySelectorAll('[data-kernel]')){
        block.hidden=block.dataset.kernel!==(stern?(n%2?'odd':'even'):(n%2?'even':'full'));
      }
      output.hidden=false;
    }
    form.addEventListener('input',show);
    form.addEventListener('submit',event=>{event.preventDefault();show();});
    show();
  }

  const familyForm=document.querySelector('[data-family-search]');
  if(familyForm){
    familyForm.hidden=false;
    const input=familyForm.querySelector('input'),cards=[...document.querySelectorAll('[data-family-card]')];
    const groups=[...document.querySelectorAll('[data-family-group]')];
    let beforeSearch=null;
    const normalize=value=>String(value).normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[–—−]/g,'-');
    function filterFamilies(){
      const terms=normalize(input.value).trim().split(/\s+/).filter(Boolean);let shown=0;
      if(terms.length&&!beforeSearch)beforeSearch=new Map(groups.map(group=>[group,group.open]));
      for(const card of cards){card.hidden=!terms.every(term=>normalize(card.dataset.search).includes(term));if(!card.hidden)shown++;}
      for(const group of groups){
        const matches=[...group.querySelectorAll('[data-family-card]')].filter(card=>!card.hidden).length;
        group.hidden=!matches;
        updateCount(group.querySelector('[data-directory-group-count]'),matches);
        if(terms.length&&matches)group.open=true;
        else if(!terms.length&&beforeSearch)group.open=beforeSearch.get(group);
      }
      if(!terms.length)beforeSearch=null;
      for(const jump of document.querySelectorAll('.family-directory-jumps a'))jump.hidden=document.querySelector(jump.hash).hidden;
      familyForm.querySelector('[data-family-count]').textContent=shown?`${shown} of ${cards.length} ${countNoun(cards.length,'family heading')}`:'No matching families. Try another name or clear the search.';
    }
    const controls=document.querySelector('[data-directory-controls]');
    controls.hidden=false;
    controls.addEventListener('click',event=>{
      const action=event.target.closest('[data-directory-action]')?.dataset.directoryAction;
      if(action)for(const group of groups)if(!group.hidden)group.open=action==='expand';
    });
    function revealFamily(){
      const target=hashTarget();if(!target?.matches('[data-family-group]'))return;
      if(target.hidden){input.value='';filterFamilies();}
      openAncestors(target);
    }
    familyForm.addEventListener('submit',event=>event.preventDefault());input.addEventListener('input',filterFamilies);filterFamilies();
    addEventListener('hashchange',revealFamily);revealFamily();
  }
  const resultForm=document.querySelector('[data-highlight-search]');
  if(resultForm){
    const area=resultForm.closest('#new-results'),input=resultForm.querySelector('input'),category=resultForm.elements.namedItem('category');
    const normalize=text=>text.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[–—−-]/g,' ');
    const cards=[...area.querySelectorAll('[data-highlight-id]')].map(card=>({
      card,title:card.querySelector('h3 > a')??card.querySelector('h3'),terms:normalize([card.dataset.resultSearch,card.dataset.familyId,card.dataset.highlightCategory,
        card.closest('[data-result-family]').querySelector('summary').textContent,card.closest('[data-result-collection]')?.querySelector('.result-collection-title').textContent??'',card.textContent].join(' '))
    }));
    const families=[...area.querySelectorAll('[data-result-family]')];
    const familyRows=families.map(family=>({family,cards:cards.filter(({card})=>card.closest('[data-result-family]')===family),counter:family.querySelector('[data-result-family-total]'),preview:family.querySelector('.result-family-preview')}));
    const collections=[...area.querySelectorAll('[data-result-collection]')].map(section=>({section,families:familyRows.filter(({family})=>family.closest('[data-result-collection]')===section),counter:section.querySelector('[data-result-collection-count]'),totalCounter:section.querySelector('[data-result-collection-total]'),preview:section.querySelector('.result-collection-preview')}));
    const groups=[...area.querySelectorAll('.named-result-group')].map(section=>({
      section,link:area.querySelector(`.named-group-nav a[href="#${section.id}"]`),
      families:familyRows.filter(({family})=>family.closest('[data-result-topic]')===section),
      counter:section.querySelector('.named-group-count'),familyCounter:section.querySelector('[data-result-family-count]')
    }));
    const disclosures=[...groups.map(({section})=>section),...collections.map(({section})=>section),...families];
    let beforeSearch=null;
    function filterHighlights(){
      const terms=normalize(input.value).trim().split(/\s+/).filter(Boolean);
      const active=!!(terms.length||category.value);
      if(active&&!beforeSearch)beforeSearch=new Map(disclosures.map(panel=>[panel,panel.open]));
      let shown=0;
      for(const item of cards){
        item.card.hidden=!!((category.value&&category.value!==item.card.dataset.highlightCategory)||!terms.every(term=>item.terms.includes(term)));
        if(!item.card.hidden)shown++;
      }
      for(const item of familyRows){
        item.visible=item.cards.reduce((count,{card})=>count+Number(!card.hidden),0);
        item.family.hidden=item.visible===0;
        updateCount(item.counter,item.visible);
        const titles=item.cards.filter(({card})=>!card.hidden).map(({title})=>title);
        updatePreview(item.preview,titles,2);
      }
      for(const {section,families:members,counter,totalCounter,preview} of collections){
        const visible=members.filter(item=>item.visible>0);
        section.hidden=visible.length===0;
        updateCount(counter,visible.length);
        updateCount(totalCounter,visible.reduce((sum,item)=>sum+item.visible,0));
        const titles=visible.map(item=>item.family.querySelector('.result-family-name'));
        updatePreview(preview,titles,5);
      }
      for(const {section,link,families:members,counter,familyCounter} of groups){
        const count=members.reduce((total,family)=>total+family.visible,0);
        link.hidden=section.hidden=count===0;
        link.querySelector('span').textContent=count;
        updateCount(counter,count);
        updateCount(familyCounter,members.filter(family=>family.visible>0).length);
      }
      for(const panel of disclosures){
        if(active&&!panel.hidden)panel.open=true;
        else if(!active&&beforeSearch)panel.open=beforeSearch.get(panel);
      }
      if(!active)beforeSearch=null;
      resultForm.querySelector('[data-result-count]').textContent=shown
        ? `${shown} of ${cards.length} ${countNoun(cards.length,'result')}` : 'No matching results. Try a family name or clear the search.';
    }
    resultForm.hidden=false;
    resultForm.addEventListener('submit',event=>event.preventDefault());
    input.addEventListener('input',filterHighlights);
    category.addEventListener('change',filterHighlights);
    resultForm.addEventListener('reset',()=>setTimeout(filterHighlights,0));
    const controls=area.querySelector('[data-result-controls]');
    controls.hidden=false;
    controls.addEventListener('click',event=>{
      const action=event.target.closest('[data-result-action]')?.dataset.resultAction;
      if(action)for(const panel of disclosures){
        if(action==='collapse')panel.open=false;
        else if(panel.matches('[data-result-topic]')&&!panel.hidden)panel.open=true;
      }
    });
    function revealResult(){
      const target=hashTarget();if(!target||!area.contains(target))return;
      if(target.dataset.resultCategoryLink){
        input.value='';category.value=target.dataset.resultCategoryLink;filterHighlights();
        openAncestors(area);return;
      }
      if(target.hidden||target.closest('[hidden]')){input.value='';category.value='';filterHighlights();}
      openAncestors(target);
      // A result fragment may start inside closed native disclosures. Scroll
      // after opening them, once its position belongs to the rendered page.
      requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));
    }
    addEventListener('hashchange',revealResult);
    filterHighlights();
    revealResult();
  }

  function openScope(){
    const target=hashTarget();if(target)openAncestors(target);
  }
  openScope();addEventListener('hashchange',openScope);
  const form=document.getElementById('named-filters');
  if(!form)return;
  form.hidden=false;
  const entries=[...document.querySelectorAll('[data-named-entry]')];
  const count=document.getElementById('named-count');
  const empty=document.getElementById('named-empty');
  const names=['q','irr','gal','topic','outcome','contribution','review','family'];
  const catalogueGroups=[...document.querySelectorAll('[data-catalogue-group]')].map(group=>({
    group, counter:group.querySelector('.named-group-count'),
    preview:group.querySelector('.catalogue-family-preview'),members:[...group.querySelectorAll('[data-catalogue-member]')],
    entries:[...group.querySelectorAll('[data-named-entry]')]
  }));
  const memberRows=[...document.querySelectorAll('[data-catalogue-member]')].map(member=>({member,counter:member.querySelector('[data-catalogue-member-count]'),entries:[...member.querySelectorAll('[data-named-entry]')]}));
  const memberJumps=[...document.querySelectorAll('[data-catalogue-member-jump]')];
  const catalogueTopics=[...document.querySelectorAll('[data-catalogue-topic]')];
  const topicRows=catalogueTopics.map(topic=>({
    topic,groups:catalogueGroups.filter(({group})=>group.closest('[data-catalogue-topic]')===topic),
    counter:topic.querySelector('[data-catalogue-topic-count]'),familyCounter:topic.querySelector('[data-catalogue-family-count]'),
    jump:document.querySelector(`[data-catalogue-jump="${topic.dataset.catalogueTopic}"]`)
  }));
  const catalogueDisclosures=[...catalogueTopics,...catalogueGroups.map(({group})=>group),...memberRows.map(({member})=>member)];
  const recordPanels=new Map(entries.map(entry=>[entry,entry.closest('[data-catalogue-record]')]));
  let beforeFilter=null;
  const normalized=s=>String(s??'').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[–—−]/g,'-');
  // Index rows carry the complete record's former text. Use that corpus rather
  // than the new navigation labels so compaction preserves every search query.
  const searches=new Map(entries.map(e=>[e,normalized(e.dataset.search+' '+(e.dataset.searchText??e.textContent))]));
  const contributions=new Map(entries.map(e=>[e,JSON.parse(e.dataset.contribution)]));
  let debounce;
  function update(writeURL=true){
    const values=Object.fromEntries(names.map(name=>[name,form.elements.namedItem(name).value]));
    const terms=normalized(values.q).trim().split(/\s+/).filter(Boolean);
    const active=names.some(name=>values[name].trim());
    if(active&&!beforeFilter)beforeFilter=new Map(catalogueDisclosures.map(panel=>[panel,panel.open]));
    let shown=0;
    for(const entry of entries){
      const match=terms.every(t=>searches.get(entry).includes(t))&&names.slice(1).every(name=>!values[name]||(name==='contribution'?contributions.get(entry).includes(values[name]):entry.dataset[name]===values[name]));
      entry.hidden=!match;
      recordPanels.get(entry).hidden=!match;
      if(match)shown++;
    }
    for(const {member,counter,entries:memberEntries} of memberRows){
      const visible=memberEntries.filter(entry=>!entry.hidden).length;
      member.hidden=visible===0;updateCount(counter,visible);
    }
    for(const link of memberJumps)link.hidden=document.getElementById('catalogue-member-'+link.dataset.catalogueMemberJump).hidden;
    for(const item of catalogueGroups){
      const visible=item.entries.reduce((n,e)=>n+Number(!e.hidden),0);
      item.visible=visible;
      item.group.hidden=visible===0;
      updateCount(item.counter,visible);
      const memberTotal=item.group.querySelector('[data-catalogue-member-total]');
      const visibleMembers=item.members.filter(member=>!member.hidden);
      updateCount(memberTotal,visibleMembers.length||Number(visible>0));
      if(item.members.length)updatePreview(item.preview,visibleMembers.map(member=>member.querySelector('.catalogue-member-title')),5);
    }
    for(const {topic,groups,counter,familyCounter,jump} of topicRows){
      const visibleGroups=groups.filter(item=>item.visible>0);
      const visibleEntries=groups.reduce((total,item)=>total+item.visible,0);
      topic.hidden=visibleGroups.length===0;
      updateCount(familyCounter,visibleGroups.length);
      updateCount(counter,visibleEntries);
      jump.hidden=topic.hidden;
      jump.querySelector('span').textContent=visibleGroups.length;
    }
    for(const panel of catalogueDisclosures){
      if(active&&!panel.hidden)panel.open=true;
      else if(!active&&beforeFilter)panel.open=beforeFilter.get(panel);
    }
    if(!active)beforeFilter=null;
    count.textContent=`${shown} of ${entries.length} ${countNoun(entries.length,'scoped entry','scoped entries')}`;
    empty.hidden=shown!==0;
    if(writeURL){
      const url=new URL(location.href);
      for(const name of names)values[name]?url.searchParams.set(name,values[name]):url.searchParams.delete(name);
      if(url.href!==location.href)history.replaceState(null,'',url);
    }
  }
  function load(){
    const params=new URL(location.href).searchParams;
    for(const name of names){
      const field=form.elements.namedItem(name),value=params.get(name)??'';
      field.value=value;if(field.value!==value)field.value='';
    }
    if(names.slice(1,-1).some(n=>form.elements.namedItem(n).value))form.querySelector('details').open=true;
    update(false);
    revealHash();
  }
  function revealHash(){
    const target=hashTarget();
    if(!target?.closest('[data-catalogue-topic]'))return;
    if(target.hidden||target.closest('[hidden]')){for(const name of names)form.elements.namedItem(name).value='';update();}
    openAncestors(target);
    requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));
  }
  const catalogueControls=document.querySelector('[data-catalogue-controls]');
  catalogueControls.hidden=false;
  catalogueControls.addEventListener('click',event=>{
    const action=event.target.closest('[data-catalogue-action]')?.dataset.catalogueAction;
    if(!action)return;
    if(action==='expand'){
      for(const topic of catalogueTopics)if(!topic.hidden)topic.open=true;
    }else if(action==='collapse'){
      for(const panel of document.querySelectorAll('.named-entries details'))panel.open=false;
    }
  });
  form.addEventListener('submit',event=>event.preventDefault());
  form.addEventListener('input',event=>{clearTimeout(debounce);if(event.target.name==='q')debounce=setTimeout(update,100);else update();});
  form.addEventListener('change',()=>{clearTimeout(debounce);update();});
  form.addEventListener('reset',()=>{clearTimeout(debounce);setTimeout(()=>{for(const name of names)form.elements.namedItem(name).value='';const url=new URL(location.href);url.hash='';history.replaceState(null,'',url);update();},0);});
  addEventListener('popstate',load);
  addEventListener('hashchange',revealHash);
  load();
})();
