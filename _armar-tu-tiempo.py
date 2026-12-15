# Martino 15/12: «Tu tiempo» deja de decir solo «atiendes a tus clientes»: le delegas la creación de imágenes a la IA y ese tiempo es tuyo.
V='<b>Tu tiempo</b><span class="x">En automático, la IA crea mientras tú atiendes a tus clientes y tu negocio</span>'
N='<b>Tu tiempo</b><span class="x">Le delegas la creación de tus imágenes a la IA y ese tiempo vuelve a ser tuyo: para tu negocio, para tus clientes o para descansar</span>'
for f in ['index.html','agencias.html','tiendas.html','dropshipping.html']:
    h=open(f,encoding='utf-8').read(); n=h.count(V)
    if n: open(f,'w',encoding='utf-8').write(h.replace(V,N))
    print(f,n)
