const fs=require('fs'),vm=require('vm');
const root=require('node:path').resolve(__dirname,'../python-dsa-pack-20261031');
const html=fs.readFileSync(root+'/START_HERE.html','utf8');
const scripts=[...html.matchAll(/<script(?: [^>]*)?>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
const elements=new Map();
class Element{
  constructor(id){this.id=id;this.value=id==='status'?'all':'';this.textContent=id==='packData'?scripts[0]:'';this._html='';this.hidden=false;this.disabled=false;this.classList={toggle(){}};this.handlers={};}
  get innerHTML(){return this._html;}
  set innerHTML(s){this._html=s;if(this.id==='filter')this.value='';}
  addEventListener(name,handler){this.handlers[name]=handler;}
  scrollIntoView(){}
}
function element(id){if(!elements.has(id))elements.set(id,new Element(id));return elements.get(id)}
const context=vm.createContext({document:{getElementById:element,querySelectorAll:()=>[]},localStorage:{getItem:()=>null,setItem(){}},console,JSON,Map,Set,setTimeout});
vm.runInContext(scripts[1],context,{timeout:5000});
const checks=[];
function check(name,condition){if(!condition)throw Error(name);checks.push(name);}
function run(code){vm.runInContext(code,context,{timeout:5000});}
check('Initial original count',element('counts').textContent.startsWith('160 exercises'));
check('Original pagination has 25 cards',(element('results').innerHTML.match(/<article /g)||[]).length===25);
element('starTab').onclick();
check('Star tab has 50 exercises',element('counts').textContent.startsWith('50 exercises'));
check('Star previews expand',element('results').innerHTML.includes('<details open><summary>Pattern preview'));
element('pdfTab').onclick();
check('PDF tab has 244 exercises',element('counts').textContent.startsWith('244 exercises'));
element('search').value='PDF-Q244';element('search').handlers.input();
check('PDF search selects final question',(element('results').innerHTML.match(/<article /g)||[]).length===1&&element('results').innerHTML.includes('PDF-Q244'));
check('PDF answer and page link available',element('results').innerHTML.includes('Supplied answer')&&element('results').innerHTML.includes('#page=65'));
element('sourceTab').onclick();
check('Source tab has 997 records',element('counts').textContent.startsWith('997 reference records'));
element('filter').value='LeetCode';element('filter').handlers.change();
check('LeetCode contains only supplied index',(element('results').innerHTML.match(/<tr>/g)||[]).length===2&&element('results').innerHTML.includes('source index'));
element('originalTab').onclick();
run("done['PYDSA-001']=true;render()");
check('Original progress count',element('counts').textContent.includes('1 of 160'));
element('status').value='done';element('status').handlers.change();
check('Completion filtering',(element('results').innerHTML.match(/<article /g)||[]).length===1);
element('search').value='no-such-question-zzzz';element('search').handlers.input();
check('Empty search state',element('results').innerHTML.includes('No matches'));
const report={passed:true,method:'Node JavaScript VM with a minimal DOM fixture; checks behavior and generated markup, not a browser screenshot',checks,browser_visual_review:false};
fs.writeFileSync(root+'/validation/viewer_checks.json',JSON.stringify(report,null,2));
console.log(JSON.stringify(report,null,2));
