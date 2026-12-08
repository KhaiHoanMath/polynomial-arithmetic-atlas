// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
import test from 'node:test';
import assert from 'node:assert/strict';
import { referenceSubjectMap, validateSubjectGuides } from './subject-guides.mjs';

const subjects=[{id:'foundations',referenceGroup:0},{id:'finite-fields',referenceGroup:1}];
const references=[{id:'GeneralText',group_index:0},{id:'FiniteFieldPaper',group_index:1}];
const articles=[{id:'frobenius-test',subject:'finite-fields',citations:[{key:'GeneralText'}]}];
const guide=id=>({id,intro:'A short orientation.',steps:[{article:'frobenius-test',why:'Start with Frobenius.'}],pitfalls:['State the coefficient field.'],citations:[{key:'FiniteFieldPaper',locator:'Theorem 1'}],featuredReferences:[{key:'GeneralText',why:'Background.'}],connections:[id==='foundations'?'finite-fields':'foundations']});

test('a reference belongs to its original subject and to subjects that cite or recommend it',()=>{
 const result=referenceSubjectMap(references,subjects,articles,[guide('foundations')],article=>article.citations);
 assert.deepEqual([...result.get('GeneralText')].sort(),['finite-fields','foundations']);
 assert.deepEqual([...result.get('FiniteFieldPaper')].sort(),['finite-fields','foundations']);
 assert.equal(result.size,2,'cross-subject indexing must not duplicate bibliography records');
});

test('subject guides require real destinations and exact citation locators',()=>{
 const guides=subjects.map(subject=>guide(subject.id));
 assert.deepEqual(validateSubjectGuides(guides,subjects,articles,references),[]);
 guides[0].steps[0].article='missing-article';
 guides[0].citations[0].locator='';
 guides[1].connections=['unknown-subject'];
 const errors=validateSubjectGuides(guides,subjects,articles,references).join('\n');
 assert.match(errors,/unknown article missing-article/);
 assert.match(errors,/missing citation locator for FiniteFieldPaper/);
 assert.match(errors,/invalid connection unknown-subject/);
 assert.match(validateSubjectGuides(guides.slice(0,1),subjects,articles,references).join('\n'),/finite-fields: missing guide/);
});
