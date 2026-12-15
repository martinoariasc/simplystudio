# Martino 15/12: las imágenes de las filas que se mueven solas en la portada se abren en grande al tocarlas.
S=('<script id="zoom-portada">/* 15/12 Martino: tocar una imagen de las filas de la portada la abre en grande (si arrastra, no abre) */'
 '!function(){var hf=document.getElementById("heroFilas")||(document.getElementById("flFilaA")||{}).parentNode,lb=document.getElementById("lightbox"),li=document.getElementById("lightboxImage");if(!hf||!lb||!li)return;'
 'var st=document.createElement("style");st.textContent=".fl-fila .fl-card{cursor:zoom-in}";document.head.appendChild(st);var x0=null,y0=null;'
 'hf.addEventListener("pointerdown",function(e){x0=e.clientX;y0=e.clientY},{passive:true});'
 'hf.addEventListener("click",function(e){var c=e.target.closest&&e.target.closest(".fl-card");if(!c)return;if(x0!==null&&(Math.abs(e.clientX-x0)>10||Math.abs(e.clientY-y0)>10))return;'
 'var im=c.querySelector("img");if(!im)return;var s=im.getAttribute("data-src")||im.currentSrc||im.src;if(!s||/^data:/.test(s))return;li.src=s;li.alt=im.alt||"";if(lb.showModal)lb.showModal();else lb.setAttribute("open","")})}();</script>')
for f in ['index.html','agencias.html','tiendas.html','dropshipping.html']:
    h=open(f,encoding='utf-8').read()
    if 'id="zoom-portada"' in h: print(f,'ya estaba'); continue
    i=h.rfind('</body>'); h=h[:i]+S+h[i:]; open(f,'w',encoding='utf-8').write(h)
    print(f,'ok', 'lightbox' in h, 'lightboxImage' in h)
