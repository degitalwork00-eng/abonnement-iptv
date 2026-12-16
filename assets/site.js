(function(){
var d=document,root=d.documentElement;root.classList.add('js');
function store(k,v){try{if(v===undefined)return sessionStorage.getItem(k);sessionStorage.setItem(k,v)}catch(e){return null}}
// menu
var b=d.querySelector('.burger'),nav=d.getElementById('nav');
if(b&&nav){b.addEventListener('click',function(){var o=nav.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');b.setAttribute('aria-label',o?'Fermer le menu':'Ouvrir le menu')});}
// pricing groups: mobile pills
function initGroup(g){var pills=g.querySelectorAll('.pill'),cards=g.querySelectorAll('.card'),wrap=g.querySelector('.pills');
function sel(i){pills.forEach(function(p){var on=p.dataset.i==i;p.classList.toggle('on',on);p.setAttribute('aria-pressed',on?'true':'false')});cards.forEach(function(c){c.classList.toggle('show',c.dataset.i==i)});g.dataset.sel=i}
sel(g.dataset.sel||0);
pills.forEach(function(p){p.addEventListener('click',function(){sel(p.dataset.i);if(wrap)wrap.classList.add('used')})});}
d.querySelectorAll('.plan-group').forEach(initGroup);
// premium / diamond toggle with flip
var tg=d.querySelector('.toggle');
if(tg){var flip=d.querySelector('.flip'),reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
tg.querySelectorAll('.t').forEach(function(t){t.addEventListener('click',function(){
 if(t.classList.contains('on'))return;tg.classList.add('used');
 var plan=t.dataset.plan;tg.querySelectorAll('.t').forEach(function(x){var on=x===t;x.classList.toggle('on',on);x.setAttribute('aria-selected',on?'true':'false')});
 tg.classList.toggle('diamond',plan==='diamond');
 var cur=flip.querySelector('.plan-group:not([hidden])'),nxt=flip.querySelector('.plan-group[data-plan="'+plan+'"]');
 function swap(){cur.hidden=true;cur.classList.remove('out');nxt.hidden=false;if(!reduce){nxt.classList.remove('in');void nxt.offsetWidth;nxt.classList.add('in')}}
 if(reduce){swap()}else{cur.classList.add('out');setTimeout(swap,300)}
})})}
// whatsapp popup
var pop=d.getElementById('wa-pop'),last=null;
function openPop(auto){if(!pop)return;last=d.activeElement;pop.hidden=false;var box=pop.querySelector('.wa-box'),f=pop.querySelector('.wa-opt');if(auto===true){box.setAttribute('tabindex','-1');box.focus()}else if(f)f.focus();store('waShown','1')}
function closePop(){if(!pop)return;pop.hidden=true;if(last&&last.focus)last.focus()}
d.querySelectorAll('.js-wa').forEach(function(a){a.addEventListener('click',function(e){if(!pop)return;e.preventDefault();openPop(false)})});
if(pop){pop.addEventListener('click',function(e){if(e.target===pop||e.target.closest('.wa-x'))closePop()});
pop.querySelectorAll('.wa-opt').forEach(function(a){a.addEventListener('click',function(){setTimeout(closePop,50)})});
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!pop.hidden)closePop()});
var auto=function(){if(store('waShown'))return window.removeEventListener('scroll',auto);var h=d.documentElement.scrollHeight-window.innerHeight;if(h>400&&window.scrollY/h>=.7){window.removeEventListener('scroll',auto);openPop(true)}};
window.addEventListener('scroll',auto,{passive:true});}
// sticky trial bar: after hero, hidden over pricing / trial band / footer
var st=d.getElementById('sticky'),hero=d.getElementById('hero');
if(st&&'IntersectionObserver' in window){var past=false,blockers=new Set();
function upd(){var on=past&&blockers.size===0;st.classList.toggle('on',on);st.setAttribute('aria-hidden',on?'false':'true');st.querySelectorAll('a').forEach(function(a){a.tabIndex=on?0:-1})}
if(hero){new IntersectionObserver(function(es){es.forEach(function(e){past=!e.isIntersecting&&e.boundingClientRect.top<0});upd()}).observe(hero)}else{past=true}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)blockers.add(e.target);else blockers.delete(e.target)});upd()});
d.querySelectorAll('.pricing,.trial,#footer').forEach(function(el){io.observe(el)});upd()}
// tv mockup category cycle
d.querySelectorAll('.cats').forEach(function(c){var s=c.querySelectorAll('span'),i=0;if(!s.length||window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;s[0].classList.add('on');setInterval(function(){s[i].classList.remove('on');i=(i+1)%s.length;s[i].classList.add('on')},1800)});
})();
