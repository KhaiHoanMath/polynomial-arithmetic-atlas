// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
(() => {
  'use strict';
  const page=document.querySelector('.methods-page');
  if(!page)return;
  const form=page.querySelector('.method-finder');
  const [find,area,technique]=['find','area','technique'].map(name=>form.elements.namedItem(name));
  const status=form.querySelector('[data-method-count]');
  const normalize=s=>s.normalize('NFKD').replace(/\p{Diacritic}/gu,'').toLowerCase().replace(/[-‐‑–—\s]+/g,' ').trim();
  const panels=[...page.querySelectorAll('[data-area]')].map(panel=>({
    panel,total:panel.querySelector('[data-area-count]'),
    results:[...panel.querySelectorAll('[data-words]')].map(row=>({row,text:normalize(row.dataset.words)}))
  }));
  const total=panels.reduce((n,p)=>n+p.results.length,0);
  function filter(update=false){
    const words=normalize(find.value).split(' ').filter(Boolean);
    const filtering=Boolean(words.length||area.value||technique.value);
    let shown=0;
    for(const {panel,results,total} of panels){
      let count=0;
      for(const {row,text} of results){
        row.hidden=Boolean((area.value&&panel.dataset.area!==area.value)||
          (technique.value&&row.dataset.technique!==technique.value)||!words.every(w=>text.includes(w)));
        if(!row.hidden)count++;
      }
      panel.hidden=!count;
      total.textContent=String(count);
      shown+=count;
    }
    // A broad search still gives a compact index. Reveal small matches directly.
    for(const {panel} of panels)panel.open=filtering&&!panel.hidden&&(shown<=12||!!area.value);
    status.textContent=shown?`${shown} of ${total} results`:'No matching results. Try fewer words or reset the filters.';
    if(update&&location.protocol!=='file:'){
      const url=new URL(location.href);
      for(const el of [find,area,technique]){
        if(el.value)url.searchParams.set(el.name,el.value);
        else url.searchParams.delete(el.name);
      }
      url.hash='methods-by-result';
      history.replaceState(null,'',url);
    }
  }
  function readQuery(){
    const params=new URLSearchParams(location.search);
    for(const el of [find,area,technique]){
      el.value=params.get(el.name)??'';
      if(el.selectedIndex===-1)el.selectedIndex=0;
    }
    if(['q','subject','sort'].some(k=>params.has(k)))page.querySelector('#method-articles').open=true;
    filter();
  }
  function clear(){
    find.value=area.value=technique.value='';
    filter(true);
    find.focus();
  }
  function reveal(){
    let id;
    try{id=decodeURIComponent(location.hash.slice(1));}catch{return;}
    const target=document.getElementById(id);
    if(!target||!page.contains(target))return;
    if(target.matches('[data-words][hidden],[data-area][hidden]')){
      find.value=area.value=technique.value='';
      filter();
      if(location.protocol!=='file:'){
        const url=new URL(location.href);
        for(const el of [find,area,technique])url.searchParams.delete(el.name);
        history.replaceState(null,'',url);
      }
    }
    for(let d=target.closest('details');d;d=d.parentElement.closest('details'))d.open=true;
    requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));
  }
  form.hidden=false;
  find.addEventListener('input',()=>filter(true));
  for(const select of [area,technique])select.addEventListener('change',()=>filter(true));
  form.addEventListener('submit',e=>{e.preventDefault();filter(true);});
  form.addEventListener('reset',e=>{e.preventDefault();clear();});
  page.addEventListener('click',event=>{
    if(event.defaultPrevented||event.button!==0||event.metaKey||event.ctrlKey||event.shiftKey||event.altKey)return;
    const anchor=event.target.closest('a[href^="#"]');
    if(anchor?.dataset.examples){
      find.value=area.value='';
      technique.value=anchor.dataset.examples;
      filter(true);
      reveal();
      return;
    }
    if(anchor&&anchor.hash===location.hash)reveal();
    const summary=event.target.closest('.method-topic > summary, .method-area > summary');
    if(summary)requestAnimationFrame(()=>{
      const box=summary.getBoundingClientRect();
      if(box.top<0||box.bottom>innerHeight-100)summary.scrollIntoView({block:'start'});
    });
  });
  readQuery();
  reveal();
  window.addEventListener('hashchange',reveal);
  window.addEventListener('pageshow',event=>{if(event.persisted){readQuery();reveal();}});
})();
