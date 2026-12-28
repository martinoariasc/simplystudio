(function(){
  if(navigator.webdriver||/[?&]medir=no\b/.test(location.search)||!('IntersectionObserver' in window))return;
  function empezar(){
    var partes=[].slice.call(document.querySelectorAll('main section[id]')).filter(function(s){return s.offsetHeight>5&&!s.parentElement.closest('section')});
    if(!partes.length)return;
    var K='ss_leyo_v1',hasta=-1,reloj=0,actual=-1;
    try{hasta=parseInt(sessionStorage.getItem(K)||'-1',10);if(isNaN(hasta))hasta=-1}catch(e){}
    function avisar(n){
      if(n<=hasta||typeof window.fbq!=='function')return;
      for(var i=hasta+1;i<=n;i++)try{fbq('trackCustom','Leyo_'+partes[i].id.replace(/[^a-z0-9]/gi,'_'),{porcentaje:Math.round((i+1)*100/partes.length)})}catch(e){}
      hasta=n;try{sessionStorage.setItem(K,String(n))}catch(e){}
      if(n===partes.length-1)ojo.disconnect();
    }
    var ojo=new IntersectionObserver(function(es){
      es.forEach(function(e){if(e.isIntersecting){actual=partes.indexOf(e.target);clearTimeout(reloj);reloj=setTimeout(function(){avisar(actual)},600)}});
    },{rootMargin:'-50% 0px -50% 0px'});
    partes.forEach(function(p){ojo.observe(p)});
  }
  if(document.readyState==='complete')setTimeout(empezar,400);else addEventListener('load',function(){setTimeout(empezar,400)});
})();
