# Martino 15/12: los testimonios se ven solos, sin textos debajo ni al ampliarlos.
# Sale «Alica, negocio de nuestra familia», «Correo recibido por soporte · 0X» y la leyenda del visor
# («Mensaje de un cliente… (1 de 13)», «Captura original…»). Los alt quedan en «Testimonio» (no se ven).
import re
for f in ['index.html','agencias.html','tiendas.html','dropshipping.html']:
    h=open(f,encoding='utf-8').read(); c={}
    h,c['fam']=re.subn(r'<p class="to-fam"><span>[^<]*</span></p>','',h)
    h,c['correo']=re.subn(r'<figcaption>Correo recibido por soporte · \d+</figcaption>','',h)
    h,c['alt']=re.subn(r'alt="(?:Mensaje de un cliente con los anuncios que creó con el método|Captura original del mensaje de Alica, negocio de nuestra familia) \(\d+ de 13\)"','alt="Testimonio"',h)
    h,c['aria']=re.subn(r'aria-label="Capturas de Alica, negocio de nuestra familia"','aria-label="Testimonios"',h)
    if 'id="sin-leyendas"' not in h:
        h=h.replace('</head>','<style id="sin-leyendas">.nov-lb-cap{display:none!important}</style></head>',1); c['css']=1
    open(f,'w',encoding='utf-8').write(h)
    print(f,c,'quedan:',h.count('nuestra familia'),h.count('Correo recibido'),h.count('Mensaje de un cliente'))
