const state={catalog:null,tracks:{},track:"why",group:"__all__",topics:[],index:0,progress:{studied:{},reviewed:{}}};
const byId=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg";
async function request(path,options={}){const response=await fetch(path,options);if(!response.ok)throw new Error((await response.text())||response.statusText);return response.json();}
function toast(message){const node=byId("toast");node.textContent=message;node.classList.add("show");setTimeout(()=>node.classList.remove("show"),1800);}
function sentence(text){const match=String(text).trim().match(/^(.+?[.!?])(?:\s|$)/);return match?match[1]:String(text).trim();}
function svg(name,attrs={}){const e=document.createElementNS(NS,name);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,String(v));return e;}
function filterTopics(){const q=byId("search").value.trim().toLowerCase();return state.catalog.topics.filter(t=>t.track===state.track&&(state.group==="__all__"||t.group===state.group)&&(!q||`${t.title} ${t.group} ${t.concept} ${t.why} ${t.usage} ${t.internals}`.toLowerCase().includes(q)));}
function renderDiagram(diagram){
  const c=byId("diagram");c.replaceChildren();const nodes=diagram.nodes,w=1000,nodeW=Math.min(180,Math.max(100,(w-90)/Math.max(nodes.length,1)-18));const pos={};
  nodes.forEach((name,i)=>pos[name]={x:35+i*((w-70-nodeW)/Math.max(nodes.length-1,1)),y:nodes.length>5?(i%2?175:65):95});
  const defs=svg("defs"),marker=svg("marker",{id:"arrow",viewBox:"0 0 10 10",refX:"9",refY:"5",markerWidth:"7",markerHeight:"7",orient:"auto-start-reverse"});
  marker.append(svg("path",{d:"M0 0 L10 5 L0 10 z",fill:"#55d9ad"}));defs.append(marker);c.append(defs);
  diagram.edges.forEach((edge,i)=>{const a=pos[edge.from],b=pos[edge.to];if(!a||!b)return;const x1=a.x+nodeW/2,y1=a.y+55,x2=b.x+nodeW/2,y2=b.y;c.append(svg("path",{d:`M${x1} ${y1} C${x1} ${y1+30+i*4},${x2} ${y2-30-i*4},${x2} ${y2}`,fill:"none",stroke:"#55d9ad","stroke-width":"2","marker-end":"url(#arrow)"}));const label=svg("text",{x:(x1+x2)/2,y:Math.max(25,(y1+y2)/2-4),"text-anchor":"middle",fill:"#96acc1","font-size":"11"});label.textContent=edge.label;c.append(label);});
  nodes.forEach((name,i)=>{const p=pos[name],g=svg("g");g.append(svg("rect",{x:p.x,y:p.y,width:nodeW,height:54,rx:10,fill:i%2?"#173b55":"#123a31",stroke:i%2?"#70b8ff":"#55d9ad","stroke-width":"2"}));const text=svg("text",{x:p.x+nodeW/2,y:p.y+31,"text-anchor":"middle",fill:"#edf5fb","font-size":"12","font-weight":"600"});text.textContent=name.length>24?name.slice(0,22)+"…":name;g.append(text);c.append(g);});
}
function renderTopics(){state.topics=filterTopics();state.index=Math.min(state.index,Math.max(0,state.topics.length-1));byId("topics").replaceChildren(...state.topics.map((t,i)=>{const b=document.createElement("button"),key=`${t.track}:${t.id}`;b.className=`topic ${i===state.index?"active":""}`;b.textContent=`${state.progress.studied[key]?"✓ ":""}${t.title}`;b.onclick=()=>{state.index=i;renderTopics();};return b;}));const studied=state.topics.filter(t=>state.progress.studied[`${t.track}:${t.id}`]).length;byId("progress").textContent=`${studied}/${state.topics.length} studied`;renderLesson();}
function renderLesson(){
  const t=state.topics[state.index];if(!t){byId("empty-state").hidden=false;byId("lesson-content").hidden=true;byId("topic-position").textContent="No results";return;}
  byId("empty-state").hidden=true;byId("lesson-content").hidden=false;byId("level").textContent=t.level;byId("track-pill").textContent=state.tracks[t.track].title;byId("topic-position").textContent=`Topic ${state.index+1} of ${state.topics.length}`;byId("group-title").textContent=t.group;byId("title").textContent=t.title;
  byId("quick-what").textContent=sentence(t.concept);byId("quick-why").textContent=sentence(t.why);byId("quick-how").textContent=sentence(t.usage);byId("quick-avoid").textContent=sentence(t.caution);
  byId("concept").textContent=t.concept;byId("usage").textContent=t.usage;byId("internals").textContent=t.internals;byId("caution").textContent=t.caution;byId("interview").textContent=t.interview;byId("java-code").textContent=t.javaCode;byId("configuration").textContent=t.configuration;byId("source").href=t.source;byId("source").textContent=`Official reference: ${t.source}`;
  byId("previous").disabled=state.index===0;byId("next").disabled=state.index>=state.topics.length-1;document.title=`${t.title} - Spring Academy`;renderDiagram(t.diagram);
}
function updateGroups(){const groups=[...new Set(state.catalog.topics.filter(t=>t.track===state.track).map(t=>t.group))];byId("group").replaceChildren(...[["__all__","All groups"],...groups.map(g=>[g,g])].map(([v,l])=>{const o=document.createElement("option");o.value=v;o.textContent=l;return o;}));state.group="__all__";state.index=0;byId("track-note").textContent=state.tracks[state.track].summary;}
function clearFilters(){byId("search").value="";state.group="__all__";byId("group").value="__all__";state.index=0;renderTopics();}
async function start(){const[catalog,progress]=await Promise.all([request("/api/catalog"),request("/api/progress")]);state.catalog=catalog;state.tracks=catalog.tracks;state.progress=progress;byId("track").replaceChildren(...Object.entries(state.tracks).map(([id,t])=>{const o=document.createElement("option");o.value=id;o.textContent=t.title;return o;}));updateGroups();renderTopics();}
byId("track").onchange=e=>{state.track=e.target.value;updateGroups();renderTopics();};byId("group").onchange=e=>{state.group=e.target.value;state.index=0;renderTopics();};byId("search").oninput=()=>{state.index=0;renderTopics();};byId("clear-filters").onclick=clearFilters;byId("empty-clear").onclick=clearFilters;
byId("previous").onclick=()=>{if(state.index>0){state.index--;renderTopics();}};byId("next").onclick=()=>{if(state.index<state.topics.length-1){state.index++;renderTopics();}};
async function copy(value,message){await navigator.clipboard.writeText(value);toast(message);}
byId("copy-java").onclick=()=>{const t=state.topics[state.index];if(t)copy(t.javaCode,"Java copied");};byId("copy-config").onclick=()=>{const t=state.topics[state.index];if(t)copy(t.configuration,"Configuration copied");};byId("copy-diagram").onclick=()=>{const t=state.topics[state.index];if(t)copy(t.diagram.edges.map(e=>`[${e.from}] -- ${e.label} --> [${e.to}]`).join("\n"),"Diagram copied");};
byId("studied").onclick=async()=>{const t=state.topics[state.index];if(!t)return;state.progress=await request("/api/studied",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({track:t.track,topicId:t.id})});renderTopics();toast("Progress recorded");};
byId("record-review").onclick=async()=>{const t=state.topics[state.index];if(!t)return;state.progress=await request("/api/reviewed",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({track:t.track,topicId:t.id,rating:Number(byId("rating").value)})});toast("Review recorded");};

function renderLatestUpdates(items) {
  const cards = items.map(item => {
    const card = document.createElement("article");
    card.className = `latest-card ${item.online ? "online" : "fallback"}`;
    const heading = document.createElement("h3");
    const link = document.createElement("a");
    link.href = item.url; link.target = "_blank"; link.rel = "noopener"; link.textContent = item.title;
    heading.append(link);
    const status = document.createElement("strong");
    status.textContent = item.online ? "ONLINE" : "FALLBACK";
    const checked = document.createElement("p");
    checked.textContent = `Checked at: ${item.checkedAt || "not checked yet"}${item.fallbackSource ? ` · ${item.fallbackSource}` : ""}`;
    const changed = document.createElement("p");
    changed.textContent = `What changed: ${item.whatChanged || "No update signal available."}`;
    const why = document.createElement("p"); why.textContent = `Why it matters: ${item.why}`;
    const next = document.createElement("p"); next.textContent = `Learn next: ${item.learnNext}`;
    card.append(heading, status, checked, changed, why, next);
    if (item.error) { const error = document.createElement("small"); error.textContent = `Fallback detail: ${item.error}`; card.append(error); }
    if (item.limitation) { const limit = document.createElement("small"); limit.textContent = item.limitation; card.append(limit); }
    return card;
  });
  byId("latest-results").replaceChildren(...cards);
}
byId("latest-updates").onclick=async()=>{const dialog=byId("latest-dialog");try{renderLatestUpdates(await request("/api/latest-updates"));dialog.showModal();}catch(error){toast(error.message);}};
byId("close-latest").onclick=()=>byId("latest-dialog").close();
byId("refresh-latest").onclick=async()=>{const button=byId("refresh-latest");button.disabled=true;button.textContent="Checking…";try{renderLatestUpdates(await request("/api/latest-updates/refresh",{method:"POST",headers:{"Content-Type":"application/json"},body:"{}"}));}catch(error){toast(error.message);}finally{button.disabled=false;button.textContent="Check official URLs";}};

byId("quit").onclick=async()=>{try{await request("/api/quit",{method:"POST"});}catch(_){}document.body.innerHTML="<main style='display:block;padding:10vh;text-align:center'><h1>Academy closed</h1><p>You can close this tab.</p></main>";};
start().catch(error=>toast(error.message));
