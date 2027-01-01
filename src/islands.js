// Language Islands: daily 10 phrases, listen & shadow -> recall, simple spaced repetition (localStorage).
(function(){
"use strict";
var DATA=JSON.parse(document.getElementById("islandsData").textContent);
var P={},ORDER=[],ISL={};
DATA.islands.forEach(function(i){ISL[i.id]=i});
DATA.phrases.forEach(function(p){P[p.id]=p;ORDER.push(p.id)});
var KEY="ruDrills.islands.v1",SIZE=10,INT=[1,2,4,7,15,30,60],SLOW=0.6;
var $=function(id){return document.getElementById(id)};
var card=$("card");

// ---------- dates ----------
function ymd(d){return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")}
function today(){var q=new URLSearchParams(location.search).get("today");return q&&/^\d{4}-\d\d-\d\d$/.test(q)?q:ymd(new Date())}
function addDays(s,n){var a=s.split("-").map(Number),d=new Date(Date.UTC(a[0],a[1]-1,a[2]+n));return d.toISOString().slice(0,10)}

// ---------- state ----------
function blank(){return {cards:{},streak:{last:"",count:0},island:"all",session:null,history:{}}}
var S;
function load(){try{S=JSON.parse(localStorage.getItem(KEY)||"null")}catch(e){S=null}
  S=normState(S);}
var saveHooks=[],applying=false;
// Sync timestamps live in a separate localStorage key (MKEY), not inside the Islands state, so the
// saved state keeps exactly the same shape as before sync existed. updatedAt (ms) is stamped on
// every user-driven save so sync can tell which copy of the state / today's session is newer.
// Applying cloud data (apply) does not stamp or notify.
var MKEY="ruDrills.islands.syncmeta.v1";
function getMeta(){try{return JSON.parse(localStorage.getItem(MKEY)||"null")||{}}catch(e){return {}}}
function setMeta(m){try{localStorage.setItem(MKEY,JSON.stringify(m))}catch(e){}}
function save(){if(!applying){var m=getMeta();m.updatedAt=Date.now();setMeta(m)}try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}
  if(!applying)saveHooks.forEach(function(f){try{f()}catch(e){}})}
function normState(x){var b=blank();if(!x||typeof x!=="object")x={};var o={};for(var k in x)o[k]=x[k];for(var k2 in b)if(!(k2 in o))o[k2]=b[k2];
  if(o.island!=="all"&&!ISL[o.island])o.island="all";
  if(!o.cards||typeof o.cards!=="object")o.cards={};if(!o.history||typeof o.history!=="object")o.history={};
  if(!o.streak||typeof o.streak!=="object")o.streak={last:"",count:0};return o}
function clone(x){return JSON.parse(JSON.stringify(x))}
// State plus the sync timestamps (for cloud sync only).
function withMeta(x){var m=getMeta(),o=clone(x);if(m.updatedAt)o.updatedAt=m.updatedAt;if(m.resetAt)o.resetAt=m.resetAt;return o}
// True when this device holds any real Islands progress (used to decide whether to merge).
function hasProgress(x){x=x||S;return !!(Object.keys(x.cards||{}).length||Object.keys(x.history||{}).length||(x.streak&&x.streak.count)||getMeta().resetAt)}

// ---------- merging local and cloud progress (never lose progress) ----------
// Cards, per phrase id: keep the card that has been reviewed more times (higher reps);
// on equal reps keep the one reviewed later (later "last" date); on a further tie keep the
// one due later; otherwise keep the cloud copy. A phrase present on only one side is kept.
function pickCard(a,b){
  if(!a)return b;if(!b)return a;
  if((a.reps||0)!==(b.reps||0))return (a.reps||0)>(b.reps||0)?a:b;
  if(String(a.last||"")!==String(b.last||""))return String(a.last||"")>String(b.last||"")?a:b;
  if(String(a.due||"")!==String(b.due||""))return String(a.due||"")>String(b.due||"")?a:b;
  return b;
}
// Streak: the record with the later "last" practice day is the current one; if both were
// last practised on the same day, keep the higher count. An older, higher streak is not
// revived, because by the later date it may already have been broken.
function pickStreak(a,b){
  a=a||{last:"",count:0};b=b||{last:"",count:0};
  if(!a.last)return b;if(!b.last)return a;
  if(a.last!==b.last)return a.last>b.last?a:b;
  return (a.count||0)>(b.count||0)?a:b;
}
function sessProgress(s){return s?(s.i||0)+(s.stage==="done"?0.5:0)+(s.answer?0.25:0):-1}
// Today's session and the chosen island come from whichever state was saved last (updatedAt).
// If neither has a timestamp (old data), keep the session with more progress. A session from
// another day is ignored when the other side has today's.
function mergeIslands(local,cloud){
  if(!local)return normState(clone(cloud));if(!cloud)return normState(clone(local));
  var l=normState(clone(local)),c=normState(clone(cloud)),lu=l.updatedAt||0,cu=c.updatedAt||0;
  // A reset ("Reset Islands progress") newer than the other side's last save wipes that side.
  if((l.resetAt||0)>cu&&(l.resetAt||0)>=(c.resetAt||0))return l;
  if((c.resetAt||0)>lu&&(c.resetAt||0)>=(l.resetAt||0))return c;
  var out=clone(cu>lu?c:l),cards={},hist={};
  Object.keys(c.cards).forEach(function(id){cards[id]=c.cards[id]});
  Object.keys(l.cards).forEach(function(id){cards[id]=pickCard(l.cards[id],c.cards[id])});
  Object.keys(c.history).forEach(function(d){hist[d]=c.history[d]});
  Object.keys(l.history).forEach(function(d){hist[d]=Math.max(l.history[d]||0,hist[d]||0)}); // union of days, higher count
  out.cards=cards;out.history=hist;out.streak=pickStreak(l.streak,c.streak);
  var t=today(),ls=l.session,cs=c.session,ld=ls&&ls.date===t,cd=cs&&cs.date===t,newer;
  if(lu||cu)newer=lu>cu?l:c;else newer=sessProgress(ls)>=sessProgress(cs)?l:c;
  if(ld&&!cd)newer=l;else if(cd&&!ld)newer=c;
  out.session=newer.session||null;out.island=newer.island;
  out.updatedAt=Math.max(lu,cu)||undefined;if(!out.updatedAt)delete out.updatedAt;
  var rs=Math.max(l.resetAt||0,c.resetAt||0);if(rs)out.resetAt=rs;
  return out;
}

// ---------- text checking ----------
function toks(s){
  return String(s||"").replace(/\u0301/g,"").split(/[\s\-\u2010-\u2015]+/).map(function(t){
    var raw=t.replace(/[^\p{L}\p{N}]/gu,"");return {raw:raw,k:raw.toLowerCase().replace(/ё/g,"е")};
  }).filter(function(t){return t.k});
}
function norm(s){return toks(s).map(function(t){return t.k}).join(" ")}
function lcs(a,b){
  var n=a.length,m=b.length,L=[],i,j;
  for(i=0;i<=n;i++){L.push(new Array(m+1).fill(0))}
  for(i=n-1;i>=0;i--)for(j=m-1;j>=0;j--)L[i][j]=a[i].k===b[j].k?L[i+1][j+1]+1:Math.max(L[i+1][j],L[i][j+1]);
  var ua=a.map(function(){return false}),ub=b.map(function(){return false});i=0;j=0;
  while(i<n&&j<m){if(a[i].k===b[j].k){ua[i]=ub[j]=true;i++;j++}else if(L[i+1][j]>=L[i][j+1])i++;else j++}
  return {len:L[0][0],ua:ua,ub:ub};
}
function check(input,p){
  var cands=[p.ru].concat(p.alts||[]),u=toks(input),best=null;
  for(var c=0;c<cands.length;c++){
    var t=toks(cands[c]);
    if(u.length&&norm(input)===norm(cands[c]))return {ok:true,match:cands[c],u:u,t:t,d:lcs(u,t)};
    var d=lcs(u,t),score=d.len*2-Math.abs(t.length-u.length)*0.1;
    if(!best||score>best.score)best={score:score,t:t,d:d,match:cands[c]};
  }
  return {ok:false,match:best.match,u:u,t:best.t,d:best.d};
}
window.IslandsCheck={check:check,norm:norm};

// ---------- speech out ----------
var plays=0;
function speak(text,rate){
  window.__islandsLastSpoken={text:text,rate:rate,at:Date.now()};
  var s=window.speechSynthesis;
  if(!s||typeof window.SpeechSynthesisUtterance!=="function"){toast("This browser can’t speak text. Try Chrome.");return}
  var u=new SpeechSynthesisUtterance(String(text).replace(/\u0301/g,""));u.lang="ru-RU";u.rate=rate;
  var v=window.RuSpeech&&RuSpeech.voice&&RuSpeech.voice();if(v)u.voice=v;
  try{if(s.speaking||s.pending){s.cancel();setTimeout(function(){s.speak(u)},60)}else s.speak(u)}catch(e){}
}
var tt=null;
function toast(m){var t=$("toast");t.textContent=m;t.classList.remove("hidden");clearTimeout(tt);tt=setTimeout(function(){t.classList.add("hidden")},3500)}

// ---------- speech in (optional) ----------
var SR=window.SpeechRecognition||window.webkitSpeechRecognition||null;

// ---------- SRS ----------
function isDue(c,t){return c&&c.reps>0&&c.due<=t}
function counts(){
  var t=today(),due=0,learned=0;
  for(var id in S.cards){var c=S.cards[id];if(!P[id])continue;if(c.reps>0)learned++;if(isDue(c,t))due++}
  var scope=S.island==="all"?ORDER:ISL[S.island].ids,nw=scope.filter(function(id){return !S.cards[id]}).length;
  return {due:due,learned:learned,nw:nw};
}
function scopeIds(){return S.island==="all"?ORDER:ISL[S.island].ids}
function byDue(a,b){return S.cards[a].due<S.cards[b].due?-1:S.cards[a].due>S.cards[b].due?1:ORDER.indexOf(a)-ORDER.indexOf(b)}
// Fill `add` from the chosen island (or all islands): due reviews first, then new phrases.
// early=true also allows learned phrases that are not due yet (soonest due first), used for
// "Practice more" and when a chosen island has nothing due and nothing new left.
function fillFrom(add,have,target,early){
  var t=today(),scope=scopeIds();
  scope.filter(function(id){return !have[id]&&isDue(S.cards[id],t)}).sort(byDue)
    .forEach(function(id){if(add.length<target){add.push({id:id,kind:"review"});have[id]=1}});
  for(var i=0;i<scope.length&&add.length<target;i++){var id=scope[i];if(!S.cards[id]&&!have[id]){add.push({id:id,kind:"new"});have[id]=1}}
  if(early&&add.length<target){
    scope.filter(function(id){return !have[id]&&S.cards[id]&&S.cards[id].reps>0}).sort(byDue).slice(0,target-add.length)
      .forEach(function(id){add.push({id:id,kind:"review"});have[id]=1});
  }
}
function buildSession(extra){
  var items=[];
  fillFrom(items,{},SIZE,!!extra);
  S.session={date:today(),items:items,i:0,stage:items.length?stageFor(items[0]):"done",extra:!!extra,answer:null};
  save();
}
function stageFor(it){return it.kind==="new"?"shadow":"recall"}
function grade(g){
  var ss=S.session,it=ss.items[ss.i],t=today(),c=S.cards[it.id]||{box:-1,reps:0,lapses:0,due:t};
  if(g==="again"){c.box=0;c.lapses++;c.due=addDays(t,1);
    if(!ss.items.some(function(x,k){return k>ss.i&&x.id===it.id})&&it.kind!=="again")ss.items.push({id:it.id,kind:"again"});}
  else if(it.kind==="again"){c.box=0;c.due=addDays(t,1)} // relearned today: start over tomorrow
  else{c.box=Math.min(6,Math.max(0,c.box+(g==="easy"?2:1)));c.due=addDays(t,INT[c.box])}
  c.reps++;c.last=t;S.cards[it.id]=c;
  if(S.streak.last!==t){S.streak.count=(S.streak.last===addDays(t,-1))?S.streak.count+1:1;S.streak.last=t}
  S.history[t]=(S.history[t]||0)+1;
  ss.i++;ss.answer=null;ss.stage=ss.i<ss.items.length?stageFor(ss.items[ss.i]):"done";
  save();render();
}

// ---------- rendering ----------
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function ruHtml(s){return esc(window.RuSpeech?RuSpeech.accent(s):s)}
function tagsFor(it,stageLbl){
  var p=P[it.id],i=ISL[p.island];
  var k=it.kind==="new"?'<span class="tag pos">New</span>':it.kind==="again"?'<span class="tag again">Again</span>':'<span class="tag">Review</span>';
  return '<div class="meta">'+k+'<span class="tag">'+esc(i.icon+" "+i.en)+'</span><span>'+esc(stageLbl)+'</span></div>';
}
function header(){
  var c=counts();$("iDue").textContent=c.due;$("iLearned").textContent=c.learned;$("iNew").textContent=c.nw;$("iStreak").textContent=S.streak.last===today()||S.streak.last===addDays(today(),-1)?S.streak.count:0;
  var ss=S.session,n=ss?ss.items.length:0,i=ss?Math.min(ss.i,n):0;
  $("iBar").style.width=(n?Math.round(100*i/n):0)+"%";
  $("iProg").textContent=ss&&n?(ss.extra?"Extra practice: ":"Today: ")+i+" / "+n+" phrases":"";
  var sel=$("islandSel");sel.innerHTML='<option value="all">All islands (in order)</option>'+DATA.islands.map(function(isl){
    var l=isl.ids.filter(function(id){return S.cards[id]&&S.cards[id].reps>0}).length;
    return '<option value="'+isl.id+'">'+esc(isl.icon+" "+isl.en+" · "+isl.ru+" ("+l+"/"+isl.ids.length+")")+'</option>'}).join("");
  sel.value=S.island;
}
var micAbort=null; // stops a listening mic without grading (set while a Recall card is shown)
function render(){
  micAbort=null;header();var ss=S.session;
  if(!ss||ss.stage==="done"||!ss.items.length)return renderDone();
  var it=ss.items[ss.i];if(!it||!P[it.id]){ss.i++;ss.stage=ss.i<ss.items.length?stageFor(ss.items[ss.i]):"done";save();return render()}
  if(ss.stage==="shadow")renderShadow(it);else renderRecall(it);
}
function renderShadow(it){
  var p=P[it.id];plays=0;
  card.innerHTML=tagsFor(it,"Step 1 of 2 · Listen & shadow")+
    '<div class="ru-big" id="shRu">'+ruHtml(p.ru)+'</div><div class="en-sub" id="shEn">'+esc(p.en)+'</div>'+
    (p.note?'<div class="note" id="shNote">'+esc(p.note)+'</div>':'')+
    '<div class="plays"><button class="btn" id="playN" type="button">▶ Normal</button><button class="btn quiet" id="playS" type="button">🐢 Slow</button></div>'+
    '<div class="pcount" id="pCount">Play it as often as you like and say it out loud with the voice.</div>'+
    '<button class="btn" id="repBtn" type="button">I repeated it → Recall</button>';
  var bump=function(){plays++;$("pCount").textContent="Played "+plays+(plays===1?" time":" times")+" — say it out loud with the voice."};
  $("playN").onclick=function(){speak(p.ru,1);bump()};
  $("playS").onclick=function(){speak(p.ru,SLOW);bump()};
  $("repBtn").onclick=function(){S.session.stage="recall";save();render()};
}
function renderRecall(it){
  var p=P[it.id],ss=S.session;
  card.innerHTML=tagsFor(it,it.kind==="new"?"Step 2 of 2 · Recall":"Recall")+
    '<div class="muted">Say it in Russian:</div><div class="en-big" id="rcEn">'+esc(p.en)+'</div>'+
    '<div class="rcrow"><input type="text" id="rcIn" lang="ru" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" placeholder="Type the Russian…" aria-label="Your Russian">'+
    (SR?'<button class="mic" id="micBtn" type="button" aria-label="Say it (speech check)" title="Say it">🎤</button>':'')+'</div>'+
    '<div class="heard hidden" id="heard"></div>'+
    '<button class="clearbtn hidden" id="clearBtn" type="button" aria-label="Clear answer and start over">Clear</button>'+
    '<button class="btn" id="checkBtn" type="button">Check</button>'+
    '<button class="linkbtn" id="showBtn" type="button">I don’t know — show me</button>'+
    '<div id="rcRes"></div>';
  var inp=$("rcIn");
  if(ss.answer){inp.value=ss.answer.text;showResult(p,ss.answer.text,ss.answer.spoken,true)}
  else setTimeout(function(){try{inp.focus()}catch(e){}},30);
  inp.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();if(!$("rcRes").innerHTML)doCheck(false)}});
  $("checkBtn").onclick=function(){doCheck(false)};
  $("showBtn").onclick=function(){doCheck(false,true)};
  if(SR)$("micBtn").onclick=listen;
  function doCheck(spoken,giveUp){
    var v=giveUp?"":inp.value;if(!giveUp&&!v.trim()){inp.focus();return}
    if(!giveUp&&micPausedText&&v.trim()===micPausedText)spoken=true;
    ss.answer={text:v,spoken:!!spoken};save();showResult(p,v,spoken,false);
  }
  micAbort=function(){ // island switched mid-listen: drop the mic quietly, never grade
    micGen++;micOn=false;micStopping=false;micDone=true;micAfter=null;clearTimeout(micTimer);
    var r=rec;rec=null;if(r){try{r.abort?r.abort():r.stop()}catch(e){}}
  };
  // Mic: keeps listening across pauses (a breath or a thinking pause never ends the attempt).
  // It accepts the phrase by itself only when what was heard is correct; otherwise it waits
  // for Check or Enter to grade. Pausing the mic or editing the text never grades.
  var rec=null,micOn=false,micDone=false,micGen=0,micSegs=[],micCur=[],micTyped="",micRapid=0,micTimer=null,micFatal=false,micBase=0;
  var micStopping=false,micStopGrade=false,micStartedAt=0,micPausedText="";
  function micJoin(a,b){a=String(a||"").trim();b=String(b||"").trim();return a&&b?a+" "+b:(a||b)}
  function micCombos(segs){
    var out=[""];
    segs.forEach(function(alts){
      var nx=[];
      out.forEach(function(pre){alts.slice(0,5).forEach(function(x){nx.push(micJoin(pre,x))})});
      out=nx.length>60?nx.slice(0,60):nx;
    });
    return out;
  }
  function micAll(){return micSegs.concat(micCur)}
  var clearBtn=$("clearBtn");
  function syncClear(){
    var show=!$("rcRes").innerHTML&&!ss.answer&&!micStopping&&(micOn||!!inp.value.trim());
    clearBtn.classList.toggle("hidden",!show);
  }
  function micShow(listening){
    var segs=micAll(),combos=micCombos(segs),pick=combos.filter(function(c){return check(micJoin(micTyped,c),p).ok})[0];
    if(pick==null)pick=segs.map(function(x){return x[0]}).join(" ");
    var full=micJoin(micTyped,pick);
    if(full&&pick.trim())micPausedText=full;
    if(full&&inp.value!==full){
      // Keep the text the user already had exactly as it was until new speech arrives.
      if(pick.trim()||inp.value.trim()!==full)inp.value=full;
    }
    var h=$("heard");h.classList.remove("hidden");
    if(listening)h.textContent=(full?"Heard so far: «"+full+"». ":"Listening… ")+"Take your time — pauses are fine. Tap the mic to pause, or press Check when you’re done.";
    else if(!micFatal)h.textContent=full?"Paused: «"+full+"». Edit, tap the mic to keep speaking, or press Check.":"Stopped listening. Tap the mic to try again, or type it.";
    syncClear();
    return full;
  }
  function micFinish(){
    clearTimeout(micTimer);
    var wasStopping=micStopping,grade=micStopGrade;
    micStopping=false;micDone=true;micOn=false;rec=null;micGen++;
    var b=$("micBtn");if(b){b.classList.remove("on");b.setAttribute("aria-label","Say it (speech check)")}
    if(micCur.length){micSegs=micSegs.concat(micCur);micCur=[]}
    var full=micShow(false),after=micAfter;micAfter=null;
    if($("rcRes").innerHTML)return;
    if(after==="show")show0();
    else if(after==="check"){if(full.trim()&&inp.value.trim()===full.trim())doCheck(true);else chk();}
    else if(wasStopping&&grade&&full.trim())doCheck(true);
  }
  // grade=true: a correct full phrase was heard; false: just pause.
  function micStop(grade){
    if(!micOn||micStopping)return;
    micStopping=true;micStopGrade=!!grade;micOn=false;clearTimeout(micTimer);syncClear();
    var r=rec;
    if(r){
      try{r.stop()}catch(e){}
      // wait for the recognizer's last result + onend, but don't wait forever
      micTimer=setTimeout(function(){if(micStopping){try{r.abort&&r.abort()}catch(e){}micFinish()}},700);
    }else micFinish(); // between automatic restarts: nothing more is coming
  }
  function micStart(){
    var gen=++micGen,r;
    try{r=new SR()}catch(e){micFatal=true;toast("Speech recognition isn’t available here.");micStopping=true;micStopGrade=false;micFinish();return}
    rec=r;micCur=[];micBase=micSegs.length;micStartedAt=Date.now();
    r.lang="ru-RU";r.interimResults=true;r.continuous=true;r.maxAlternatives=5;
    r.onresult=function(e){
      if(gen!==micGen)return;
      var fin=[],inter=[];
      for(var i=0;i<e.results.length;i++){
        var rr=e.results[i],alts=[];for(var k=0;k<rr.length;k++)alts.push(rr[k].transcript);
        (rr.isFinal?fin:inter).push(alts);
      }
      micSegs=micSegs.slice(0,micBase).concat(fin);micCur=inter;
      micRapid=0;
      var full=micShow(!micStopping);
      if(!micStopping&&full.trim()&&check(full,p).ok)micStop(true); // whole phrase correct: accept right away
    };
    r.onerror=function(e){
      if(gen!==micGen)return;
      if(e.error==="not-allowed"||e.error==="service-not-allowed"||e.error==="audio-capture"){
        micFatal=true;
        $("heard").classList.remove("hidden");
        $("heard").textContent=e.error==="audio-capture"?"No microphone was found. You can just type it.":"Microphone access was blocked. Allow it in the browser settings, or just type.";
      }
      // "no-speech", "aborted", "network": onend follows; keep going unless the user finished
    };
    r.onend=function(){
      if(gen!==micGen)return;
      rec=null;
      if(micCur.length){micSegs=micSegs.concat(micCur);micCur=[]}
      if(micStopping){micFinish();return}
      if(micDone||!micOn)return;
      // ended almost immediately without hearing anything: count it, and give up only if it keeps happening
      if(Date.now()-micStartedAt<500)micRapid++;else micRapid=0;
      if(micFatal||micRapid>=12){micStopping=true;micStopGrade=false;micFinish();if(!micFatal&&!$("rcIn").value.trim()){$("heard").textContent="Didn’t catch that — tap the mic to try again, or type it."}return}
      // the browser stopped on its own after a pause: keep what was heard and listen again
      micShow(true);
      micTimer=setTimeout(function(){if(micOn&&!micDone&&!micStopping)micStart()},150);
    };
    try{r.start()}catch(e){rec=null;if(++micRapid<12)micTimer=setTimeout(function(){if(micOn&&!micDone&&!micStopping)micStart()},300);else{micStopping=true;micStopGrade=false;micFinish()}}
  }
  function listen(){
    if(micOn){micStop(false);return} // second tap = pause, don't grade
    if(micStopping||$("rcRes").innerHTML)return;
    micOn=true;micDone=false;micFatal=false;micSegs=[];micCur=[];micRapid=0;
    micTyped=inp.value.trim();
    var b=$("micBtn");b.classList.add("on");b.setAttribute("aria-label","Pause listening");
    $("heard").classList.remove("hidden");
    $("heard").textContent=(micTyped?"Heard so far: «"+micTyped+"». ":"Listening… say the phrase in Russian. ")+"Take your time — pauses are fine. Tap the mic to pause, or press Check when you’re done.";
    micStart();syncClear();
  }
  // Editing the text while listening turns the mic off quietly and keeps the user's edit.
  // Clear discards the current attempt without grading; a fresh recognizer keeps old transcripts out.
  inp.addEventListener("input",function(){
    var h=$("heard");
    micPausedText="";
    if(micOn||micStopping){
      micGen++;clearTimeout(micTimer);
      micOn=false;micStopping=false;micDone=true;micAfter=null;micSegs=[];micCur=[];
      micTyped=inp.value.trim();micBase=0;micFatal=false;
      var r=rec;rec=null;if(r){try{r.abort?r.abort():r.stop()}catch(e){}}
      var b=$("micBtn");if(b){b.classList.remove("on");b.setAttribute("aria-label","Say it (speech check)")}
      if(inp.value.trim()){
        h.classList.remove("hidden");
        h.textContent="Mic paused while editing. Tap the mic to keep speaking, or press Check.";
      }else{
        h.textContent="";h.classList.add("hidden");
      }
    }else if(!ss.answer&&!$("rcRes").innerHTML&&!h.classList.contains("hidden")){
      // Further manual edits: don't leave a stale transcript in the hint.
      if(inp.value.trim()){
        if(!micFatal)h.textContent="Mic paused while editing. Tap the mic to keep speaking, or press Check.";
      }else{
        h.textContent="";h.classList.add("hidden");
      }
    }
    syncClear();
  });
  clearBtn.onclick=function(){
    if($("rcRes").innerHTML||ss.answer||micStopping)return;
    var listening=micOn;
    micGen++;clearTimeout(micTimer);
    var r=rec;rec=null;if(r){try{r.abort?r.abort():r.stop()}catch(e){}}
    micSegs=[];micCur=[];micTyped="";micAfter=null;micBase=0;micRapid=0;micFatal=false;micPausedText="";
    inp.value="";
    var h=$("heard");
    if(listening){
      h.classList.remove("hidden");
      h.textContent="Listening… say the phrase in Russian. Take your time — pauses are fine.";
      micStart();syncClear();
    }else{
      h.textContent="";h.classList.add("hidden");
      syncClear();inp.focus();
    }
  };
  // Check / Enter / "show me" while the mic is on: stop it, wait for its last words, then act.
  var micAfter=null;
  var chk=$("checkBtn").onclick;
  $("checkBtn").onclick=function(){if(micOn||micStopping){micAfter="check";micStop(false);return}chk()};
  var show0=$("showBtn").onclick;
  $("showBtn").onclick=function(){if(micOn||micStopping){micAfter="show";micStop(false);return}show0()};
  inp.addEventListener("keydown",function(e){if(e.key==="Enter"&&(micOn||micStopping)){e.preventDefault();e.stopImmediatePropagation();micAfter="check";micStop(false)}},true);
}
function wordsHtml(list,used,cls){return list.map(function(t,k){return '<span class="w '+(used[k]?"ok":cls)+'">'+esc(t.raw)+'</span>'}).join(" ")}
function showResult(p,text,spoken,restored){
  var r=check(text,p),box=$("rcRes"),giveUp=!text.trim();
  $("checkBtn").classList.add("hidden");$("showBtn").classList.add("hidden");$("rcIn").readOnly=true;
  var heard=$("heard");
  if(heard&&!heard.classList.contains("hidden")){
    heard.textContent=/^(Paused:|Mic paused while editing)/.test(heard.textContent)?(spoken?"Heard: «"+text.trim()+"»":""):heard.textContent;
    if(!heard.textContent)heard.classList.add("hidden");
  }
  if($("clearBtn"))$("clearBtn").classList.add("hidden");
  if($("micBtn"))$("micBtn").disabled=true;
  var h='<div class="fb '+(r.ok?"ok":"bad")+'" id="rcFb"><strong>'+(r.ok?"Верно! ✓":giveUp?"Here it is:":"Не совсем — almost!")+'</strong>';
  if(!r.ok&&!giveUp){
    h+='<div class="dlbl">You '+(spoken?"said":"wrote")+'</div><div class="diff" id="dUser">'+wordsHtml(r.u,r.d.ua,"bad")+'</div>';
    h+='<div class="dlbl">Correct</div><div class="diff" id="dRight">'+wordsHtml(r.t,r.d.ub,"miss")+'</div>';
  }
  h+='<div class="ru-big" id="rcRu" style="margin-top:8px">'+ruHtml(r.ok?r.match:p.ru)+'</div>';
  if(r.ok&&norm(r.match)!==norm(p.ru))h+='<div class="muted">Also common: '+ruHtml(p.ru)+'</div>';
  if(p.note)h+='<div class="note">'+esc(p.note)+'</div>';
  h+='<div class="plays"><button class="btn" id="playN2" type="button">▶ Normal</button><button class="btn quiet" id="playS2" type="button">🐢 Slow</button></div></div>';
  var sug=r.ok?"good":"again";
  if(!r.ok)h+='<button class="btn quiet retrybtn" id="retryBtn" type="button">↻ Try again</button>';
  h+='<div class="grades" role="group" aria-label="How well did you know it?">'+
    '<button class="btn again'+(sug==="again"?" sugg":"")+'" id="gAgain" type="button">Again<small>tomorrow + later today</small></button>'+
    '<button class="btn'+(sug==="good"?" sugg":"")+'" id="gGood" type="button">Good<small>'+ivl("good",p.id)+'</small></button>'+
    '<button class="btn" id="gEasy" type="button">Easy<small>'+ivl("easy",p.id)+'</small></button></div>';
  box.innerHTML=h;
  if($("retryBtn"))$("retryBtn").onclick=function(){
    var now=S.session;
    if(!now||!now.answer)return;
    if(micAbort){micAbort();micAbort=null}
    try{if(window.speechSynthesis)window.speechSynthesis.cancel()}catch(e){}
    now.answer=null;save();render();
  };
  $("playN2").onclick=function(){speak(p.ru,1)};$("playS2").onclick=function(){speak(p.ru,SLOW)};
  $("gAgain").onclick=function(){grade("again")};$("gGood").onclick=function(){grade("good")};$("gEasy").onclick=function(){grade("easy")};
  if(!restored)speak(p.ru,1);
  setTimeout(function(){var b=$(sug==="again"?"gAgain":"gGood");if(b)try{b.focus({preventScroll:true})}catch(e){}},30);
}
function ivl(g,id){var ss=S.session,it=ss&&ss.items[ss.i];if(it&&it.kind==="again")return "in 1 day";var c=S.cards[id],box=c?c.box:-1,nb=Math.min(6,Math.max(0,box+(g==="easy"?2:1))),d=INT[nb];return "in "+d+(d===1?" day":" days")}
function renderDone(){
  var c=counts(),t=today(),n=S.history[t]||0,ss=S.session;
  var rows=DATA.islands.map(function(isl){var l=isl.ids.filter(function(id){return S.cards[id]&&S.cards[id].reps>0}).length;
    return '<div class="irow"><span>'+esc(isl.icon+" "+isl.en)+'</span><span>'+l+" / "+isl.ids.length+'</span></div>'}).join("");
  card.innerHTML='<div class="done"><h2>'+(ss&&ss.items.length?(ss.extra?"Extra round done! 🎉":"Today’s 10 are done! 🎉"):"All caught up")+'</h2>'+
    '<p class="muted" id="doneMsg">'+n+' answers today · '+c.due+' due · '+c.nw+' new left in this choice. Come back tomorrow for reviews.</p>'+
    '<button class="btn" id="moreBtn" type="button">Practice more (another 10)</button>'+
    '<div class="ilist" id="iList">'+rows+'</div></div>';
  $("moreBtn").onclick=function(){buildSession(true);render()};
}

// ---------- wiring ----------
load();
applying=true; // a session built automatically at startup is not a change made by the learner
if(!S.session||S.session.date!==today())buildSession(false);
applying=false;
$("islandSel").addEventListener("change",function(){
  S.island=this.value;var ss=S.session;
  if(micAbort){micAbort();micAbort=null}
  // Jump straight to the chosen island: keep what's already done (and a card already answered,
  // so it can be graded), replace the current unanswered card and everything after it.
  if(ss&&ss.stage!=="done"){
    var answered=!!ss.answer;
    var keep=ss.items.slice(0,ss.i+(answered?1:0)),have={};keep.forEach(function(x){have[x.id]=1});
    var target=Math.max(SIZE,keep.length),add=[];
    fillFrom(add,have,target-keep.length,false);
    if(S.island!=="all"&&!add.length&&keep.length<target)fillFrom(add,have,target-keep.length,true); // learned island, nothing due: early review
    ss.items=keep.concat(add);
    if(ss.i>=ss.items.length)ss.stage="done";
    else if(!answered){ss.answer=null;ss.stage=stageFor(ss.items[ss.i])}
  }else if(ss&&ss.stage==="done"){/* picker applies to the next round */}
  save();render();
});
$("resetI").addEventListener("click",function(){if(confirm("Reset all Language Islands progress"+(window.IslandsCloud&&IslandsCloud.signedIn()?" (on this device and in your account)?":" on this device?"))){S=blank();var rm=getMeta();rm.resetAt=Date.now();setMeta(rm);buildSession(false);render()}});
render();
window.IslandsDebug={state:function(){return S},today:today};
// Bridge for islands-cloud.js (account sync). Unused while signed out.
window.IslandsApp={
  key:KEY,
  snapshot:function(){return withMeta(S)},
  hasLocalProgress:function(){return hasProgress(S)},
  merge:mergeIslands,
  // Replace the state with synced data, save it locally (without stamping/notifying) and redraw.
  apply:function(st){
    if(micAbort){micAbort();micAbort=null}
    applying=true;
    try{var c=clone(st)||{},m={};if(c.updatedAt)m.updatedAt=c.updatedAt;if(c.resetAt)m.resetAt=c.resetAt;
      delete c.updatedAt;delete c.resetAt;setMeta(m);
      S=normState(c);if(!S.session||S.session.date!==today())buildSession(false);else save();}
    finally{applying=false}
    render();
  },
  // True while the learner is in the middle of answering, so a late cloud load waits.
  busy:function(){
    var inp=$("rcIn"),mic=$("micBtn");
    return !!((inp&&inp.value.trim())||(mic&&mic.classList.contains("on")));
  },
  onChange:function(f){saveHooks.push(f)}
};
})();
