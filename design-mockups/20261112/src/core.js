/* MOCKUP CORE: reads the page’s own data (TYPES, variants, FB) and drives the REAL card buttons,
   so adopt/swap/camera/logging logic stays exactly the production code. */
(function(){
var M=window.MK={};
M.LOCKED=__LOCKED__;
M.hi=function(s){return (s||"").replace("_compact_cropped","_600x");};
function pad(n){n=String(n);return n.length<2?"0"+n:n;}
function tm(o,re){var s=o.sess&&o.sess[0];var m=s&&s.t?s.t.match(re):null;return m?pad(m[1])+":"+m[2]:null;}
M.start=function(o){return new Date(o.ed+"T"+(tm(o,/(\d{1,2}):(\d{2})/)||"12:00")+":00");};
M.end=function(o){var e=tm(o,/[–-]\s*(\d{1,2}):(\d{2})/);return e?new Date(o.ed+"T"+e+":00"):new Date(M.start(o).getTime()+3*36e5);};
M.list=function(){var a=[];TYPES.forEach(function(g){g.opts.forEach(function(o){if(o.ed)a.push({g:g,o:o,N:g.opts.length,_vi:0});});});
  var now=Date.now();a=a.filter(function(x){return M.end(x.o).getTime()>now;});a.sort(function(x,y){return M.start(x.o)-M.start(y.o);});return a;};
M.count=function(){var ids=[],dup=false;TYPES.forEach(function(g){g.opts.forEach(function(o){[o].concat(o.alts||[]).forEach(function(v){v.items.forEach(function(it){if(ids.indexOf(it.id)>=0)dup=true;else ids.push(it.id);});});});});return{n:ids.length,dup:dup};};
M.countText=function(){var c=M.count();return " This edition "+c.n+"  items，"+(c.dup?" has duplicates":" no duplicates");};
M.card=function(x){return document.querySelector('.sc[data-id="'+x.o.id+'"]');};
M.V=function(x){return variants(x.o);};
M.vi=function(x){var c=M.card(x);var V=M.V(x);return Math.min(c?(c._vi||0):x._vi,V.length-1);};
M.cur=function(x){return M.V(x)[M.vi(x)];};
M.items=function(v){return v.items.filter(function(it){return !/^P-/.test(it.id||"")&&!/-P-/.test(v.rec||"");});};
M.setVi=function(x,k){var c=M.card(x);x._vi=k;if(c){c._vi=k;FB.cur[x.o.ev]=k;fbSave();paint(c,x.o,x.N);c.dispatchEvent(new Event("repaint"));}};
M.swap=function(x){var c=M.card(x);if(c){c.querySelector(".fbtn.sec").click();}else{if(x._vi+1<M.V(x).length)x._vi++;}return M.cur(x);};
M.adopt=function(x){var c=M.card(x);if(c)c.querySelector(".fbtn.pri").click();};
M.adopted=function(x,v){return FB.adopted[x.o.ev]===v.rec;};
M.cam=function(x){var c=M.card(x);if(c)c.querySelector(".fbtn.cam").click();};
M.locked=function(v){return M.LOCKED.indexOf(v.rec)>=0;};
M.when=function(x){var s=x.o.sess&&x.o.sess[0];return s?{d:s.d,w:s.w,t:s.t,n:s.n||x.o.evn,p:s.p}:{d:x.o.ed.slice(5).replace("-","/"),w:"",t:"",n:x.o.evn,p:""};};
M.label=function(x,i){var na=(x.o.alts||[]).length;return i===0?" Main pick":i<=na?" alternate "+i:" new look "+(i-na);};
M.rel=function(x){var d=M.start(x.o),n=new Date();var a=new Date(n.getFullYear(),n.getMonth(),n.getDate()),b=new Date(d.getFullYear(),d.getMonth(),d.getDate());var k=Math.round((b-a)/864e5);return k===0?(d.getHours()>=17?"TONIGHT":"TODAY"):k===1?"TOMORROW":"IN "+k+" DAYS";};
M.e=function(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e;};
M.esc=function(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});};
M.short=function(n){return String(n||"").replace(/\s*\(.*?\)|\s*\[.*?\]|\s+[A-Z]{2}\d{3}\b|\s+F\d{2}[A-Z]{2}\d{3}|_\dColors/g,"").trim();};
})();
