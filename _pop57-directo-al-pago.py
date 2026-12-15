# Martino 15/12: «le di a reclamar y me bajó del todo… no se reclamaba nunca». Al reclamar, después de recargar con el 57,
# se abre directo el pago de USD 57 (clic real en el botón de compra, así cuentan el píxel y el seguimiento).
V="if(t.closest('[data-reclamar]')){s('ss_pop57_v1',String(Date.now()));"
N="if(t.closest('[data-reclamar]')){s('ss_pop57_v1',String(Date.now()));try{sessionStorage.setItem('ss_ir57','1')}catch(x){}"
IR=("<script>/* 15/12: después de «Reclamar mi descuento», directo al pago de USD 57 */!function(){try{if(sessionStorage.getItem('ss_ir57')!=='1')return;"
    "sessionStorage.removeItem('ss_ir57')}catch(e){return}function ir(){var a=document.querySelector('a[href*=\"off=7jhenopp\"]');if(a){a.target='_self';a.click()}}"
    "if(document.readyState==='complete')setTimeout(ir,400);else addEventListener('load',function(){setTimeout(ir,400)})}();</script>")
for f in ['index.html','agencias.html','tiendas.html','dropshipping.html']:
    h=open(f,encoding='utf-8').read()
    if 'ss_ir57' in h: print(f,'ya estaba');continue
    c=h.count(V);h=h.replace(V,N);h=h.replace('</body>',IR+'</body>',1)
    open(f,'w',encoding='utf-8').write(h);print(f,'cambiados',c,'ir57',h.count('ss_ir57'))
