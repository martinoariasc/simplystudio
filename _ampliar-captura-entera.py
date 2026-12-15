# Martino 15/12: «esta imagen de la medición del CMD, cuando abro, no me abre bien».
# La captura de la medición (1047x728, proporción 1,44) entraba en el modo «ancha» (desplazar de costado,
# pensado para las capturas de cuentas de 4,5:1) y en el celular se abría cortada a la derecha.
# Ahora el modo de desplazar solo se usa con capturas MUY anchas (2,5:1 o más); el resto se abre entera.
import sys
for f in ['index.html','agencias.html','tiendas.html','dropshipping.html']:
    h=open(f,encoding='utf-8').read()
    a='window.innerWidth<720&&t>=1.4'
    n=h.count(a)
    h=h.replace(a,'window.innerWidth<720&&t>=2.5')
    open(f,'w',encoding='utf-8').write(h)
    print(f,'cambiados',n,'quedan 1.4:',h.count(a))
