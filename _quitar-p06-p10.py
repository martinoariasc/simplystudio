# Martino 15/12: saca de la portada y de la galería las piezas P06 («MMMM…!» amarillo) y P10 («¿Vendes BELLEZA?»).
import re
for f in ['index.html','agencias.html','tiendas.html','dropshipping.html']:
    h=open(f,encoding='utf-8').read(); a=h
    for k in ('p-p06','p-p10'):
        # en las filas de la portada (lista JS)
        h=re.sub(r'\{src:"assets/s-cinta/'+k+r'\.webp"[^}]*\},?','',h)
        # en la galería (figure entera)
        h=re.sub(r'<figure class="v2-piece[^"]*"><button class="zoomable"[^>]*data-full="assets/s-cinta/'+k+r'\.webp".*?</figure>','',h,flags=re.S)
    h=h.replace(',]',']')
    open(f,'w',encoding='utf-8').write(h)
    print(f,'quedan',h.count('p-p06'),h.count('p-p10'),'cambio',len(a)-len(h))
