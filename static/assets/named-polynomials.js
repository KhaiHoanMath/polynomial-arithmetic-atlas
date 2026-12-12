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
      auditForm.querySelector('output').textContent=visible+' of '+rows.length+' records';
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
