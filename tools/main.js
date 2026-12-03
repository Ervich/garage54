(function(){
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
/* меню */
var nv=$('#nv'),bg=$('#bg');
function menu(o){nv.classList.toggle('o',o);bg.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''}
bg.addEventListener('click',function(){menu(!nv.classList.contains('o'))});
nv.addEventListener('click',function(e){if(e.target.closest('a'))menu(false)});
addEventListener('resize',function(){if(innerWidth>1060)menu(false)});
/* просмотр фото */
var lb=$('#lb'),li=$('img',lb),lc=$('p',lb),items=$$('#gl .g'),cur=0;
function show(i){cur=(i+items.length)%items.length;var b=items[cur];li.src=b.dataset.src;li.alt=b.dataset.cap;lc.textContent=b.dataset.cap+'  ·  '+(cur+1)+' / '+items.length}
$('#gl').addEventListener('click',function(e){var b=e.target.closest('.g');if(!b)return;show(items.indexOf(b));lb.showModal()});
lb.addEventListener('click',function(e){if(e.target===lb||e.target.closest('.x'))lb.close();else if(e.target.closest('.lp'))show(cur-1);else if(e.target.closest('.lx'))show(cur+1)});
lb.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1)});
var tx=0;lb.addEventListener('touchstart',function(e){tx=e.changedTouches[0].clientX},{passive:true});lb.addEventListener('touchend',function(e){var d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>50)show(cur+(d<0?1:-1))},{passive:true});
/* демонстрационная форма записи: ничего не отправляется и не сохраняется */
var bk=$('#bk'),f=$('#bkf'),ok=$('#bk-ok'),sel=$('#bk-s');
function openBook(service){f.reset();f.hidden=false;ok.hidden=true;if(service){for(var i=0;i<sel.options.length;i++)if(sel.options[i].text===service)sel.selectedIndex=i}bk.showModal();$('input',f).focus()}
document.addEventListener('click',function(e){var a=e.target.closest('[data-book]');if(a){e.preventDefault();menu(false);openBook(a.getAttribute('data-book'))}});
bk.addEventListener('click',function(e){if(e.target===bk||e.target.closest('[data-close]'))bk.close()});
f.addEventListener('submit',function(e){e.preventDefault();f.hidden=true;ok.hidden=false;f.reset();$('button',ok).focus()});
/* появление при прокрутке (без JS всё видно) */
document.documentElement.classList.add('js');
$('#yr').textContent=new Date().getFullYear();
$$('.sh,.sv,.pc,.pv,.pn,.hs li,.ac,.dc,.g,.wi,.cl,.cd').forEach(function(el){el.classList.add('rv');var i=[].indexOf.call(el.parentNode.children,el);el.style.transitionDelay=Math.min(i,5)*70+'ms'});
var seen=$$('.hs');
function mark(el){el.classList.add('seen')}
if('IntersectionObserver' in window){
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var t=e.target;t.classList.add('in','seen');io.unobserve(t);if(t.classList.contains('rv'))setTimeout(function(){t.classList.remove('rv','in');t.style.transitionDelay=''},1400)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
 $$('.rv,.hs').forEach(function(el){io.observe(el)});
}else{$$('.rv,.hs').forEach(function(el){el.classList.add('in','seen')})}
/* шапка: прогресс прокрутки и активный пункт */
var hd=$('.hd'),ids=['top','services','prices','works','about','contacts'],lk={};
$$('.nv ul a').forEach(function(a){lk[a.getAttribute('href').slice(1)]=a});
function onScroll(){var h=document.documentElement.scrollHeight-innerHeight;hd.style.setProperty('--p',(h>0?scrollY/h*100:0)+'%');
 var c='top',y=innerHeight*.35;ids.forEach(function(i){var e=document.getElementById(i);if(e&&e.getBoundingClientRect().top<=y)c=i});
 if(innerHeight+scrollY>=document.documentElement.scrollHeight-4)c='contacts';
 for(var k in lk)lk[k].classList.toggle('on',k===c)}
addEventListener('scroll',onScroll,{passive:true});onScroll();
})();
