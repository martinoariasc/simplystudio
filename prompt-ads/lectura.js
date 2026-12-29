(function(){
  if(navigator.webdriver||/[?&]medir=no\b/.test(location.search)||!('IntersectionObserver' in window))return;
  var K='ss_leyo_v2',e={h:-1,s:0,v:{}},actual=-1,reloj=0,P=null;
  try{e=JSON.parse(sessionStorage.getItem(K))||e}catch(x){}
  function partes(){return P||(P=[].slice.call(document.querySelectorAll('main section[id]')).filter(function(s){return s.offsetHeight>5&&!s.parentElement.closest('section')}))}
  function guarda(){try{sessionStorage.setItem(K,JSON.stringify(e))}catch(x){}}
  function manda(n,d){if(typeof window.fbq==='function')try{fbq('trackCustom',n,d||{})}catch(x){}}
  function nombre(i){return partes()[i].id.replace(/[^a-z0-9]/gi,'_')}
  function una(n,d){if(e.v[n])return;e.v[n]=1;manda(n,d)}
  function parteDe(x){for(var i=0;i<partes().length;i++)if(partes()[i].contains(x))return i;return -1}
  function salto(x){
    var n=parteDe(x),a=Math.max(actual,0);
    if(n<=a+1)return;
    una('Salto_con_boton',{desde:nombre(a),hasta:nombre(n)});
    e.s=1;e.j=-1;guarda();
  }
  document.addEventListener('click',function(ev){
    var a=ev.target.closest&&ev.target.closest('a[href^="#"]'),h=a&&a.getAttribute('href').slice(1),x=h&&document.getElementById(h);
    if(x)salto(x);
  },true);
  function quieto(n){
    if(n<0)return;
    if(e.s){
      if(e.j>=0)while(e.j<n)una('Salto_'+nombre(++e.j));
      else e.j=n;
      una('Salto_'+nombre(n));
    }
    else for(;e.h<n;){e.h++;manda('Bajo_'+nombre(e.h),{porcentaje:Math.round((e.h+1)*100/partes().length)})}
    guarda();
  }
  function empezar(){
    if(!partes().length)return;
    var x=location.hash.length>1&&document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if(x&&parteDe(x)>e.h+1){e.s=1;e.j=-1}
    var ojo=new IntersectionObserver(function(es){
      es.forEach(function(q){if(q.isIntersecting){actual=partes().indexOf(q.target);clearTimeout(reloj);reloj=setTimeout(function(){quieto(actual)},600)}});
    },{rootMargin:'-50% 0px -50% 0px'});
    partes().forEach(function(p){ojo.observe(p)});
  }
  if(document.readyState==='complete')setTimeout(empezar,400);else addEventListener('load',function(){setTimeout(empezar,400)});
})();
