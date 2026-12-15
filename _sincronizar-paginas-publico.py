#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Arma las 3 páginas por público (tiendas.html, agencias.html, dropshipping.html) como COPIA
EXACTA de index.html (estructura, secciones, CSS, scripts y funciones) y les cambia SOLO el
texto propio de cada público, que vive en _copy-<pagina>.json (pedido de Martino, 15/12:
«quiero que sea todo exactamente todo igual… pero con el copy para la tienda»).

Uso:
    python _sincronizar-paginas-publico.py            arma las 3, corre los controles y escribe
    python _sincronizar-paginas-publico.py --probar   arma y controla, pero NO escribe nada

Cuándo correrlo: cada vez que cambie index.html. Si un anclaje de index ya no se encuentra,
el script FALLA con un mensaje claro y no escribe ninguna página (nunca queda una a medias).

Qué cambia en cada página (todo lo demás es index.html byte por byte):
  head      title, meta description, og:title, og:description, robots y canonical propios;
            el sck de Hotmart empieza con el camino («c-tiendas», «c-agencias», «c-dropshipping»).
  portada   línea de arriba (para quién), titular, bajada y, si la página tiene imágenes
            propias (dropshipping: assets/s-ds), las dos filas que se deslizan.
  qué es    las 4 tarjetas «Lo que cambia para ti» y los chips «Para quién».
  dolor     titular, lista y verdad.
  la IA no lo sabe todo   el párrafo del perfil y, si tiene, el par de imágenes feo/premium.
  avanzado  la bajada.
  para quién (.audience)  el titular, solo si choca con el público.
  preguntas las preguntas propias del público van arriba; «quitar_de_index» saca las que reemplazan.
  cierre    los dos caminos.

Controles (al final, siempre): misma lista de secciones que index, cada <script> de index tal
cual (salvo el sck y, en dropshipping, las filas de la portada), titular propio y sck por camino,
y nada de «October Black», «Black Friday», USD 47 ni fechas en el texto propio.
Solo librería estándar. Conserva el BOM y los saltos de línea de index.html.
"""
import html as htmllib
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(AQUI, 'index.html')
CAMINOS = ['tiendas', 'agencias', 'dropshipping']
PROHIBIDO = [r'October Black', r'Black Friday', r'USD\s*47\b',
             r'\b\d{1,2} de (?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre)\b',
             r'\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b',
             r'\b(?:lunes|martes|miércoles|jueves|viernes|sábado|domingo) \d{1,2}\b']


class Falla(Exception):
    pass


# ------------------------------------------------------------------ utilidades
TOKEN = re.compile(
    r'<!--.*?-->|<script\b.*?</script\s*>|<style\b.*?</style\s*>|'
    r'<(/?)([a-zA-Z][\w:-]*)((?:[^>"\']|"[^"]*"|\'[^\']*\')*?)(/?)>', re.S)
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param',
        'source', 'track', 'wbr'}


def leer(ruta):
    with open(ruta, 'r', encoding='utf-8-sig', newline='') as f:
        return f.read()


def escribir(ruta, s):
    with open(ruta, 'w', encoding='utf-8-sig', newline='') as f:
        f.write(s)


def texto(h):
    h = re.sub(r'<(script|style)\b.*?</\1\s*>', ' ', h, flags=re.S)
    h = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', htmllib.unescape(h)).strip()


def attr(v):
    return htmllib.escape(v, quote=True)


def hijos(s, ini, fin):
    """Hijos directos entre ini y fin, tolerante a etiquetas sin cerrar (como el navegador)."""
    out, pila = [], []
    for m in TOKEN.finditer(s, ini, fin):
        g = m.group(0)
        if m.group(2) is None:
            if not pila:
                tipo = 'script' if g.startswith('<script') else ('style' if g.startswith('<style') else 'comentario')
                out.append((tipo, m.start(), m.end(), g))
            continue
        t = m.group(2).lower()
        if t in VOID or m.group(4):
            if not pila:
                out.append((t, m.start(), m.end(), g))
            continue
        if m.group(1):
            if any(x[0] == t for x in pila):
                while pila:
                    x = pila.pop()
                    if x[0] == t:
                        break
                if not pila:
                    out.append((t, x[1], m.end(), s[x[1]:s.find('>', x[1]) + 1]))
        else:
            pila.append((t, m.start()))
    return out


def secciones(s):
    """Lista de (tipo, id, clase) de los hijos de <main>: la «lista de secciones» de la página."""
    a, b = s.find('<main>'), s.find('</main>')
    if a < 0 or b < 0:
        raise Falla('no encuentro <main>')
    sal = []
    for tipo, _i, _f, g in hijos(s, a + 6, b):
        idm = re.search(r'\bid="([^"]*)"', g)
        cl = re.search(r'\bclass="([^"]*)"', g)
        sal.append((tipo, idm.group(1) if idm else '', cl.group(1) if cl else ''))
    return sal


def span_seccion(s, ancla):
    """(ini, fin) de la <section> cuya etiqueta de apertura contiene `ancla` (debe ser única)."""
    pos = [m.start() for m in re.finditer(r'<section\b[^>]*>', s) if ancla in m.group(0)]
    if len(pos) != 1:
        raise Falla('ANCLAJE: <section %s> aparece %d veces en index.html' % (ancla, len(pos)))
    ini, prof = pos[0], 0
    for m in re.finditer(r'<(/?)section\b[^>]*>', s[ini:]):
        prof += -1 if m.group(1) else 1
        if prof == 0:
            return ini, ini + m.end()
    raise Falla('<section %s> sin cierre' % ancla)


def en_seccion(s, ancla, fn):
    a, b = span_seccion(s, ancla)
    return s[:a] + fn(s[a:b]) + s[b:]


def interno(s, patron, nuevo, que):
    """Reemplaza el grupo del medio de `(abre)(contenido)(cierra)`; el patrón debe aparecer 1 vez."""
    ms = list(re.finditer(patron, s, re.S))
    if len(ms) != 1:
        raise Falla('ANCLAJE: %s aparece %d veces (se esperaba 1)' % (que, len(ms)))
    m = ms[0]
    return s[:m.start(2)] + nuevo + s[m.end(2):]


# ------------------------------------------------------------------ partes de la página
def head(s, c, camino):
    h = c['head']
    fin_head = s.find('<body')
    cab, cuerpo = s[:fin_head], s[fin_head:]
    cab = interno(cab, r'(<title>)(.*?)(</title>)', htmllib.escape(h['title'], quote=False), 'el <title>')
    m = list(re.finditer(r'<meta name="description" content="[^"]*">', cab))
    if len(m) != 1:
        raise Falla('ANCLAJE: <meta name="description"> aparece %d veces' % len(m))
    m = m[0]
    if re.search(r'property="og:|name="robots"|rel="canonical"', cab):
        raise Falla('index.html ya trae og/robots/canonical: revisar head() antes de duplicarlos')
    nuevo = ('<meta name="description" content="%s">' % attr(h['description']) +
             '<meta property="og:title" content="%s">' % attr(h['og_title']) +
             '<meta property="og:description" content="%s">' % attr(h['og_description']) +
             '<meta name="robots" content="%s">' % attr(h['robots']) +
             '<link rel="canonical" href="%s">' % attr(h['canonical']))
    cab = cab[:m.start()] + nuevo + cab[m.end():]
    s = cab + cuerpo
    # MARCA DE CAMINO (27/11): el sck de Hotmart empieza con el camino, para saber de qué página salió cada venta
    viejo = 'var p=[origen,saved.utm_campaign||"",saved.utm_content||""]'
    if s.count(viejo) != 1:
        raise Falla('ANCLAJE: armado del sck en el script de seguimiento (%d)' % s.count(viejo))
    return s.replace(viejo, 'var p=["c-%s",origen,saved.utm_campaign||"",saved.utm_content||""]' % camino)


def filas_js(items):
    return '[' + ','.join('{src:%s,alt:%s%s}' % (json.dumps(i['src'], ensure_ascii=False),
                                               json.dumps(i['alt'], ensure_ascii=False),
                                               ',c:1' if i.get('c') else '') for i in items) + ']'


def portada(x, c):
    p = c['portada']
    x = interno(x, r'(<span class="eyebrow muted nov-eye-largo[^"]*">)(.*?)(</span>)', p['eyebrow'], 'la línea de arriba de la portada')
    x = interno(x, r'(<h1 class="[^"]*nov-h1[^"]*">)(.*?)(</h1>)', p['h1'], 'el titular <h1> de la portada')
    x = interno(x, r'(<p class="nov-bajada[^"]*">)(.*?)(</p>)', p['bajada'], 'la bajada de la portada')
    if p.get('filas'):
        for k in ('A', 'B'):
            x = interno(x, r'(var FILA_%s=)(\[\{.*?\}\])(;)' % k, filas_js(p['filas'][k]), 'el arreglo FILA_%s de la portada' % k)
    return x


def que_es(x, c):
    q = c['que_es']
    def tarjetas(ul):
        lis = re.findall(r'<li class="nov-vidrio"><b>.*?</b><p>.*?</p></li>', ul, re.S)
        if not lis or ''.join(lis) != ul:
            raise Falla('ANCLAJE: las tarjetas de «Lo que cambia para ti» cambiaron de forma en index.html')
        return ''.join('<li class="nov-vidrio"><b>%s</b><p>%s</p></li>' % (t['titulo'], t['texto']) for t in q['cambia'])
    m = list(re.finditer(r'(<ul class="nov-qe-gana">)(.*?)(</ul>)', x, re.S))
    if len(m) != 1:
        raise Falla('ANCLAJE: <ul class="nov-qe-gana"> aparece %d veces' % len(m))
    x = x[:m[0].start(2)] + tarjetas(m[0].group(2)) + x[m[0].end(2):]
    if q.get('para_quien'):
        x = interno(x, r'(<ul class="nov-qe-para">)(.*?)(</ul>)', ''.join('<li>%s</li>' % i for i in q['para_quien']), 'los chips «Para quién» de Qué es')
    return x


def dolor(x, c):
    d = c['dolor']
    x = interno(x, r'(<h2 class="nov-dolor-t">)(.*?)(</h2>)', d['titulo'], 'el titular del dolor')
    x = interno(x, r'(<ul class="nov-dolor">)(.*?)(</ul>)', ''.join('<li>%s</li>' % i for i in d['items']), 'la lista del dolor')
    return interno(x, r'(<div class="truth">)(.*?)(</div>)', d['verdad'], 'la verdad del dolor')


def ia_no_sabe(x, c, avisos):
    d = c['ia_no_sabe']
    m = list(re.finditer(r'<div class="nov-prosa nov-merge-txt[^"]*">(.*?)</div>', x, re.S))
    if len(m) != 1:
        raise Falla('ANCLAJE: el texto de «La IA no lo sabe todo» aparece %d veces' % len(m))
    a, b = m[0].start(1), m[0].end(1)
    prosa = x[a:b]
    ps = list(re.finditer(r'(<p>)(.*?)(</p>)', prosa, re.S))
    if not ps:
        raise Falla('ANCLAJE: no hay párrafos en «La IA no lo sabe todo»')
    ult = ps[-1]
    if not ult.group(2).startswith('Si ya sabes'):
        avisos.append('«La IA no lo sabe todo»: el último párrafo de index ya no empieza con «Si ya sabes»; revisar que el del público siga teniendo sentido')
    prosa = prosa[:ult.start(2)] + d['parrafo_perfil'] + prosa[ult.end(2):]
    x = x[:a] + prosa + x[b:]
    if d.get('versus'):
        botones = list(re.finditer(r'<button class="zoomable" data-full="([^"]+)\.webp" aria-label="([^"]*)">.*?</button>', x, re.S))
        if len(botones) != 2:
            raise Falla('ANCLAJE: se esperaban 2 imágenes (feo y premium) en «La IA no lo sabe todo», hay %d' % len(botones))
        for m, clave in reversed(list(zip(botones, ['feo', 'premium']))):
            v = d['versus'][clave]
            blq = m.group(0).replace(m.group(1), v['base'])
            blq = blq.replace('aria-label="%s"' % m.group(2), 'aria-label="%s"' % attr(v['aria']), 1)
            blq = re.sub(r'alt="[^"]*"', 'alt="%s"' % attr(v['alt']).replace('\\', '\\\\'), blq, count=1)
            x = x[:m.start()] + blq + x[m.end():]
    return x


def avanzado(x, c):
    return interno(x, r'(<p class="nov-baj">)(.*?)(</p>)', c['avanzado']['bajada'], 'la bajada de «Avanzado»')


def para_quien(x, c):
    t = c['para_quien'].get('titulo')
    return interno(x, r'(<h2>)(.*?)(</h2>)', t, 'el titular de «Para quién»') if t else x


def preguntas(x, c):
    p = c['preguntas']
    for q in p.get('quitar_de_index', []):
        ds = [m for m in re.finditer(r'<details\b[^>]*>.*?</details>', x, re.S)
              if texto(re.search(r'<summary\b[^>]*>(.*?)</summary>', m.group(0), re.S).group(1)) == q]
        if len(ds) != 1:
            raise Falla('ANCLAJE: la pregunta «%s» aparece %d veces en index.html' % (q, len(ds)))
        x = x[:ds[0].start()] + x[ds[0].end():]
    if p.get('propias_arriba'):
        m = list(re.finditer(r'<div class="shell faq-wrap">\s*<h2>.*?</h2>\s*', x, re.S))
        if len(m) != 1:
            raise Falla('ANCLAJE: el titular de Preguntas frecuentes aparece %d veces' % len(m))
        x = x[:m[0].end()] + ''.join(p['propias_arriba']) + x[m[0].end():]
    return x


def cierre(x, c):
    d = c['cierre']
    x = interno(x, r'(<article class="nov-camino"><span class="n">01</span><p>)(.*?)(</p>)', d['camino_1'], 'el camino 01 del cierre')
    return interno(x, r'(<article class="nov-camino nov-camino-2"><span class="n">02</span><p>)(.*?)(</p>)', d['camino_2'], 'el camino 02 del cierre')


def armar(base, c, camino, avisos):
    s = head(base, c, camino)
    s = en_seccion(s, 'id="resultado"', lambda x: portada(x, c))
    s = en_seccion(s, 'id="que-es"', lambda x: que_es(x, c))
    s = en_seccion(s, 'class="pain"', lambda x: dolor(x, c))
    s = en_seccion(s, 'id="la-ia-no-lo-sabe-todo"', lambda x: ia_no_sabe(x, c, avisos))
    s = en_seccion(s, 'id="avanzado"', lambda x: avanzado(x, c))
    s = en_seccion(s, 'class="audience"', lambda x: para_quien(x, c))
    s = en_seccion(s, 'id="preguntas"', lambda x: preguntas(x, c))
    s = en_seccion(s, 'class="nov-sec nov-cierre"', lambda x: cierre(x, c))
    return s


# ------------------------------------------------------------------ controles
def scripts(s):
    return re.findall(r'<script\b.*?</script\s*>', s, re.S)


def controlar(base, s, c, camino):
    err = []
    # 1. misma lista de secciones
    if secciones(s) != secciones(base):
        err.append('1. la lista de secciones no es igual a la de index')
    # 2. cada <script> de index, tal cual (salvo las 2 diferencias permitidas, que también se comprueban)
    sp = scripts(s)
    norm = lambda t: re.sub(r'var FILA_([AB])=\[\{.*?\}\];', r'var FILA_\1=[…];', t.replace('var p=["c-%s",origen' % camino, 'var p=[origen'), flags=re.S)
    distintos = 0
    for t in scripts(base):
        if t in sp:
            continue
        if norm(t) in [norm(u) for u in sp]:
            distintos += 1
            continue
        err.append('2. falta o cambió un <script> de index: %s…' % t[:70].replace('\n', ' '))
    esperados = 2 if c['portada'].get('filas') else 1
    if distintos != esperados:
        err.append('2. se esperaban %d scripts con diferencia permitida (sck%s) y hay %d' % (esperados, ' + filas' if esperados == 2 else '', distintos))
    if len(sp) != len(scripts(base)):
        err.append('2. cantidad de <script>: index %d, página %d' % (len(scripts(base)), len(sp)))
    # 3. titular propio y sck por camino
    if c['portada']['h1'] not in s:
        err.append('3. no está el titular propio')
    if s.count('var p=["c-%s",origen' % camino) != 1:
        err.append('3. el sck no empieza con c-%s' % camino)
    # 4. nada viejo en el texto propio (el código oculto de index se controla aparte, en el navegador)
    propio = texto(json.dumps({k: v for k, v in c.items() if k != '_nota'}, ensure_ascii=False))
    for pat in PROHIBIDO:
        for m in re.finditer(pat, propio):
            err.append('4. el texto propio dice «%s»' % m.group(0))
    for pat in PROHIBIDO[:3]:
        if len(re.findall(pat, s)) > len(re.findall(pat, base)):
            err.append('4. «%s» aparece más veces que en index' % pat)
    return err


def main():
    probar = '--probar' in sys.argv
    base = leer(INDEX)
    salida, avisos, errores = {}, [], []
    for camino in CAMINOS:
        ruta_copy = os.path.join(AQUI, '_copy-%s.json' % camino)
        with open(ruta_copy, encoding='utf-8') as f:
            c = json.load(f)
        if c.get('camino') != camino:
            raise Falla('%s no es del camino %s' % (ruta_copy, camino))
        s = armar(base, c, camino, avisos)
        e = controlar(base, s, c, camino)
        errores += ['%s: %s' % (camino, x) for x in e]
        salida[camino] = s
        print('%-13s secciones %d · scripts %d · %d bytes · %s' % (
            camino, len(secciones(s)), len(scripts(s)), len(s.encode('utf-8')), 'controles OK' if not e else '%d FALLAS' % len(e)))
    for a in sorted(set(avisos)):
        print('AVISO:', a)
    if errores:
        print('\n'.join(errores))
        raise Falla('controles con fallas: no se escribió nada')
    if probar:
        print('--probar: no se escribió nada')
        return
    for camino, s in salida.items():
        escribir(os.path.join(AQUI, camino + '.html'), s)
    print('Escritas: ' + ', '.join(c + '.html' for c in salida))


if __name__ == '__main__':
    try:
        main()
    except Falla as e:
        print('FALLA:', e)
        sys.exit(1)
