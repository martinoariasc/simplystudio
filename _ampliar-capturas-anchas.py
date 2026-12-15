# Martino 15/12: «esas imágenes de la parte de meta ads que muestra lo de la cuenta uno, cuenta 2… no abre bien».
# Las capturas de las 4 cuentas son tiras de 4,5:1. En el celular se abrían a 250vw, cortadas a la derecha y sin aviso
# de que se podían deslizar. Ahora: un poco más grandes (letra legible, ~12 px) y, al abrirse, la vista se desliza sola
# hasta el final (donde están las fechas) y vuelve, para que se vea la captura entera. Si la persona toca, se detiene.
# Falla de fondo: la figura era un elemento de grilla y crecía al ancho de la imagen, así que nunca se podía deslizar
# (la captura quedaba cortada). Ahora la figura mide 96vw y la vista desliza adentro.
# La imagen no se toca: cambia solo cómo se muestra.
P=['index.html','agencias.html','tiendas.html','dropshipping.html']
JS='''<script id="lb-paneo">(function(){var lb=document.querySelector('.nov-lb');if(!lb)return;var v=lb.querySelector('.nov-lb-vista'),i=lb.querySelector('.nov-lb-img');if(!v||!i)return;var hecho='',parar=false,red=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;['touchstart','wheel','pointerdown'].forEach(function(e){v.addEventListener(e,function(){parar=true},{passive:true})});function anim(a,b,ms,cb){var t0=performance.now();function f(t){if(parar)return;var p=Math.min(1,(t-t0)/ms),e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;v.scrollLeft=a+(b-a)*e;if(p<1)requestAnimationFrame(f);else if(cb)cb()}requestAnimationFrame(f)}i.addEventListener('load',function(){if(i.naturalWidth<1000){hecho='';return}if(red||hecho===i.src||!v.classList.contains('ancha'))return;hecho=i.src;parar=false;setTimeout(function(){var m=v.scrollWidth-v.clientWidth;if(m<20)return;anim(0,m,2200,function(){setTimeout(function(){anim(m,0,1500)},800)})},400)})})();</script>'''
for f in P:
    h=open(f,encoding='utf-8').read()
    a='.nov-lb-vista.ancha .nov-lb-img{max-width:none;width:250vw;max-height:none}'
    c=h.count(a); h=h.replace(a,'.nov-lb-vista.ancha .nov-lb-img{max-width:none;width:300vw;max-height:none}.nov-lb-es-ancha .nov-lb-fig{width:96vw;min-width:0;max-width:96vw}.nov-lb-vista.ancha{width:100%;max-width:100%}')
    if 'id="lb-paneo"' not in h:
        k=h.rfind('</body>'); h=h[:k]+JS+'\n'+h[k:]
    open(f,'w',encoding='utf-8').write(h)
    print(f,'ancho',c,'paneo',h.count('id="lb-paneo"'))
