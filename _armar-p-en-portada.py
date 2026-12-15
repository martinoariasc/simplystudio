# Martino 15/12: los anuncios aesthetic de la tanda P (sin P18) entran a la portada que se mueve sola y a «vas a poder crear».
import re,os
from PIL import Image
SRC='C:/Users/USER/Desktop/Jobs/Productos digitales/simply studio/Web/estrategia/ola1-10-12/gen/'
P=[('P06R','p-p06'),('P08','p-p08'),('P09','p-p09'),('P10','p-p10'),('P11','p-p11'),('P12','p-p12'),('P13','p-p13'),('P14','p-p14'),('P15','p-p15'),('P16','p-p16'),('P17','p-p17'),('P19','p-p19')]
for s,d in P:
    o=f'assets/s-cinta/{d}.webp'
    if not os.path.exists(o):
        im=Image.open(SRC+s+'.png').convert('RGB').resize((900,900),Image.LANCZOS); im.save(o,'WEBP',quality=80,method=6)
ALT='Anuncio hecho con el Método Prompt Ads'
CSS='<style id="fl-cuad">.fl-card.fl-cuad{width:calc(clamp(128px,33vw,250px)*1.25)!important;aspect-ratio:1/1!important}.fl-card.fl-cuad img{aspect-ratio:1/1!important;height:100%}</style>'
def fig(d): return f'<figure class="v2-piece v2-cuad"><button class="zoomable" type="button" data-full="assets/s-cinta/{d}.webp" aria-label="Ampliar anuncio"><img src="assets/s-cinta/{d}.webp" loading="lazy" decoding="async" width="900" height="900" alt="{ALT}"></button></figure>'
for f in ['index.html','agencias.html','tiendas.html','dropshipping.html']:
    h=open(f,encoding='utf-8').read()
    if 'p-p08.webp' in h: print(f,'ya estaba'); continue
    ix=h.find('f.className="fl-card"')
    # 1) portada: las listas de items del script de las filas
    st=h.rfind('<script',0,ix); en=h.find('</script>',ix)
    js=h[st:en]
    arrs=list(re.finditer(r'\[\s*\{src:"assets/[^\]]*\}\s*\]',js))
    assert len(arrs)>=1, (f,len(arrs))
    nuevos=[d for _,d in P]; mitad=[nuevos[0::2],nuevos[1::2]] if len(arrs)>=2 else [nuevos]
    out=js; delta=0
    for k,m in enumerate(arrs[:2]):
        items=re.findall(r'\{src:"[^"]+",alt:"[^"]*"\}',m.group(0))
        add=[f'{{src:"assets/s-cinta/{d}.webp",alt:"{ALT}",c:1}}' for d in mitad[k]]
        res=[]; step=max(2,len(items)//(len(add)+1))
        for n,it in enumerate(items):
            res.append(it)
            if add and (n+1)%step==0: res.append(add.pop(0))
        res+=add
        new='['+','.join(res)+']'
        out=out[:m.start()+delta]+new+out[m.end()+delta:]; delta+=len(new)-(m.end()-m.start())
    out=out.replace('f.className="fl-card";','f.className="fl-card"+(it.c?" fl-cuad":"");',1)
    assert 'fl-cuad' in out, f
    h=h[:st]+out+h[en:]
    h=h.replace('</head>',CSS+'</head>',1)
    # 2) galeria «vas a poder crear»: intercalar en cada .v2-gal-set
    g=h.find('vas a poder crear.'); gs=h.find('<div class="v2-gal-set"',g)
    sets=[]; p=gs
    while True:
        p=h.find('<div class="v2-gal-set"',p)
        if p<0 or p>g+200000: break
        sets.append(p); p+=10
    for sp in reversed(sets):
        # insertar uno despues de cada 3 figuras
        figs=[m.end() for m in re.finditer(r'</figure>',h[sp:sp+120000])]
        cnt=0; pos=[]
        for n,e in enumerate(figs):
            nxt=h[sp+e:sp+e+30]
            if (n+1)%3==0 and cnt<len(P): pos.append(sp+e); cnt+=1
            if h[sp+e:sp+e+6]=='</div>': break
        for k,ps in enumerate(reversed(pos)):
            d=P[len(pos)-1-k][1]; h=h[:ps]+fig(d)+h[ps:]
    open(f,'w',encoding='utf-8').write(h)
    print(f,'portada +12, galeria sets',len(sets),'| p-p en pagina:',len(set(re.findall(r'p-p\d+',h))))
