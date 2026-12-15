# 15/12 (Martino): «Con Gemini, funciona con ChatGPT o con Gemini puede empezar gratis, creo que tiene que estar en otra sección»
# y «el contador... tu precio termina en 23:59:24 y después abajo hay otra vez una cuenta regresiva en rojo. Eso no tiene sentido».
# 1) La línea «Funciona con ChatGPT o con Gemini. Con Gemini puedes empezar GRATIS.» sale de la portada y pasa a «Qué es»,
#    justo después de «Cómo se usa» (paso 2: lo arrastras a tu ChatGPT o a tu Gemini).
# 2) En la tarjeta del precio queda UN solo reloj: el rojo de casillas. El texto de arriba dice «Tu precio especial termina en»
#    sin su reloj digital repetido.
import re, sys
PAG = ['index.html', 'agencias.html', 'tiendas.html', 'dropshipping.html']
CSS = ('<style id="gm-en-que-es">.nov-que-es .gm-linea{margin:clamp(28px,4vw,48px) auto 0;padding:clamp(18px,2.4vw,26px) clamp(18px,3vw,34px);'
       'border:1px solid color-mix(in srgb,currentColor 16%,transparent);border-radius:22px;background:color-mix(in srgb,currentColor 6%,transparent);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);max-width:720px}'
       '.price-card .bf-urg b[data-bf-hms]{display:none!important}</style>')
for p in PAG:
    h = open(p, encoding='utf-8').read()
    if 'id="gm-en-que-es"' in h:
        print(p, 'ya estaba'); continue
    m = re.search(r'<div class="gm-linea">.*?</p></div>', h, flags=re.S)
    assert m and h.count('<div class="gm-linea">') == 1, p
    bloque = m.group(0)
    h = h[:m.start()] + h[m.end():]
    ancla = '<div class="nov-qe-cambia reveal">'
    assert h.count(ancla) == 1, p
    h = h.replace(ancla, bloque + ' ' + ancla, 1)
    h = h.replace('</head>', CSS + '</head>', 1)
    open(p, 'w', encoding='utf-8').write(h)
    print(p, 'ok')
