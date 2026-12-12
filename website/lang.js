(function(){var d=document.documentElement;
function set(l){d.dataset.l=l;d.lang=l;try{localStorage.setItem('lang',l)}catch(e){}}
var s;try{s=localStorage.getItem('lang')}catch(e){}
var q=/[?&]lang=(id|en)/.exec(location.search);set(q?q[1]:(s==='en'?'en':'id'));
document.getElementById('lang').onclick=function(){set(d.dataset.l==='id'?'en':'id')}})();
