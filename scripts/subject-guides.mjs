// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
import { readFile, readdir } from 'node:fs/promises';
import { resolve } from 'node:path';

export async function loadSubjectGuides(root) {
 const directory=resolve(root,'content/subject-guides');
 const files=(await readdir(directory)).filter(file=>file.endsWith('.json')).sort();
 return Promise.all(files.map(async file=>JSON.parse(await readFile(resolve(directory,file),'utf8'))));
}

export function validateSubjectGuides(guides,subjects,articles,references) {
 const errors=[];
 const subjectIDs=new Set(subjects.map(s=>s.id));
 const articleIDs=new Set(articles.map(a=>a.id));
 const referenceIDs=new Set(references.map(r=>r.id));
 const pages=new Set(['reading.html','methods.html','named-polynomials.html','bibliography.html','questions.html','search.html','subjects.html']);
 const seen=new Set();
 for(const guide of guides) {
  const context=`subject guide ${guide.id}`;
  if(!subjectIDs.has(guide.id))errors.push(`${context}: unknown subject`);
  if(seen.has(guide.id))errors.push(`${context}: duplicate guide`);
  seen.add(guide.id);
  if(typeof guide.intro!=='string'||!guide.intro.trim())errors.push(`${context}: missing introduction`);
  if(!guide.steps?.length)errors.push(`${context}: missing reading steps`);
  for(const step of guide.steps??[]) {
   if(Boolean(step.article)===Boolean(step.page))errors.push(`${context}: each reading step needs one article or page`);
   if(step.article&&!articleIDs.has(step.article))errors.push(`${context}: unknown article ${step.article}`);
   if(step.page&&(!pages.has(step.page)||!step.title))errors.push(`${context}: invalid page step ${step.page}`);
   if(!step.why?.trim())errors.push(`${context}: reading step without explanation`);
  }
  if(!guide.pitfalls?.length||guide.pitfalls.some(p=>typeof p!=='string'||!p.trim()))errors.push(`${context}: missing scope cautions`);
  if(!guide.citations?.length)errors.push(`${context}: missing introduction citations`);
  for(const citation of guide.citations??[]) {
   if(!referenceIDs.has(citation.key))errors.push(`${context}: unknown citation ${citation.key}`);
   if(!citation.locator?.trim())errors.push(`${context}: missing citation locator for ${citation.key}`);
  }
  if(!guide.featuredReferences?.length)errors.push(`${context}: missing selected references`);
  const featured=new Set();
  for(const reference of guide.featuredReferences??[]) {
   if(!referenceIDs.has(reference.key))errors.push(`${context}: unknown selected reference ${reference.key}`);
   if(featured.has(reference.key))errors.push(`${context}: duplicate selected reference ${reference.key}`);
   featured.add(reference.key);
   if(!reference.why?.trim())errors.push(`${context}: missing reason for ${reference.key}`);
  }
  for(const id of guide.connections??[])if(!subjectIDs.has(id)||id===guide.id)errors.push(`${context}: invalid connection ${id}`);
 }
 for(const id of subjectIDs)if(!seen.has(id))errors.push(`subject guide ${id}: missing guide`);
 return errors;
}

// A bibliography record is listed once, but can support several subjects.
// Retain its original category and add the subjects in which it is cited.
export function referenceSubjectMap(references,subjects,articles,guides,citationsFor) {
 const primary=new Map(subjects.map(s=>[s.referenceGroup,s.id]));
 const result=new Map(references.map(r=>[r.id,new Set([primary.get(r.group_index)].filter(Boolean))]));
 const add=(key,subject)=>result.get(key)?.add(subject);
 for(const article of articles)for(const citation of citationsFor(article))add(citation.key,article.subject);
 for(const guide of guides)for(const citation of [...(guide.citations??[]),...(guide.featuredReferences??[])])add(citation.key,guide.id);
 return result;
}
