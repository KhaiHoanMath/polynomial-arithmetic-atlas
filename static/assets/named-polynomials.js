// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
(() => {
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
  const familyForm=document.querySelector('[data-family-search]');
  if(familyForm){
    const input=familyForm.querySelector('input'),cards=[...document.querySelectorAll('[data-family-card]')];
    const normalize=value=>String(value).normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[–—−]/g,'-');
    function filterFamilies(){
      const terms=normalize(input.value).trim().split(/\s+/).filter(Boolean);let shown=0;
      for(const card of cards){card.hidden=!terms.every(term=>normalize(card.dataset.search).includes(term));if(!card.hidden)shown++;}
      for(const group of document.querySelectorAll('[data-family-group]'))group.hidden=![...group.querySelectorAll('[data-family-card]')].some(card=>!card.hidden);
      for(const jump of document.querySelectorAll('.family-directory-jumps a'))jump.hidden=document.querySelector(jump.hash).hidden;
      familyForm.querySelector('[data-family-count]').textContent=`${shown} of ${cards.length} directory entries`;
    }
    familyForm.addEventListener('submit',event=>event.preventDefault());input.addEventListener('input',filterFamilies);filterFamilies();
  }
  const resultForm=document.querySelector('[data-highlight-search]');
  if(resultForm){
    const area=resultForm.closest('#new-results'),input=resultForm.querySelector('input');
    const normalize=text=>text.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[–—−-]/g,' ');
    const cards=[...area.querySelectorAll('[data-highlight-id]')].map(card=>({
      card,terms:normalize([card.dataset.familyId,card.dataset.highlightCategory,card.querySelector('h3').textContent,
        card.querySelector('.family-highlight-scope').textContent].join(' '))
    }));
    const groups=[...area.querySelectorAll('.named-result-group')].map(section=>({
      section,link:area.querySelector(`.named-group-nav a[href="#${section.id}"]`)
    }));
    function filterHighlights(){
      const terms=normalize(input.value).trim().split(/\s+/).filter(Boolean);
      let shown=0;
      for(const item of cards){
        item.card.hidden=!terms.every(term=>item.terms.includes(term));
        if(!item.card.hidden)shown++;
      }
      for(const {section,link} of groups){
        const count=section.querySelectorAll('[data-highlight-id]:not([hidden])').length;
        link.hidden=section.hidden=count===0;
        link.querySelector('span').textContent=section.querySelector('.named-group-count').textContent=count;
      }
      resultForm.querySelector('[data-result-count]').textContent=shown
        ? `${shown} of ${cards.length} results` : 'No matching results. Try a family name or clear the search.';
    }
    resultForm.hidden=false;
    resultForm.addEventListener('submit',event=>event.preventDefault());
    input.addEventListener('input',filterHighlights);
    addEventListener('hashchange',()=>{
      const target=document.getElementById(location.hash.slice(1));
      if(target&&area.contains(target)&&target.hidden){
        input.value='';filterHighlights();target.scrollIntoView({block:'start'});
      }
    });
    filterHighlights();
  }

  function openScope(){
    let id;try{id=decodeURIComponent(location.hash.slice(1));}catch{return;}
    const target=document.getElementById(id);if(!target)return;
    if(target.matches('details'))target.open=true;
    for(let parent=target.parentElement;parent;parent=parent.parentElement)if(parent.matches('details'))parent.open=true;
  }
  openScope();addEventListener('hashchange',openScope);
  const form=document.getElementById('named-filters');
  if(!form)return;
  const entries=[...document.querySelectorAll('[data-named-entry]')];
  const count=document.getElementById('named-count');
  const empty=document.getElementById('named-empty');
  const names=['q','irr','gal','topic','outcome','contribution','review','family'];
  const catalogueGroups=[...document.querySelectorAll('[data-catalogue-group]')].map(group=>({
    group, counter:group.querySelector('.named-group-count'),
    entries:[...group.querySelectorAll('[data-named-entry]')]
  }));
  const normalized=s=>String(s??'').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[–—−]/g,'-');
  const searches=new Map(entries.map(e=>[e,normalized(e.dataset.search)]));
  const contributions=new Map(entries.map(e=>[e,JSON.parse(e.dataset.contribution)]));
  let debounce;
  function update(writeURL=true){
    const values=Object.fromEntries(names.map(name=>[name,form.elements.namedItem(name).value]));
    const terms=normalized(values.q).trim().split(/\s+/).filter(Boolean);
    let shown=0;
    for(const entry of entries){
      const match=terms.every(t=>searches.get(entry).includes(t))&&names.slice(1).every(name=>!values[name]||(name==='contribution'?contributions.get(entry).includes(values[name]):entry.dataset[name]===values[name]));
      entry.hidden=!match;if(match)shown++;
    }
    for(const item of catalogueGroups){
      const visible=item.entries.reduce((n,e)=>n+Number(!e.hidden),0);
      item.group.hidden=visible===0;
      item.counter.textContent=visible;
    }
    count.textContent=`${shown} of ${entries.length} scoped entries`;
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
    if(names.slice(3,-1).some(n=>form.elements.namedItem(n).value))form.querySelector('details').open=true;
    update(false);
    revealHash();
  }
  function revealHash(){
    let id;try{id=decodeURIComponent(location.hash.slice(1));}catch{return;}
    if(!id.startsWith('item-'))return;
    const target=document.getElementById(id);
    if(!target)return;
    if(target.hidden){for(const name of names)form.elements.namedItem(name).value='';update();}
    requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));
  }
  form.addEventListener('submit',event=>event.preventDefault());
  form.addEventListener('input',event=>{clearTimeout(debounce);if(event.target.name==='q')debounce=setTimeout(update,100);else update();});
  form.addEventListener('change',()=>{clearTimeout(debounce);update();});
  form.addEventListener('reset',()=>{clearTimeout(debounce);setTimeout(()=>{for(const name of names)form.elements.namedItem(name).value='';const url=new URL(location.href);url.hash='';history.replaceState(null,'',url);update();},0);});
  addEventListener('popstate',load);
  addEventListener('hashchange',revealHash);
  load();
})();
