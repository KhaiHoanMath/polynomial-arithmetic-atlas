// Reviewed complete group calculations, published as separate family chapters.
import {readFileSync} from 'node:fs';

const configuration=JSON.parse(readFileSync(new URL('./family-group-chapters.json',import.meta.url),'utf8'));
export const familyGroupEditions=configuration.chapters;

export function applyFamilyGroupNotices({pages,math}){
  const file='named-polynomials/contributions.html';
  const before=pages[file]();
  const panel=/<section class="named-reader" id="uniform-methods-panel"[\s\S]*?<\/section>/;
  if(!panel.test(before))throw Error('Missing uniform method panel for complete group methods');
  const rows=math(String.raw`
      <tr><td><a href="notes/q-cyclotomic-monodromy.html">Local cycles and saturated root valuations</a></td><td>Exact symmetric base monodromy and the full radical kernel after every input power.</td><td>Valuations are normalized in the splitting field; the argument proves every exponent, not just prime exponents.</td></tr>
      <tr><td><a href="notes/reciprocal-coordinate-power-groups.html">Reciprocal pairs and a shared parameter radical</a></td><td>Exact root actions and constant fields for rank-two symmetric functions; parity factors are included in the whole splitting field.</td><td>The shared radical changes the flip action. A group order alone does not specify the group.</td></tr>
      <tr><td><a href="notes/torus-power-galois-criteria.html">Coordinate covers, root norms and discriminants</a></td><td>Complete geometric and arithmetic groups for independent graph, matching, rook, independence and Tutte families.</td><td>Norm signs, singleton components and the common action on constants are retained.</td></tr>
      <tr><td><a href="notes/arithmetic-kummer-methods.html">Prime-norm and unit-norm Kummer arguments</a></td><td>Exact all-power arithmetic actions, including conductor intersections and cyclotomic companions.</td><td>The valuation and unit-relation hypotheses are checked separately for each family.</td></tr>`);
  const after=before.replace(panel,section=>section.replace('</tbody>',rows+'</tbody>'));
  pages[file]=()=>after;
}
