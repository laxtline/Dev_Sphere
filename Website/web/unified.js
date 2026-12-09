'use strict';
// One application: the existing learning/editor engines and the merged local collection.
const Unified={
 data:null,boot:null,items:[],byId:new Map(),details:new Map(),page:0,pageSize:30,filters:{q:'',difficulty:'',company:'',status:'',kind:''},route:null,editor:null,current:null,detail:null,language:'python',tab:'reading',running:false,ready:null,
 h(value){return OfflineLibrary.h(value);},
 count(value){return Number(value||0).toLocaleString('en-IN');},
 languageName(value){return ({py:'Python',python:'Python',python3:'Python',js:'JavaScript',javascript:'JavaScript',ts:'TypeScript',java:'Java',cpp:'C++',c:'C',go:'Go',rs:'Rust',cs:'C#',kt:'Kotlin',rb:'Ruby',php:'PHP',swift:'Swift',scala:'Scala',sql:'SQL'}[value]||value);},
 company(value){return ({tcs:'TCS',ibm:'IBM',hcl:'HCL',facebook:'Meta / Facebook'}[value]||String(value).split('-').map(s=>s[0]?.toUpperCase()+s.slice(1)).join(' '));},
 normalize(value){return String(value).toLowerCase().replace(/[^a-z0-9]/g,'');},
 questionIdentity(value){return String(value).toLowerCase().trim().replace(/^(?:trace, implement and test:|explain and practise:)\s*/,'').replace(/^(?:(?:exercise|question|q)\s*)?\d+\s*[:.)-]\s*/,'').replace(/\s+(?:in|using)\s+(?:python|java|javascript|c\+\+|cpp)\s*[.?!]*$/,'').replace(/[^\p{L}\p{N}+*/%<>=!&|]+/gu,'');},
 makeIndex(data,legacy,tasks){
   const numbers=new Map(),titles=new Map();
   const rows=data.problems.map(p=>({...p,kind:'reference',legacy:[]}));
   rows.forEach(p=>{if(p.number)numbers.set(String(Number(p.number)),p);titles.set(this.questionIdentity(p.title),p);for(const title of p.aliasTitles||[])titles.set(this.questionIdentity(title),p);});
   for(const entry of legacy){const found=titles.get(this.questionIdentity(entry.title))||(entry.number&&numbers.get(String(entry.number)));
     if(found){found.legacy.push(entry);found.topics=[...new Set([...found.topics,...entry.tags])];}
     else {const extra={id:'old-'+entry.key,number:entry.number||'',title:entry.title,difficulty:entry.difficulty,companies:{},topics:entry.tags,solutions:entry.solutionCount,description:entry.hasStatement,kind:'reference',legacy:[entry]};rows.push(extra);titles.set(this.questionIdentity(entry.title),extra);}
   }
   for(const task of tasks){const found=titles.get(this.questionIdentity(task.title));if(found){(found.exercises||=[]).push({id:task.id,title:task.title});}else rows.push({id:'task-'+task.id,taskId:task.id,number:'',title:task.title,difficulty:task.difficulty||'Unknown',companies:{},topics:task.tags||[],solutions:0,description:true,kind:'exercise',runnable:true});}
   return rows;
 },
 uniqueSolutions(solutions){const seen=new Set();return solutions.filter(s=>{const language=({python3:'python',py:'python',js:'javascript',ts:'typescript',cpp:'cpp','c++':'cpp',go:'go'}[s.language]||s.language);const key=language+'|'+s.code.replace(/\r\n/g,'\n').split('\n').map(l=>l.trimEnd()).join('\n').trim();if(seen.has(key))return false;seen.add(key);return true;});},
 state(item){const states=this.progressCache||(this.progressCache=Store.get('library_progress',{})),records=[...(item.aliasIds||[]).map(id=>states[id]),item.number?states['lc-'+Number(item.number)]:null,states[item.id]].filter(Boolean);const merged=Object.assign({},...records);if(!Object.hasOwn(states[item.id]||{},'status')&&records.some(r=>r.status==='solved'))merged.status='solved';if(!Object.hasOwn(states[item.id]||{},'star')&&records.some(r=>r.star))merged.star=true;return merged;},
 setState(id,patch){id=this.byId.get(id)?.id||id;const states=this.progressCache||(this.progressCache=Store.get('library_progress',{}));states[id]={...(states[id]||{}),...patch,updated:Date.now()};Store.set('library_progress',states);},
 key(item,language=this.language){return 'library_draft_'+item.id+'_'+language;},
 draft(item,language=this.language){const exact=Store.getRaw(this.key(item,language),null);if(exact!==null)return exact;for(const id of item.aliasIds||[]){const saved=Store.getRaw('library_draft_'+id+'_'+language,null);if(saved!==null)return saved;}const old=item.legacy?.[0];return old?Store.getRaw('library_draft_'+old.key,null):null;},
 notes(item){for(const id of [item.id,...(item.aliasIds||[]),...(item.legacy||[]).map(p=>p.key)]){const saved=Store.getRaw('library_notes_'+id,null);if(saved!==null)return saved;}return '';},
 async api(path,body,retry=true){
   if(window.PRATICE_STATIC)return BrowserPractice.api(path,body);
   const response=await fetch('/api/'+path,body===undefined?{cache:'no-store'}:{method:'POST',headers:{'Content-Type':'application/json','X-Practice-Token':this.boot.token},body:JSON.stringify(body)});
   if(response.status===403&&body!==undefined&&retry){this.boot=await (await fetch('/api/bootstrap')).json();return this.api(path,body,false);}
   const result=await response.json();if(!response.ok)throw Error(result.error||'Could not complete this action');return result;
 },
 async bootData(){
   [this.data,this.boot]=await Promise.all([this.api('catalog'),this.api('bootstrap')]);
   this.items=this.makeIndex(this.data,OfflineLibrary.catalog.entries,Questions.all());this.byId=new Map(this.items.flatMap(p=>[p.id,...(p.aliasIds||[])].map(id=>[id,p])));this.levelIndex=LevelWise.build(this.items);
   await SaveBridge.sync();this.migrate();return this.data;
 },
 migrate(){
   const states=Store.get('library_progress',{});let changed=false;
   for(const [id,record] of Object.entries(this.boot.state.progress||{})){
     if(!this.byId.has(id)||states[id]?.unifiedMigrated)continue;
     const entry=this.byId.get(id),existing=this.state(entry);states[id]={...existing,star:existing.star||!!record.bookmark,status:existing.status||record.status||'todo',unifiedMigrated:true};
     if(record.notes&&Store.getRaw('library_notes_'+id,null)===null)Store.setRaw('library_notes_'+id,record.notes);
     for(const [language,code] of Object.entries(record.drafts||{}))if(Store.getRaw(this.key(entry,language),null)===null)Store.setRaw(this.key(entry,language),code);
     changed=true;
   }
   if(changed)Store.set('library_progress',states);
 },
 open(view,arg){Navigation.open({view,arg});},
 highlight(view){
   const key=({home:'home',practice:'practice',playground:'playground',mycode:'playground',collection:'practice',question:'practice',list:'practice',problem:'practice','exam-questions':'practice',study:'study',theory:'study',assessments:'assessments',exam:'assessments',written:'assessments',contest:'assessments','classic-session':'assessments','coding-session':'assessments',session:'assessments',revision:'progress-all',dashboard:'progress-all','progress-all':'progress-all',resource:'practice'})[view]||'home';
   document.querySelectorAll('[data-unified-nav]').forEach(b=>b.classList.toggle('active',b.dataset.unifiedNav===key));document.title='Pratice Code · Learn, build & practise';
 },
 activate(route){
   this.saveDraft();if(this.editor){this.editor.dispose();EditorTools.editors=EditorTools.editors.filter(e=>e!==this.editor);this.editor=null;}
   document.querySelectorAll('.view').forEach(el=>el.classList.remove('active'));Router.current='unified';this.root.classList.add('active');this.root.classList.toggle('unified-question-view',route.view==='question');this.route=route;this.highlight(route.view==='collection'&&route.arg==='practice'?'practice':route.view);
   if(!this.data){this.root.innerHTML='<div class="unified-empty">Opening your workspace…</div>';this.ready.then(()=>{if(this.route===route)this.render(route);}).catch(e=>this.error(e));return;}
   this.render(route);
 },
 render(route){this.route=route;if(route.view==='home')this.home();else if(route.view==='collection')this.collection(route.arg||'all');else if(route.view==='question')this.question(route.arg);else if(route.view==='resource')this.resource(route.arg);else if(route.view==='assessments')this.assessments();else this.progress();},
 error(error){this.root.innerHTML=`<div class="unified-shell"><div class="unified-panel"><h2>We couldn't open this section</h2><p>${this.h(error.message||error)}</p><button class="btn-primary" onclick="Unified.open('home')">Go home</button></div></div>`;},
 heading(title,description,buttons=''){return `<header class="unified-heading"><div><div class="unified-kicker">Your personal workspace</div><h1>${title}</h1><p>${description}</p></div><div class="unified-buttons">${buttons}</div></header>`;},
 home(){
   const lessons=Study.lessons(),completed=Object.values(Study.progress()).filter(p=>p.completed).length,solved=this.items.filter(p=>p.kind==='reference'&&this.state(p).status==='solved').length;
   const cards=[['playground','&lt;/&gt;','Coding Lab','Write and run Python, JavaScript, TypeScript, SQL or web projects. Your editor and runtimes are ready offline.','Open the editor'],['practice','{ }','Practice','Work through judged coding exercises, explained MCQs and targeted company preparation.','Build your confidence'],['study','▤','Learn','Follow courses, read worked examples, answer lesson quizzes and keep your own notes.','Explore your courses'],['assessments','◷','Exams & interviews','Take mock tests, coding rounds and cognitive drills, or prepare an interview answer.','Choose a session'],['collection','⌕','Your library','Find questions, source code, company sheets, PDF books and every imported preparation file.','Search your collection'],['progress-all','↗','Progress & revision','Continue saved work, review weak topics and back up everything from one place.','See your progress']];
   const recent=this.items.filter(p=>p.kind==='reference'&&this.state(p).updated).sort((a,b)=>(this.state(b).updated||0)-(this.state(a).updated||0)).slice(0,4);
   this.root.innerHTML=`<main class="unified-shell"><section class="unified-hero"><div><div class="unified-kicker">Pratice Code · One place to grow</div><h1>Learn something.<br>Build something.<br>Get a little better.</h1><p>Your coding tools, study material and placement preparation now live together. Pick up a lesson, try an exercise, or open the editor and make something.</p><div class="unified-buttons"><button class="btn-primary" onclick="Unified.open('playground')">Open Coding Lab →</button><button class="btn-ghost" onclick="Unified.open('study')">Continue learning</button></div></div><div class="unified-hero-side"><button class="unified-step" onclick="Unified.open('study')"><span>01</span><div><strong>Understand the idea</strong><small>Lessons, notes and worked examples</small></div></button><button class="unified-step" onclick="Unified.open('practice')"><span>02</span><div><strong>Put it into practice</strong><small>Coding, SQL and explained questions</small></div></button><button class="unified-step" onclick="Unified.open('progress-all')"><span>03</span><div><strong>Make the progress stick</strong><small>Review, revise and keep going</small></div></button></div></section><section class="unified-stats">${[[lessons.length,'Lessons to explore'],[this.items.filter(p=>p.kind==='reference').length,'Questions & reference topics'],[this.data.resources.length,'Original source files'],[completed,'Lessons completed by you']].map(([n,label])=>`<div class="unified-stat"><strong>${this.count(n)}</strong><small>${label}</small></div>`).join('')}</section><div class="unified-section-title"><h2>What would you like to work on?</h2><span>All in one workspace · Saved locally</span></div><section class="unified-grid">${cards.map(([route,glyph,title,desc,action])=>`<button class="unified-card" onclick="Unified.open('${route}')"><span class="glyph">${glyph}</span><h2>${title}</h2><p>${desc}</p><footer><span>${action}</span><span>↗</span></footer></button>`).join('')}</section>${recent.length?`<section class="unified-panel"><h2>Continue where you left off</h2>${recent.map(p=>`<div class="unified-progress-row"><button onclick="Unified.open('question','${p.id}')">${this.h(p.title)}</button><span>${this.h(this.state(p).status||'In progress')}</span></div>`).join('')}</section>`:''}<div class="unified-note">${solved} reference questions marked solved · ${Progress.solved().length} judged exercises completed · Your progress, drafts and notes stay on this computer.</div></main>`;
 },
 collectionTabs(scope){return `<div class="unified-tabs" aria-label="Library sections">${[['all','Questions & topics'],['levels','Level wise'],['practice','With local tests'],['bookmarks','Saved by you']].map(([id,label])=>`<button class="${id===scope?'active':''}" aria-pressed="${id===scope}" onclick="Unified.open('collection','${id}')">${label}</button>`).join('')}</div>`;},
 importSummary(){const r=this.data.report?.libraryExpansion;if(!r)return '';return `<section class="unified-import-summary" aria-label="Imported study material"><div><strong>${this.count(r.counts.packQuestions)}</strong><span>Python pack questions</span></div><div><strong>${this.count(r.resourcesWithQuestions)}</strong><span>Files & books linked</span></div><div><strong>${this.count(r.counts.sourceLinkQuestions)}</strong><span>Source title / link records</span></div><button class="btn-ghost" onclick="Unified.filters.kind='python-pack';Unified.collection(Unified.scope)">Explore Python pack →</button><button class="btn-ghost" onclick="Unified.filters.kind='files-books';Unified.collection(Unified.scope)">Questions from files →</button></section>`;},
 readingSource(){const p=this.current,d=this.detail;const links=(p.resourceIds||[]).map(id=>{const r=this.data.resources.find(r=>r.id===id);return r?`<button class="btn-ghost" onclick="Unified.open('resource','${id}')">${this.h(r.title)} ↗</button>`:'';}).join('');const seen=new Set(),assets=[d,...(d.variants||[])].filter(v=>v.sourceAsset&&!seen.has(v.sourceAsset)&&seen.add(v.sourceAsset));const pdfs=assets.map(v=>/^assets\/imported\/[a-zA-Z0-9_.-]+\.pdf(?:#page=\d+)?$/.test(v.sourceAsset)?`<a class="btn-ghost" href="${this.h(new URL(v.sourceAsset,document.baseURI).href)}" target="_blank" rel="noopener">Open original PDF${v.sourcePages?' · page '+v.sourcePages.join(', '):''} ↗</a>`:'').join('');if(links||pdfs||p.sourceLabel||p.aliasIds?.length)document.getElementById('unified-statement').insertAdjacentHTML('beforebegin',`<aside class="unified-provenance"><p>${this.h(p.sourceLabel||'Original source material')}${p.aliasIds?.length?' · '+(p.aliasIds.length+1)+' source records grouped here':''}${p.difficultyBasis==='Estimated study difficulty'?' · Difficulty estimated for study':''}</p>${pdfs}${links}</aside>`);},
 platformName(platform){return ({leetcode:'LeetCode','hackerrank-python':'HackerRank Python'})[platform]||'';},
 platformLinks(item){
   const links=(item.platformSources||[]).filter(source=>this.platformName(source.platform)&&/^https:\/\/(?:leetcode\.com\/problems\/[a-z0-9-]+\/?|www\.hackerrank\.com\/challenges\/[a-z0-9-]+\/problem\/?)$/.test(source.url));
   if(!links.length)return '';
   return `<div class="unified-buttons" style="margin:12px 0">${links.map(source=>`<a class="btn-ghost" href="${this.h(source.url)}" target="_blank" rel="noopener noreferrer">${this.h(this.platformName(source.platform))}${source.premium?' · Premium':''} ↗</a>`).join('')}</div>`;
 },
 sourceOptions(){return [['','All sources'],['leetcode','LeetCode'],['hackerrank-python','HackerRank Python'],['python-pack','Python DSA pack · 404'],['files-books','From files & books'],['source-links','Source links'],['existing','Existing collection']].map(([id,label])=>`<option value="${id}" ${id===this.filters.kind?'selected':''}>${label}</option>`).join('');},
 matchesSource(item,source){
   if(!source)return true;
   if(source==='existing')return !item.sourceGroup;
   if(source==='files-books')return !!item.resourceIds?.length;
   if(this.platformName(source))return item.platformSources?.some(link=>link.platform===source)||false;
   return item.sourceGroup===source||item.sourceGroups?.includes(source);
 },
 typeLabel(p){return p.kind==='exercise'?'Judged exercise':p.runnable?'Local practice suite':p.exercises?.length?'Judged exercise available':p.recordType==='source-link'?'Source link · title only':p.recordType==='theory'?'Theory · supplied answer':p.recordType?.endsWith('review')?'Study exercise · from source':p.sourceGroup==='files-books'?'Question · from source':p.sourceGroup==='python-pack'?'PDF question · supplied answer':'Reference & custom input';},
 difficultyLevels:['Easy','Medium','Hard','Unknown'],
 levelSort:'difficulty',
 difficultyBucket(item){
   return this.difficultyLevels.includes(item.difficulty)?item.difficulty:'Unknown';
 },
 orderedLevelRows(rows){
   const titleOrder=new Intl.Collator(undefined,{numeric:true,sensitivity:'base'});
   const number=item=>/^\d+$/.test(String(item.number))?Number(item.number):Number.POSITIVE_INFINITY;
   return rows.sort((left,right)=>{
     const byTitle=titleOrder.compare(left.title,right.title)||left.id.localeCompare(right.id);
     if(this.levelSort==='title')return byTitle;
     if(this.levelSort==='number')return number(left)-number(right)||byTitle;
     return this.difficultyLevels.indexOf(this.difficultyBucket(left))-this.difficultyLevels.indexOf(this.difficultyBucket(right))||byTitle;
   });
 },
 difficultyCollection(scope='levels'){
   const requested=scope.replace('levels-','');
   const selected=this.difficultyLevels.find(level=>level.toLowerCase()===requested)||'';
   if(this.scope==='resources')this.filters.kind='';
   if(this.scope!=='levels-all')this.levelTopic='';
   this.scope='levels-all';
   this.page=0;
   this.filters.difficulty=selected;
   this.filters.company='';
   const topics=[...new Set(this.items.flatMap(item=>item.topics))].sort((a,b)=>a.localeCompare(b));
   this.root.innerHTML=`<main class="unified-shell unified-difficulty-view">
     <header class="unified-heading"><h1>Practice by difficulty</h1></header>
     ${this.collectionTabs('levels')}
     <div class="unified-filters unified-level-filters">
       <label>Source<select aria-label="Question source" onchange="Unified.filters.kind=this.value;Unified.page=0;Unified.results()">${this.sourceOptions()}</select></label>
       <label>Topic<select aria-label="Level topic" onchange="Unified.levelTopic=this.value;Unified.page=0;Unified.results()"><option value="">All topics</option>${topics.map(topic=>`<option value="${this.h(topic)}" ${topic===this.levelTopic?'selected':''}>${this.h(topic)}</option>`).join('')}</select></label>
       <label>Progress<select aria-label="Level progress" onchange="Unified.filters.status=this.value;Unified.page=0;Unified.results()"><option value="">All progress</option>${[['todo','Not started'],['attempted','In progress'],['solved','Solved']].map(([id,label])=>`<option value="${id}" ${this.filters.status===id?'selected':''}>${label}</option>`).join('')}</select></label>
       <label>Sort by<select aria-label="Sort questions" onchange="Unified.levelSort=this.value;Unified.page=0;Unified.results()">${[['difficulty','Difficulty, then title'],['title','Title A–Z'],['number','Problem number']].map(([id,label])=>`<option value="${id}" ${this.levelSort===id?'selected':''}>${label}</option>`).join('')}</select></label>
       <button class="btn-ghost" onclick="Unified.filters={q:'',difficulty:'',company:'',status:'',kind:''};Unified.levelTopic='';Unified.levelSort='difficulty';Unified.open('collection','levels-all')">Clear filters</button>
     </div>
     <section class="unified-difficulty-grid" aria-label="Choose question difficulty">
       ${['',...this.difficultyLevels].map(level=>`<button class="unified-level-card ${level===selected?'active':''}" aria-pressed="${level===selected}" onclick="Unified.open('collection','levels-${level.toLowerCase()||'all'}')">
         <h2>${level==='Unknown'?'Unspecified':level||'All levels'}</h2>
         <div><strong data-level-count="${level}"></strong> questions &amp; topics</div>
       </button>`).join('')}
     </section>
     <div class="unified-filters">
       <input type="search" aria-label="Search level questions" placeholder="Search titles, topics or source IDs" value="${this.h(this.filters.q)}" oninput="Unified.filters.q=this.value;Unified.page=0;Unified.results()">
     </div>
     <details class="unified-panel"><summary>Company preparation · PDF guides</summary><div class="unified-buttons" style="margin-top:14px">${LevelWise.levels.map(level=>`<button class="btn-ghost" onclick="Unified.open('collection','levels-${level.id}')">${this.h(level.title)} →</button>`).join('')}</div></details>
     <div id="unified-results"></div>
   </main>`;
   this.results();
 },
 levelResults(){
   const matches=this.filtered('');
   const counts=new Map([['',matches.length],...this.difficultyLevels.map(level=>[level,0])]);
   for(const item of matches){
     const level=this.difficultyBucket(item);
     counts.set(level,counts.get(level)+1);
   }
   const selected=this.filters.difficulty;
   const rows=selected?matches.filter(item=>this.difficultyBucket(item)===selected):matches;
   return {counts,rows:this.orderedLevelRows(rows)};
 },
 levelCollection(scope){
   if(scope==='levels'||['all','easy','medium','hard','unknown'].includes(scope.slice(7)))return this.difficultyCollection(scope);
   const requested=scope.slice('levels-'.length),level=LevelWise.level(scope==='levels'?(this.levelId||'service'):requested);
   if(this.levelId!==level.id){this.levelTopic='';this.filters={q:'',difficulty:'',company:'',status:'',kind:''};}
   this.levelId=level.id;this.scope='levels';this.page=0;this.filters.company='';
   const rows=this.levelIndex.get(level.id),solved=p=>p.kind==='exercise'?Progress.status(p.taskId)==='solved':this.state(p).status==='solved';
   this.root.innerHTML=`<main class="unified-shell">${this.heading('Study one level at a time.','Follow your three PDF guides with matching questions, focused topics and shared progress.')}${this.collectionTabs('levels')}<section class="unified-level-grid" aria-label="Choose your preparation level">${LevelWise.levels.map(l=>{const items=this.levelIndex.get(l.id),done=items.filter(solved).length;return `<button class="unified-level-card ${l.id===level.id?'active':''}" aria-pressed="${l.id===level.id}" onclick="Unified.open('collection','levels-${l.id}')"><span class="unified-kicker">Level ${l.code}</span><h2>${this.h(l.title)}</h2><p>${this.h(l.subtitle)}</p><div><strong>${this.count(items.length)}</strong> questions & exercises <span>· ${done} solved</span></div><progress value="${done}" max="${Math.max(items.length,1)}" aria-label="Level ${l.code} completion"></progress></button>`;}).join('')}</section><section class="unified-panel unified-level-guide"><div class="unified-section-title"><div><div class="unified-kicker">Level ${level.code} · Your study guide</div><h2>${this.h(level.focus)}</h2></div><a class="btn-ghost" href="/guides/${level.pdf}" target="_blank" rel="noopener">Open original PDF ↗</a></div><p>${this.h(level.companies.join(' · '))}</p><details><summary>Suggested study order & interview preparation</summary><ol>${level.tips.map(t=>`<li>${this.h(t)}</li>`).join('')}</ol></details><p class="unified-note">Questions are matched from your library by the PDF topics and target difficulty. These are study priorities, not guaranteed company questions. The same question can appear in more than one level; its progress is shared.</p></section><div class="unified-filters"><input type="search" aria-label="Search level questions" placeholder="Search questions in this level…" value="${this.h(this.filters.q)}" oninput="Unified.filters.q=this.value;Unified.page=0;Unified.results()"><select aria-label="Level topic" onchange="Unified.levelTopic=this.value;Unified.page=0;Unified.results()"><option value="">All topics · ${this.count(rows.length)}</option>${LevelWise.groups.filter(g=>level.groupIds.includes(g.id)).map(g=>{const n=rows.filter(p=>p.levelTopics.some(t=>t.id===g.id)).length;return `<option value="${g.id}" ${g.id===this.levelTopic?'selected':''}>${this.h(g.title)} (${n})</option>`;}).join('')}</select><select aria-label="Level difficulty" onchange="Unified.filters.difficulty=this.value;Unified.page=0;Unified.results()"><option value="">All difficulties</option>${level.difficulty.map(d=>`<option ${d===this.filters.difficulty?'selected':''}>${d}</option>`).join('')}</select><select aria-label="Level progress" onchange="Unified.filters.status=this.value;Unified.page=0;Unified.results()"><option value="">All progress</option>${[['todo','Not started'],['attempted','In progress'],['solved','Solved']].map(([id,label])=>`<option value="${id}" ${id===this.filters.status?'selected':''}>${label}</option>`).join('')}</select><button class="btn-ghost" onclick="Unified.filters={q:'',difficulty:'',company:'',status:'',kind:''};Unified.levelTopic='';Unified.levelCollection('levels-'+Unified.levelId)">Clear filters</button></div><div id="unified-results"></div></main>`;
   this.results();
 },
 collection(scope='all'){
   if(scope==='resources'){this.filters.kind='files-books';scope='all';}
   if(scope==='levels'||scope.startsWith('levels-'))return this.levelCollection(scope);
   if((this.scope==='resources')!==(scope==='resources'))this.filters.kind='';this.scope=scope;this.page=0;
   this.root.innerHTML=`<main class="unified-shell">${this.heading(scope==='practice'?'Find your next exercise.':'Everything you collected, in one place.',scope==='practice'?'Judged exercises, local practice suites and a full reference collection.':'Search questions, company sheets, reference code, preparation files and PDF books.')}${this.collectionTabs(scope)}${scope!=='resources'?this.importSummary():''}<div class="unified-filters"><input type="search" id="unified-search" aria-label="Search your library" placeholder="Search titles, topics, file names or company names…" value="${this.h(this.filters.q)}" oninput="Unified.filters.q=this.value;Unified.page=0;Unified.results()">${scope!=='resources'?`<select aria-label="Question source" onchange="Unified.filters.kind=this.value;Unified.page=0;Unified.results()">${this.sourceOptions()}</select><select aria-label="Question difficulty" onchange="Unified.filters.difficulty=this.value;Unified.page=0;Unified.results()"><option value="">All difficulties</option>${['Easy','Medium','Hard','Unknown'].map(d=>`<option ${d===this.filters.difficulty?'selected':''}>${d}</option>`).join('')}</select><select aria-label="Company sheet" onchange="Unified.filters.company=this.value;Unified.page=0;Unified.results()"><option value="">All companies</option>${this.data.companies.map(c=>`<option value="${c.slug}" ${c.slug===this.filters.company?'selected':''}>${this.h(this.company(c.slug))}</option>`).join('')}</select><select aria-label="Question progress" onchange="Unified.filters.status=this.value;Unified.page=0;Unified.results()"><option value="">All progress</option>${[['todo','Not started'],['attempted','In progress'],['solved','Solved']].map(([id,label])=>`<option value="${id}" ${id===this.filters.status?'selected':''}>${label}</option>`).join('')}</select>`:`<select aria-label="File type" onchange="Unified.filters.kind=this.value;Unified.page=0;Unified.results()"><option value="">All file types</option>${[...new Set(this.data.resources.map(r=>r.language))].sort().map(l=>`<option value="${l}" ${l===this.filters.kind?'selected':''}>${l.toUpperCase()}</option>`).join('')}</select>`}<button class="btn-ghost" onclick="Unified.filters={q:'',difficulty:'',company:'',status:'',kind:''};Unified.collection(Unified.scope)">Clear filters</button></div><div id="unified-results"></div></main>`;
   this.results();
 },
 filtered(difficulty=this.filters.difficulty){
   const f=this.filters,terms=f.q.toLowerCase().trim().split(/\s+/).filter(Boolean);
   if(this.scope==='resources')return this.data.resources.filter(r=>(!f.kind||r.language===f.kind)&&terms.every(t=>`${r.title} ${r.collection} ${r.company}`.toLowerCase().includes(t)));
   const candidates=this.scope==='levels'?(this.levelIndex.get(this.levelId)||[]):this.items;
   return candidates.filter(p=>{const state=this.state(p),status=p.kind==='exercise'?Progress.status(p.taskId):state.status||'todo';return (this.scope!=='levels'||!this.levelTopic||p.levelTopics.some(t=>t.id===this.levelTopic))&&(this.scope!=='levels-all'||!this.levelTopic||p.topics.includes(this.levelTopic))&&this.matchesSource(p,f.kind)&&(this.scope!=='practice'||p.runnable||p.exercises?.length)&&(this.scope!=='bookmarks'||state.star)&&(!difficulty||(this.scope==='levels-all'?this.difficultyBucket(p):p.difficulty)===difficulty)&&(!f.company||p.companies[f.company])&&(!f.status||status===f.status||(f.status==='todo'&&status==='unsolved'))&&terms.every(t=>`${p.number} ${p.title} ${p.packId||''} ${(p.packIds||[]).join(' ')} ${(p.aliasTitles||[]).join(' ')} ${p.sourceLabel||''} ${(p.platformSources||[]).map(s=>this.platformName(s.platform)+' '+s.id).join(' ')} ${p.topics.join(' ')} ${(p.levelTopics||[]).map(t=>t.title).join(' ')} ${Object.keys(p.companies).join(' ')}`.toLowerCase().includes(t));});
 },
 results(){
   if(!document.getElementById('unified-results'))return;
   const levels=this.scope==='levels-all'?this.levelResults():null;
   if(levels){
     this.root.querySelectorAll('[data-level-count]').forEach(el=>{el.textContent=this.count(levels.counts.get(el.dataset.levelCount));});
   }
   const rows=levels?.rows||this.filtered(),pages=Math.max(1,Math.ceil(rows.length/this.pageSize));
   this.page=Math.min(this.page,pages-1);
   const first=this.page*this.pageSize,visible=rows.slice(first,first+this.pageSize);
   let content=this.scope==='resources'?visible.map(r=>`<button class="unified-file-row" onclick="Unified.open('resource','${r.id}')"><span class="unified-file-type">${this.h(r.language.toUpperCase())}</span><div><strong>${this.h(r.title)}</strong><small>${this.h(r.collection)} · ${(r.size/1024).toFixed(1)} KB · ${(r.questionIds||[]).length} linked questions</small></div></button>`).join(''):`<div class="unified-table-wrap"><table class="unified-table"><thead><tr><th></th><th>Question / topic</th><th>Level</th><th class="unified-extra">Type</th><th class="unified-extra">Progress</th></tr></thead><tbody>${visible.map(p=>{const st=this.state(p),status=p.kind==='exercise'?Progress.status(p.taskId):st.status||'todo';return `<tr><td><button class="unified-star ${st.star?'on':''}" onclick="Unified.star('${p.id}')" aria-label="${st.star?'Unsave':'Save'} ${this.h(p.title)}">${st.star?'★':'☆'}</button></td><td><button class="title" onclick="Unified.openItem('${p.id}')">${p.number?this.h(p.number)+'. ':''}${this.h(p.title)}</button><small>${this.h((this.scope==='levels'?p.levelTopics.map(t=>t.title):p.topics).slice(0,3).join(' · '))||'Imported reference'}</small></td><td><span class="badge ${this.h(p.difficulty)}">${this.h(this.scope==='levels-all'&&this.difficultyBucket(p)==='Unknown'?'Unspecified':p.difficulty)}</span>${p.difficultyBasis==='Estimated study difficulty'?'<small class="unified-estimated">Estimated</small>':''}</td><td class="unified-extra">${this.typeLabel(p)}</td><td class="unified-extra">${status==='solved'?'✓ Solved':status==='attempted'?'In progress':'Not started'}</td></tr>`;}).join('')}</tbody></table></div>`;
   if(!rows.length)content='<div class="unified-empty">No matches. Try another search or clear your filters.</div>';
   document.getElementById('unified-results').innerHTML=`<p class="unified-note" role="status">${this.count(rows.length)} results${this.scope==='resources'?'':' · Only entries labeled with tests are automatically judged.'}</p>${content}<div class="unified-pager"><span>${rows.length?first+1:0}–${Math.min(first+this.pageSize,rows.length)} of ${this.count(rows.length)}</span><div class="unified-buttons"><button class="btn-ghost" ${this.page===0?'disabled':''} onclick="Unified.page--;Unified.results()">← Previous</button><span>${this.page+1} / ${pages}</span><button class="btn-ghost" ${this.page>=pages-1?'disabled':''} onclick="Unified.page++;Unified.results()">Next →</button></div></div>`;
 },
 star(id){const p=this.byId.get(id);this.setState(id,{star:!this.state(p).star});this.results();},
 openItem(id){const p=this.byId.get(id);if(p.kind==='exercise')this.open('problem',p.taskId);else this.open('question',id);},
 async loadDetail(item){
   if(this.details.has(item.id))return this.details.get(item.id);
   const d=item.id.startsWith('old-')?{html:'',source:'',solutions:[]}:await this.api('problem/'+item.id);
   const rawMarkdown=d.html?.includes('class="markdown"');let primary=d.html;
   if(rawMarkdown){const template=document.createElement('template');template.innerHTML=d.html;primary=this.markdown(template.content.textContent);}
   d.documents=primary?[{title:d.source||'Imported statement',html:primary}]:[];for(const v of d.variants||[])d.documents.push({title:v.source||'Alternative source version',html:v.html});
   for(const entry of item.legacy||[]){const record=await OfflineLibrary.load(entry);const documents=record.documents.map(doc=>({title:OfflineLibrary.source(doc.source)+' / '+doc.path,html:this.markdown(doc.text)}));if(rawMarkdown)d.documents.unshift(...documents);else d.documents.push(...documents);for(const s of record.solutions)d.solutions.push({...s,source:(s.origins||[]).map(o=>OfflineLibrary.source(o.source)+' / '+o.path).join(' · ')});}
   d.solutions=this.uniqueSolutions(d.solutions);this.details.set(item.id,d);return d;
 },
 markdown(text){return marked.parse(text.replace(/^---\s*\n[\s\S]*?\n---\s*\n/,'').replace(/^\[TOC\]\s*$/gm,''));},
 starter(item,detail,language=this.language){if(detail.starter?.[language])return detail.starter[language];const s=detail.practice,fn=s?.function||'solve';return language==='python'?`# ${item.title}\n# Return the answer. The runner supplies the arguments.\nclass Solution:\n    def ${fn}(self, ${s?s.params.join(', '):'*args'}):\n        pass\n`:`// ${item.title}\n// Return the answer. The runner supplies the arguments.\nclass Solution {\n    ${fn}(${s?s.params.join(', '):'...args'}) {\n        // Write your solution here\n    }\n}\n`;},
 saveDraft(){if(!this.editor||!this.current)return;Store.setRaw(this.key(this.current),this.editor.getValue());this.setState(this.current.id,{language:this.language});const status=document.getElementById('unified-save');if(status)status.textContent='Saved locally';},
 async question(id){
   const item=this.byId.get(id);if(!item){this.error(Error('Question not found'));return;}
   this.root.innerHTML='<div class="unified-empty">Opening your question and editor…</div>';const route=this.route;
   try{const detail=await this.loadDetail(item);if(this.route!==route)return;this.current=item;this.detail=detail;this.language=this.state(item).language||'python';if(!['python','javascript'].includes(this.language))this.language='python';this.tab='reading';
     this.root.innerHTML=`<main class="unified-code-layout"><section class="unified-reading"><div class="unified-question-bar"><button class="btn-ghost" onclick="Unified.open('collection')">← Library</button><div class="unified-buttons"><button class="unified-star ${this.state(item).star?'on':''}" onclick="Unified.setState('${id}',{star:!Unified.state(Unified.current).star});this.classList.toggle('on')" aria-label="Save question">★</button><select class="unified-language" aria-label="Your progress" onchange="Unified.setState('${id}',{status:this.value})">${[['todo','Not started'],['attempted','In progress'],['solved','Solved · self-assessed']].map(([v,l])=>`<option value="${v}" ${v===(this.state(item).status||'todo')?'selected':''}>${l}</option>`).join('')}</select></div></div><nav class="unified-question-tabs" aria-label="Question details">${[['reading','Read'],['solutions','Reference solutions'],['notes','My notes'],['history','Attempts']].map(([v,l])=>`<button data-unified-tab="${v}" onclick="Unified.tab='${v}';Unified.reading()">${l}</button>`).join('')}</nav><article class="unified-reading-body" id="unified-reading"></article></section><section class="unified-coding"><div class="unified-question-bar"><div class="unified-buttons"><strong style="font-size:11px">Coding workspace</strong><select class="unified-language" aria-label="Code language" onchange="Unified.changeLanguage(this.value)"><option value="python" ${this.language==='python'?'selected':''}>Python</option><option value="javascript" ${this.language==='javascript'?'selected':''}>JavaScript</option></select></div><span class="unified-save" id="unified-save">Saved locally</span></div><div class="unified-editor" id="unified-code"></div>${this.practicePanel(detail)}</section></main>`;
     this.editor=EditorTools.create(document.getElementById('unified-code'),{...monacoOptions(),value:this.draft(item)??this.starter(item,detail),language:Editor.langMap(this.language)});this.editor.onDidChangeModelContent(()=>this.saveDraft());this.practiceInput=detail.practice?'samples':'custom';this.reading();
   }catch(e){if(this.route===route)this.error(e);}
 },
 changeLanguage(language){this.saveDraft();this.language=language;EditorTools.language(this.editor.getModel(),Editor.langMap(language));this.editor.setValue(this.draft(this.current,language)??this.starter(this.current,this.detail,language));},
 reading(){
   const p=this.current,d=this.detail,root=document.getElementById('unified-reading');if(!root)return;
   document.querySelectorAll('[data-unified-tab]').forEach(b=>b.classList.toggle('active',b.dataset.unifiedTab===this.tab));
   if(this.tab==='reading'){
     root.innerHTML=`<h1>${p.number?this.h(p.number)+'. ':''}${this.h(p.title)}</h1><div class="unified-buttons"><span class="badge ${p.difficulty}">${this.h(p.difficulty)}</span>${p.topics.slice(0,4).map(t=>`<span class="unified-status">${this.h(t)}</span>`).join('')}</div>${this.platformLinks(p)}${p.exercises?.length?`<div class="unified-buttons" style="margin:15px 0">${p.exercises.map(q=>`<button class="btn-ghost" onclick="Unified.open('problem',${q.id})">Open input/output exercise →</button>`).join('')}</div>`:''}${d.documents.length>1?`<label class="unified-note">Reading source <select class="unified-language" onchange="Unified.statement(+this.value)">${d.documents.map((doc,i)=>`<option value="${i}">${this.h(doc.title)}</option>`).join('')}</select></label>`:''}<div class="unified-description" id="unified-statement"></div><div class="unified-note">${d.practice?'Local practice suites are separate from official platform submissions. They do not check every possible edge case.':''}</div>`;this.statement(0);this.readingSource();
   }else if(this.tab==='solutions'){
     root.innerHTML=`<h2>Reference solutions</h2><p class="unified-note">Imported reference code is kept with its source. It has not been automatically verified.</p>${d.solutions.length?`<select class="unified-language" style="max-width:100%;width:100%" aria-label="Reference solution" onchange="Unified.solution(+this.value)">${d.solutions.map((s,i)=>`<option value="${i}">${this.h(this.languageName(s.language))} · Reference ${i+1}</option>`).join('')}</select><div id="unified-solution"></div>`:'<p>No separate reference solution was supplied.</p>'}`;if(d.solutions.length)this.solution(0);
   }else if(this.tab==='notes')root.innerHTML=`<h2>Your thinking space</h2><p class="unified-note">Approach, complexity, edge cases and ideas to revisit. Saved with the rest of your learning progress.</p><textarea class="unified-notes" id="unified-notes" aria-label="Personal notes" placeholder="What is the key idea?" oninput="Store.setRaw('library_notes_'+Unified.current.id,this.value)">${this.h(this.notes(p))}</textarea>`;
   else{const history=this.state(p).history||[];root.innerHTML=`<h2>Your attempts</h2>${history.length?history.map(s=>`<div class="unified-progress-row"><div>${this.h(s.verdict)}<small style="display:block;color:var(--text-secondary)">${this.h(s.language)} · ${s.duration||0} ms</small></div><small>${this.h(new Date(s.at).toLocaleString())}</small></div>`).join(''):'<p class="unified-note">Check a full practice suite to record your first attempt.</p>'}`;}
 },
 sanitize(value){const fragment=DOMPurify.sanitize(value,{RETURN_DOM_FRAGMENT:true,FORBID_TAGS:['script','style','form','input','button','iframe','object'],FORBID_ATTR:['style','srcset']});fragment.querySelectorAll('img').forEach(img=>{const src=img.getAttribute('src')||'';if(src.startsWith('offline/images/'))img.src=new URL('studio/'+src,document.baseURI).href;else if(src.startsWith('/assets/imported/'))img.src=new URL(src.slice(1),document.baseURI).href;else img.replaceWith(document.createTextNode('[Diagram not included locally]'));});fragment.querySelectorAll('a').forEach(a=>{const href=a.getAttribute('href')||'';if(/^https?:\/\//.test(href)){a.target='_blank';a.rel='noopener noreferrer';}else a.removeAttribute('href');});return fragment;},
 statement(index){const target=document.getElementById('unified-statement');if(target){const fragment=this.sanitize(this.detail.documents[index]?.html||(this.current.platformSources?.length?'<p>Open the original source above to read the full question.</p>':'<p>No statement was supplied for this entry.</p>'));const first=fragment.firstElementChild;if(first?.matches('h1,h2')&&this.normalize(first.textContent)===this.normalize((this.current.number||'')+this.current.title))first.remove();target.replaceChildren(fragment);}},
 solution(index){const s=this.detail.solutions[index];document.getElementById('unified-solution').innerHTML=`<div class="unified-buttons" style="margin:13px 0"><button class="btn-ghost" onclick="copyText(Unified.detail.solutions[${index}].code,'Code copied')">Copy code</button><button class="btn-ghost" onclick="download(Unified.detail.solutions[${index}].name,Unified.detail.solutions[${index}].code,'text/plain')">Download file</button></div><p class="unified-note">${this.h(s.source||'Original imported collection')}</p><pre><code>${this.h(s.code)}</code></pre>`;},
  practicePanel(detail){
    const suite=detail.practice,samples=suite?.tests.slice(0,2)||[];
    const saved=Store.get(this.practiceInputKey(),null);
    const sampleButtons=samples.map((_,i)=>`<button type="button" class="btn-ghost" data-practice-case="${i}" aria-pressed="${i===0}" onclick="Unified.selectSample(${i})">Sample ${i+1}</button>`).join('');
    return `<section class="unified-runner" aria-label="Local practice runner">
      <header class="practice-run-bar">
        <div class="practice-switch" role="group" aria-label="Practice panel">
          <button type="button" data-practice-panel="input" aria-pressed="true" onclick="Unified.showPracticePanel('input')">Test cases</button>
          <button type="button" data-practice-panel="result" aria-pressed="false" onclick="Unified.showPracticePanel('result')">Results</button>
        </div>
        <div class="practice-run-actions">
          <button class="btn-ghost" id="unified-run" title="Run (Ctrl+Enter)" aria-keyshortcuts="Control+Enter" onclick="Unified.run()">Run</button>
          <button class="btn-primary" id="unified-submit" ${suite?'title="Submit to the full local suite (Ctrl+Shift+Enter)"':'disabled title="No verified local suite for this question"'} aria-keyshortcuts="Control+Shift+Enter" onclick="Unified.run('submit')">Submit</button>
        </div>
      </header>
      <div id="unified-case-panel" class="practice-panel-body">
        ${suite?`<div class="practice-switch practice-case-switch" role="group" aria-label="Test case input">${sampleButtons}<button type="button" class="btn-ghost" data-practice-case="custom" aria-pressed="false" onclick="Unified.selectSample('custom')">Custom</button></div>`:''}
        <div id="unified-sample" ${suite?'':'hidden'}>${samples.length?this.sampleContent(samples[0],0):''}</div>
        <div id="unified-custom" ${suite?'hidden':''}>
          ${suite?'':'<p class="unified-note">No verified suite is available. Run your function with custom arguments.</p>'}
          <label for="unified-function">Function name</label>
          <input id="unified-function" value="${this.h(suite?.function||saved?.name||'solve')}" ${suite?'readonly':''} spellcheck="false" oninput="Unified.savePracticeInput()">
          <label for="unified-args">Arguments · JSON array in parameter order</label>
          <textarea id="unified-args" rows="3" spellcheck="false" autocomplete="off" oninput="Unified.savePracticeInput()">${this.h(saved?.args??JSON.stringify(samples[0]?.args||[]))}</textarea>
          <p class="practice-input-error" id="unified-input-error" role="alert" hidden></p>
        </div>
      </div>
      <div id="unified-result-panel" class="practice-panel-body" hidden>
        <p id="unified-result-status" class="unified-note" role="status">Run or submit your code to see results.</p>
        <div class="unified-run-result" id="unified-output"></div>
      </div>
    </section>`;
  },
  practiceInputKey(){return 'library_draft_'+this.current.id+'_custom_case';},
  savePracticeInput(){
    if(!this.current)return;
    const args=document.getElementById('unified-args');
    Store.set(this.practiceInputKey(),{args:args.value,name:document.getElementById('unified-function').value});
    document.getElementById('unified-input-error').hidden=true;
    args.removeAttribute('aria-invalid');
  },
  useCaseArguments(values){
    this.showPracticePanel('input');
    this.selectSample('custom');
    const args=document.getElementById('unified-args');
    args.value=JSON.stringify(values);
    this.savePracticeInput();
    args.focus();
  },
  sampleContent(sample,index){
    const fields=sample.args.map((value,i)=>this.practiceValue(this.detail.practice.params?.[i]||`Argument ${i+1}`,value));
    return `<div class="practice-values">${fields.join('')}${this.practiceValue('Expected',sample.expected)}</div>
      <div class="practice-sample-foot"><button type="button" class="btn-ghost" onclick="Unified.selectSample('custom',${index})">Edit as custom</button><span class="unified-note">Run checks samples. Submit checks all ${this.detail.practice.tests.length} local cases.</span></div>`;
  },
  practiceValue(label,value){
    return `<div class="practice-value"><span>${this.h(label)}</span><pre>${this.h(JSON.stringify(value)??'—')}</pre></div>`;
  },
  showPracticePanel(panel){
    document.getElementById('unified-case-panel').hidden=panel!=='input';
    document.getElementById('unified-result-panel').hidden=panel!=='result';
    this.root.querySelectorAll('[data-practice-panel]').forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.practicePanel===panel)));
  },
  selectSample(index,copyIndex){
    const custom=index==='custom';
    this.practiceInput=custom?'custom':'samples';
    const sample=document.getElementById('unified-sample');
    sample.hidden=custom;
    document.getElementById('unified-custom').hidden=!custom;
    this.root.querySelectorAll('[data-practice-case]').forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.practiceCase===String(index))));
    if(!custom)sample.innerHTML=this.sampleContent(this.detail.practice.tests[index],index);
    if(copyIndex!==undefined)this.useCaseArguments(this.detail.practice.tests[copyIndex].args);
  },
  selectResultCase(index){
    const test=this.practiceResults?.[index];
    if(test)this.useCaseArguments(test.args);
  },
  filterPracticeResults(onlyFailed){
    this.root.querySelectorAll('#unified-output [data-case-outcome]').forEach(row=>{
      row.hidden=onlyFailed&&row.dataset.caseOutcome!=='false';
    });
  },
  practiceResult(result){
    const cases=result.cases||[];
    const firstFailure=cases.findIndex(row=>row.passed===false);
    const filter=firstFailure>=0&&cases.some(row=>row.passed===true)?'<label><input type="checkbox" onchange="Unified.filterPracticeResults(this.checked)"> Show only failed cases</label>':'';
    return `${result.error?this.practiceValue('Error',result.error):''}${filter}${cases.map((row,i)=>`<details class="practice-result-case" data-case-outcome="${row.passed}" ${i===Math.max(0,firstFailure)?'open':''}>
      <summary><span>Case ${i+1}</span><span data-outcome="${row.passed}">${row.passed===null?'Executed':row.passed?'Passed':'Wrong answer'}</span></summary>
      <div class="practice-values">${this.practiceValue('Arguments',row.args)}${this.practiceValue('Your output',row.actual)}${row.passed!==null?this.practiceValue('Expected',row.expected):''}</div>
      ${row.passed!==null?`<button type="button" class="btn-ghost practice-reuse-case" onclick="Unified.selectResultCase(${i})">Use as custom</button>`:''}
      </details>`).join('')}${result.stdout?`<details class="practice-result-case" open><summary>Console output</summary><pre>${this.h(result.stdout)}</pre></details>`:''}`;
  },
  async run(mode){
    if(this.running||!this.editor)return;
    const {current:item,detail,language}=this;
    if(mode==='submit'&&!detail.practice)return;
    mode=mode||(!detail.practice||this.practiceInput==='custom'?'custom':'run');
    const code=this.editor.getValue();
    let custom,fn=detail.practice?.function||'solve';
    if(mode==='custom'){
      const args=document.getElementById('unified-args'),inputError=document.getElementById('unified-input-error');
      try{
        custom=JSON.parse(args.value);
        if(!Array.isArray(custom))throw Error();
      }catch{
        this.showPracticePanel('input');
        inputError.textContent='Enter a JSON array of arguments, for example [[2,7,11,15],9].';
        inputError.hidden=false;
        args.setAttribute('aria-invalid','true');
        args.focus();
        return;
      }
      inputError.hidden=true;
      args.removeAttribute('aria-invalid');
      fn=document.getElementById('unified-function').value.trim();
    }
    const output=document.getElementById('unified-output'),status=document.getElementById('unified-result-status');
    const runButton=document.getElementById('unified-run'),submitButton=document.getElementById('unified-submit');
    this.saveDraft();
    this.running=true;
    runButton.disabled=submitButton.disabled=true;
    output.replaceChildren();
    status.dataset.outcome='';
    status.textContent=mode==='submit'?'Checking full local suite…':'Running your code…';
    this.showPracticePanel('result');
    try{
      const request={id:item.id,language,code,mode,custom,function:fn};
      const result=language==='javascript'?await this.runJavaScript(request,detail):await this.api('run',request);
      if(mode==='submit'){
        const state=this.state(item),history=[{verdict:result.verdict,language,duration:result.duration||0,at:Date.now()},...(state.history||[])].slice(0,100);
        this.setState(item.id,{status:result.accepted?'solved':state.status==='solved'?'solved':'attempted',history});
        Learning.record({id:'reference:'+item.id,eventId:'reference-'+Date.now(),source:'reference',topic:item.topics[0]||'Coding',correct:!!result.accepted,timeMs:result.duration||0});
      }
      if(!output.isConnected)return;
      const progressSelect=this.root.querySelector('select[aria-label="Your progress"]');
      if(progressSelect)progressSelect.value=this.state(item).status||'todo';
      if(this.tab==='history')this.reading();
      const cases=result.cases||[],passed=cases.filter(row=>row.passed===true).length;
      this.practiceResults=cases;
      status.dataset.outcome=result.error||cases.some(row=>row.passed===false)?'false':mode==='custom'?'':'true';
      const counts=mode!=='custom'&&cases.length?` · ${passed}/${cases.length} passed`:'';
      const duration=Number.isFinite(result.duration)?` · ${result.duration} ms total`:'';
      status.textContent=`${result.verdict||'Could not run'}${counts}${duration} · ${this.languageName(language)}`;
      output.innerHTML=this.practiceResult(result);
    }catch(e){
      if(output.isConnected){status.dataset.outcome='false';status.textContent='Could not run';output.innerHTML=this.practiceValue('Error',e.message);}
    }finally{
      this.running=false;
      runButton.disabled=false;
      submitButton.disabled=!detail.practice;
    }
  },
 runJavaScript(request,detail){
   if(request.mode!=='custom'&&!detail.practice)return Promise.reject(Error('Use custom input for this reference question.'));
   const tests=request.mode==='custom'?[{args:request.custom}]:detail.practice.tests.slice(0,request.mode==='run'?2:undefined);
   return new Promise((resolve,reject)=>{const worker=new Worker('/function-worker.js'),timer=setTimeout(()=>{worker.terminate();resolve({error:'Time limit exceeded (6 seconds).',verdict:'Time limit exceeded',accepted:false});},6000);worker.onmessage=event=>{clearTimeout(timer);worker.terminate();resolve(event.data);};worker.onerror=event=>{clearTimeout(timer);worker.terminate();reject(Error(event.message||'JavaScript runner failed.'));};worker.postMessage({...request,tests,function:request.mode==='custom'?request.function:detail.practice.function});});
 },
 async resource(id){
   const r=this.data.resources.find(r=>r.id===id),route=this.route;if(!r){this.error(Error('File not found'));return;}this.root.innerHTML='<div class="unified-empty">Opening your file…</div>';
   try{const doc=await this.api('resource/'+id);if(this.route!==route)return;this.resourceDoc=doc;this.root.innerHTML=`<main class="unified-shell">${this.heading(this.h(r.title),this.h(r.collection),'<button class="btn-ghost" onclick="Unified.open(\'collection\')">← Library</button>')}<article class="unified-panel">${doc.kind==='pdf'?`<p>This book is bundled on your computer.</p><a class="btn-primary" style="display:inline-block;margin-top:15px" href="${this.h(doc.asset)}" target="_blank" rel="noopener">Open PDF ↗</a>`:`<div class="unified-buttons"><button class="btn-ghost" onclick="copyText(Unified.resourceDoc.text,'Copied')">Copy</button><button class="btn-ghost" onclick="download('${this.h(r.title.split('/').pop()).replace(/'/g,'')}',Unified.resourceDoc.text,'text/plain')">Download file</button></div><div id="unified-resource-body" class="unified-resource-content"></div>`}</article></main>`;const article=this.root.querySelector('article');if(r.questionIds?.length)article.insertAdjacentHTML('afterbegin',`<section class="unified-source-questions"><h2>Questions from this file · ${r.questionIds.length}</h2><p class="unified-note">Available in Questions & topics and Level wise. Progress is shared.</p>${r.questionIds.map(id=>{const p=this.byId.get(id);return p?`<button class="btn-ghost" onclick="Unified.openItem('${id}')">${this.h(p.title)} · ${this.h(p.difficulty)} →</button>`:''}).join('')}</section>`);if(doc.kind!=='pdf'){const body=document.getElementById('unified-resource-body');if(r.language==='md')body.append(this.sanitize(marked.parse(doc.text)));else body.innerHTML=`<pre class="unified-resource-code"><code>${this.h(doc.text)}</code></pre>`;}}catch(e){if(this.route===route)this.error(e);}
 },
 assessments(){
   const cards=[['exam','{ }','Coding rounds','Timed coding assessments with saved sessions and answer review.'],['written','✓','Aptitude & written tests','Quantitative, logical, verbal and core CS practice with explanations.'],['contest','◷','Coding challenges','Choose a contest, solve its tasks and review your performance.'],['sql','SQL','SQL assessments','Practise real SQLite queries against the included fixture datasets.'],['interview','↗','Interviews & communication','Project discussions, email, essays and interview answers.'],['cognitive','◇','Cognitive drills','Memory, direction tracking and rule-switching training.']];
   this.root.innerHTML=`<main class="unified-shell">${this.heading('Prepare. Practise. Check your progress.','Choose a focused assessment. Sessions and results use the same saved workspace.')}<div class="unified-grid">${cards.map(([v,g,title,desc])=>`<button class="unified-card" onclick="${['sql','interview','cognitive'].includes(v)?`Unified.open('exam-questions','${v}')`:`Unified.open('${v}')`}"><span class="glyph">${g}</span><h2>${title}</h2><p>${desc}</p><footer><span>Open assessment</span><span>→</span></footer></button>`).join('')}</div><div class="unified-panel"><h2>Company preparation</h2><p>TCS, Cognizant, Capgemini and Infosys plans, topic coverage and source-linked preparation material.</p><div class="unified-buttons" style="margin-top:15px"><button class="btn-primary" onclick="Unified.open('exam-questions','roadmap')">Company roadmaps</button><button class="btn-ghost" onclick="Unified.open('exam-questions','reports')">Preparation sources</button></div></div></main>`;
 },
 progress(){
   const refs=this.items.filter(p=>p.kind==='reference'),solved=refs.filter(p=>this.state(p).status==='solved'),started=refs.filter(p=>this.state(p).status==='attempted'),completed=Object.values(Study.progress()).filter(s=>s.completed).length,histories=refs.flatMap(p=>(this.state(p).history||[]).map(h=>({...h,item:p}))).sort((a,b)=>b.at-a.at).slice(0,15);
   this.root.innerHTML=`<main class="unified-shell">${this.heading('Your work adds up.','Coding, learning, assessments and reference practice are saved together.',`<button class="btn-primary" onclick="DataIO.exportProgress()">Back up all progress</button><button class="btn-ghost" onclick="DataIO.importProgress()">Restore progress</button>`)}<section class="unified-stats">${[[completed,'Lessons completed'],[Progress.solved().length,'Judged exercises solved'],[solved.length,'Reference questions solved'],[started.length,'Reference questions in progress']].map(([n,l])=>`<div class="unified-stat"><strong>${this.count(n)}</strong><small>${l}</small></div>`).join('')}</section><div class="unified-grid">${[['dashboard','Your learning dashboard','Daily targets, active time and weak topics.'],['revision','Smart revision','Revisit mistakes and topics that are due.'],['mycode','Saved code','Return to snippets and saved projects.']].map(([v,t,d])=>`<button class="unified-card" onclick="Unified.open('${v}')"><h2>${t}</h2><p>${d}</p><footer><span>Open</span><span>→</span></footer></button>`).join('')}</div><section class="unified-panel"><h2>Recent reference practice</h2>${histories.map(s=>`<div class="unified-progress-row"><button onclick="Unified.open('question','${s.item.id}')">${this.h(s.item.title)}<small style="display:block;color:var(--text-secondary)">${this.h(s.verdict)} · ${this.h(s.language)}</small></button><small>${this.h(new Date(s.at).toLocaleString())}</small></div>`).join('')||'<p>Your completed practice-suite checks will appear here.</p>'}</section><section class="unified-panel"><h2>One backup for the whole workspace</h2><p>Export includes learning, tests, coding history, imported-question drafts, notes and saved references. Folder backup runs locally. External account credentials are excluded.</p><div class="unified-buttons" style="margin-top:13px"><button class="btn-ghost" onclick="SaveBridge.open()">Saving status</button><a class="btn-ghost" href="./downloads/Pratice-Code-Offline.zip" download>Download offline website</a></div></section></main>`;
 },
 async init(){
   this.root=document.createElement('section');this.root.id='view-unified';this.root.className='view unified-view';document.getElementById('app').append(this.root);
   const left=document.querySelector('#navbar .nav-left'),history=left.querySelector('.history-controls'),modes=left.querySelector('.mode-switch');left.replaceChildren();if(history)left.append(history);
   const brand=document.createElement('button');brand.className='logo';brand.innerHTML='<span class="unified-mark">&lt;/&gt;</span>Pratice Code';brand.onclick=()=>this.open('home');left.append(brand);
   if(modes){modes.classList.add('unified-legacy-modes');left.append(modes);}
   const nav=document.createElement('nav');nav.className='unified-nav';nav.setAttribute('aria-label','Main workspace');nav.innerHTML=[['playground','Coding Lab'],['practice','Practice'],['assessments','Exams']].map(([view,label])=>`<button data-unified-nav="${view}" onclick="Unified.open('${view}')">${label}</button>`).join('');left.append(nav);
   document.getElementById('modal-welcome')?.classList.remove('show');document.querySelector('#navbar .avatar').textContent='P';Navigation.controls();
   this.ready=this.bootData();
   const render=Navigation.render.bind(Navigation);Navigation.render=route=>{this.saveDraft();if(this.running){Toast.show('Wait for the current evaluation to finish.','info');return;}if(route.view==='practice')route={view:'collection',arg:'practice'};if(route.view==='library')route={view:'collection'};if(route.view==='problem'&&String(route.arg).startsWith('lc-'))route={view:'question',arg:route.arg};if(route.view==='studio'||route.view==='problems')route={view:'home'};
     if(['home','collection','question','resource','assessments','progress-all'].includes(route.view)){this.activate(route);return;}
     this.route=null;if(this.editor){this.editor.dispose();EditorTools.editors=EditorTools.editors.filter(e=>e!==this.editor);this.editor=null;}render(route);this.highlight(route.view);
   };
   const leave=Navigation.leaveSession.bind(Navigation);Navigation.leaveSession=()=>{if(this.running){Toast.show('Wait for the current evaluation to finish.','info');return false;}this.saveDraft();return leave();};
   const flush=ProgressBackup.flush.bind(ProgressBackup);ProgressBackup.flush=(strict=false)=>{this.saveDraft();return flush(strict);};
   const busy=ProgressBackup.busy.bind(ProgressBackup);ProgressBackup.busy=()=>this.running||busy();
   App.home=()=>this.open('home');App.run=()=>{if(Router.current==='unified'&&this.current&&this.editor)this.run();else if(Router.current==='playground')Playground.run();else Runner.run();};
   const originalRecord=Navigation.record.bind(Navigation);Navigation.record=route=>{const result=originalRecord(route);this.highlight(route.view==='collection'&&route.arg==='practice'?'practice':route.view);return result;};
   const initial=Navigation.parse(location.hash);const route=!location.hash||['home','list','studio','problems'].includes(initial.view)?{view:'playground'}:initial;Navigation.render(route);Navigation.record(route);
   this.ready.catch(e=>this.error(e));
   window.addEventListener('pagehide',()=>this.saveDraft());
   document.addEventListener('keydown',event=>{if(this.editor&&this.route?.view==='question'&&(event.ctrlKey||event.metaKey)&&event.key==='Enter'){event.preventDefault();event.stopImmediatePropagation();this.run(event.shiftKey?'submit':undefined);}},true);
 }
};
// Reuse the same save queue for initial folder restore and subsequent autosaves.
const unifiedOriginalSync=SaveBridge.sync.bind(SaveBridge);
SaveBridge.sync=function(...args){if(this.unifiedPromise)return this.unifiedPromise;this.unifiedPromise=Promise.resolve(unifiedOriginalSync(...args)).finally(()=>{this.unifiedPromise=null;});return this.unifiedPromise;};
SaveBridge.flush=async function(){clearTimeout(this.timer);for(let attempt=0;attempt<4;attempt++){await this.sync();if(this.conflicts)throw Error('Choose which saved versions to keep in Saving status.');if(this.error)throw Error(this.error);if(!this.pending.size&&!this.syncing)return {saved:true};}throw Error('Folder backup is still pending.');};
SaveBridge.flushOnExit=function(){
  if(this.paused||this.conflicts||!LocalBridge.capabilities?.token)return;
  try{ProgressBackup.flush();ClassicSave.persist();LearningTiming.flush();const records={};for(const key of this.pending){const clock=this.clock[key];if(clock&&this.allowed(key))records[key]={...clock,value:this.clean(key,localStorage.getItem(key))};}if(Object.keys(records).length)fetch(new URL('__codelab__/progress',document.baseURI),{method:'POST',keepalive:true,headers:{'Content-Type':'application/json','X-CodeLab-Token':LocalBridge.capabilities.token},body:JSON.stringify({format:1,records})}).catch(()=>{});}catch{}
};
window.addEventListener('pagehide',()=>SaveBridge.flushOnExit());
const unifiedStoreSet=Store.set.bind(Store);
Store.set=function(key,value){const result=unifiedStoreSet(key,value);if(key==='library_progress')Unified.progressCache=value;return result;};
const unifiedRefresh=SaveBridge.refreshViews.bind(SaveBridge);
SaveBridge.refreshViews=function(keys){if(keys.includes('cl_library_progress'))Unified.progressCache=null;return unifiedRefresh(keys);};
const unifiedCardInfo=Learning.cardInfo.bind(Learning),unifiedReview=Learning.reviewOne.bind(Learning),unifiedFocus=Learning.focus.bind(Learning);
Learning.cardInfo=function(card){if(card.source==='reference'){const id=card.id.slice('reference:'.length),p=Unified.byId.get(id);return {title:p?.title||'Reference practice',call:`Unified.open('question','${id}')`};}return unifiedCardInfo(card);};
Learning.reviewOne=function(id){const card=Store.get('revision_state',{})[id];if(card?.source==='reference')return Unified.open('question',id.slice('reference:'.length));return unifiedReview(id);};
Learning.focus=function(source,topic){if(source==='reference'){const p=Unified.items.find(p=>p.kind==='reference'&&p.topics.includes(topic));if(p)return Unified.open('question',p.id);}return unifiedFocus(source,topic);};
UI.welcome=()=>{};
window.addEventListener('DOMContentLoaded',()=>Unified.init());

OfflineAccess.open=async function(){UI.close();let modal=document.getElementById('modal-offline-access');if(!modal){modal=document.createElement('section');modal.id='modal-offline-access';modal.className='modal-overlay';document.body.append(modal);}modal.innerHTML='<div class="modal"><div class="modal-head"><h2>Your offline study website</h2><button class="x-close" onclick="UI.close()" aria-label="Close">×</button></div><div class="modal-body"><p>Courses, practice, tests, books, reference code and the editor engines are included in this folder. You can disconnect the internet. Keep the local launcher running while using the website.</p><div class="academy-actions"><a class="btn-primary" href="./downloads/Pratice-Code-Offline.zip" download>Download complete offline website</a><button class="btn-ghost" onclick="DataIO.exportProgress()">Back up all progress</button><button class="btn-ghost" onclick="DataIO.importProgress()">Restore progress</button><button class="btn-ghost" onclick="SaveBridge.open()">Saving status</button></div><p style="margin-top:15px">To use another computer, extract the full folder and run Install and Start.cmd on Windows, or python3 install.py on macOS/Linux. Python 3.10+ is required; Node.js and npm are not needed.</p><p>Bundled languages work offline. Other languages require a matching local compiler or interpreter. External reference links open their original websites.</p></div><div class="modal-foot"><button class="btn-primary" onclick="UI.close()">Done</button></div></div>';modal.classList.add('show');};
