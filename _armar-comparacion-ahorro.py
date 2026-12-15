# Martino 15/12: vuelve la comparación de precios con barras (agencia, sesión de fotos, diseñador, el método)
# en la sección «El método completo · Todo para empezar hoy», arriba, antes de la caja con la tarjeta del precio,
# con cuánto ahorra y cuánto sale cada anuncio. Y el aviso de pago queda solo con «Los métodos disponibles cambian según tu país.»
import sys
PAGINAS=['index.html','agencias.html','tiendas.html','dropshipping.html']
BLOQUE='''<div class="mv-ahorro" id="mvAhorro">
  <p class="mv-ahorro-t">Hagamos la cuenta. Hacer <b>50 anuncios de este nivel</b> por fuera te cuesta:</p>
  <div class="mv-barras">
    <div class="mv-barra" style="--v:1"><div class="mv-barra-txt"><span>Una agencia con producción</span><em>fotógrafo, modelos, locación y dirección de arte</em></div><b data-n="5000" data-mas="1">USD 5.000+</b><i></i></div>
    <div class="mv-barra" style="--v:.4"><div class="mv-barra-txt"><span>Una sesión de fotos profesional</span><em>estudio, modelo y retoque</em></div><b data-n="2000" data-mas="1">USD 2.000+</b><i></i></div>
    <div class="mv-barra" style="--v:.3"><div class="mv-barra-txt"><span>Un diseñador freelance</span><em>cobra unos USD 30 por anuncio</em></div><b data-n="1500">USD 1.500</b><i></i></div>
    <div class="mv-barra mv-barra-tu" style="--v:.035"><div class="mv-barra-txt"><span><span class="mv-marca mv-marca-serif">Método Prompt Ads</span></span><em>un solo pago, y es tuyo</em></div><b data-n="67" data-ahorro-p>USD 67</b><i></i></div>
  </div>
  <p class="mv-ahorro-gana">Ahorras más de USD 4.900 frente a una agencia.<span>Son USD <span data-ahorro-xa>1,34</span> por anuncio en tus primeros 50, y no se termina ahí: creas todos los que quieras y el método no se vuelve a pagar.</span></p>
  <p class="mv-ahorro-cierre">La agencia, la sesión y el diseñador <b>se vuelven a pagar cada vez que necesitas anuncios nuevos.</b> El método lo pagas una vez y es tuyo.</p>
  <small class="mv-ahorro-nota">Valores de referencia del mercado. Puedes empezar gratis con Gemini; para aprovecharlo al máximo, te recomendamos un plan de pago de ChatGPT o Gemini.</small>
</div>
<style id="mv-ahorro-gana">.mv-ahorro-arriba{max-width:680px;margin:0 auto clamp(26px,4vw,44px)}.mv-ahorro-arriba .mv-ahorro{margin:0}.offer-copy .mv-ahorro{margin:22px 0 6px}.mv-ahorro-gana{margin:18px 0 0;padding:14px 16px;border-radius:14px;background:rgba(20,122,60,.08);border:1px solid rgba(20,122,60,.22);color:#147A3C;font:700 clamp(16px,2vw,18px)/1.35 var(--sans)}.mv-ahorro-gana>span{display:block;margin-top:6px;font:500 14px/1.45 var(--sans);color:#1d3b28}.mv-ahorro-gana [data-ahorro-xa]{display:inline;margin:0;font-weight:700;color:#147A3C}.mv-barra-tu b,.mv-barra-tu .mv-barra-txt span{color:#147A3C}.mv-barra-tu i::after{background:linear-gradient(90deg,#1FAE5B,#147A3C)}</style>
<script>/* La barra del método y el precio por anuncio siguen al precio real de la página (57, 67 u 87). */
!function(){function p(){var o=window.ssOferta,v=o&&+o.precio;if(!v){var e=document.querySelector('.price-card [data-precio]');v=e&&parseFloat(e.textContent)}if(!v)return;var b=document.querySelector('[data-ahorro-p]');if(b){b.setAttribute('data-n',v);b.textContent='USD '+v}var x=document.querySelector('[data-ahorro-xa]');if(x)x.textContent=(v/50).toFixed(2).replace('.',',')}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',p);else p();addEventListener('load',p)}();</script>
'''
AVISO_VIEJO='<small>Los métodos disponibles cambian según tu país. Hotmart te cobra en tu moneda, con su tipo de cambio del día, y con los impuestos ya incluidos (en México se suma el IVA).</small>'
AVISO_NUEVO='<small>Los métodos disponibles cambian según tu país.</small>'
for f in PAGINAS:
    h=open(f,encoding='utf-8').read()
    if 'id="mvAhorro"' not in h:
        k=h.find('<div class="offer-box reveal">'); assert k>0, f
        h=h[:k]+'<div class="mv-ahorro-arriba">'+BLOQUE.rstrip('\n')+'</div> '+h[k:]
    n=h.count(AVISO_VIEJO); h=h.replace(AVISO_VIEJO,AVISO_NUEVO)
    open(f,'w',encoding='utf-8').write(h)
    print(f,'comparación',h.count('id="mvAhorro"'),'avisos cambiados',n,'IVA que queda',h.count('IVA'))
