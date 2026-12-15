# Martino 15/12: «le di a reclamar… y no se reclamaba nunca». Al reclamar se saca pop=1 de la dirección antes de recargar,
# así el pop-up nunca se vuelve a abrir solo después de reclamar (antes, con pop=1, podía quedar en bucle).
V="setTimeout(function(){location.hash='precio';location.reload()},250)"
N=("setTimeout(function(){var q=location.search.replace(/([?&])pop=1(&|$)/,function(a,b,c){return c?b:''}).replace(/[?&]$/,'');"
   "if(q===location.search){location.hash='precio';location.reload()}else location.replace(location.pathname+q+'#precio')},250)")
for f in ['index.html','agencias.html','tiendas.html','dropshipping.html']:
    h=open(f,encoding='utf-8').read();c=h.count(V)
    h=h.replace(V,N);open(f,'w',encoding='utf-8').write(h);print(f,'cambiados',c)
