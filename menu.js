(function(){var b=document.querySelector('.burger'),n=document.querySelector('header nav');
if(!b||!n)return;
function set(o){n.classList.toggle('open',o);b.setAttribute('aria-expanded',o)}
b.onclick=function(){set(!n.classList.contains('open'))};
n.onclick=function(e){if(e.target.closest('a'))set(false)}})();
