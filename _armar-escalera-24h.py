# Martino 15/12: escalera de precio. USD 67 por 24 h desde la primera visita -> una sola vez USD 57 por 24 h
# (automatico al volver, o reclamado en el pop-up; los anuncios de retargeting abren con ?pop=1) -> USD 87.
# El pop-up de 57 tambien sale a quien abrio el pago y volvio a la pagina.
import re
P=['index.html','agencias.html','tiendas.html','dropshipping.html']
R=[
 # precio: 24 h exactas
 ("P=67;OFF=OFF67;DIAS=5;FIN=fin(I,120)}", None),
]
VIEJO_ELSE="else{var K='ss_bv67_v1',I=leer(K);if(!I)I=t;try{localStorage.setItem(K,String(I))}catch(e){}try{document.cookie=K+'='+I+'; path=/; max-age=31536000; SameSite=Lax'}catch(e){}P=67;OFF=OFF67;DIAS=5;FIN=fin(I,120)}"
NUEVO_ELSE=("else{var K='ss_bv67_v1',I=leer(K);if(!I)I=t;function guardar(k,v){try{localStorage.setItem(k,String(v))}catch(e){}try{document.cookie=k+'='+v+'; path=/; max-age=31536000; SameSite=Lax'}catch(e){}}guardar(K,I);"
 "if(t<I+864e5){P=67;OFF=OFF67;DIAS=1;FIN=I+864e5}"
 "else if(!IP&&OK57){guardar('ss_pop57_v1',t);P=57;OFF=OFF57;DIAS=0;FIN=t+864e5;o.popup=1;o.ultima=1}"
 "else{FIN=0}}")
POP_VIEJO="document.addEventListener('mouseout',function(e){if(!e.relatedTarget&&e.clientY<=0)abrir()});"
POP_NUEVO=(POP_VIEJO+"addEventListener('pageshow',function(e){if(e.persisted){compro=false;setTimeout(abrir,1500)}});"
 "if(/hotmart\\./i.test(document.referrer||'')){desde=Date.now()+1500;setTimeout(abrir,1600)}if(PRE)setTimeout(abrir,1200);")
T=[
 ('Tienes 5 días desde tu primera visita. Después, el precio sube a USD <span data-p-reg>87</span>.','Tienes 24 horas desde tu primera visita.'),
 ('Pasados los 5 días, el precio sube a USD <span data-p-reg>87</span>.','Tu precio de bienvenida dura 24 horas desde tu primera visita.'),
 ('Es tu precio de bienvenida: dura 5 días desde la primera vez que entras. Después, el precio sube. Y el precio puede subir en cualquier momento.','Es tu precio de bienvenida: dura 24 horas desde la primera vez que entras. Y el precio puede subir en cualquier momento.'),
 ('dura 5 días desde tu primera visita','dura 24 horas desde tu primera visita'),
 ('Después de esos 5 días, el precio sube.','Después de esas 24 horas, ese precio termina.'),
]
# textos que escribe el script segun la fase
FRASE=('function frase(larga){return o.ultima?"Tu última oportunidad: USD "+P+" durante 24 horas. Después, vuelve a USD "+R+".":'
 'o.popup?"Precio especial: USD "+P+" durante 24 horas desde que lo reclamaste. Después, vuelve a USD "+R+".":'
 '"Precio de bienvenida: USD "+P+" durante 24 horas desde tu primera visita"+(larga?" a esta página.":".")}')
J=[
 ('q(\'p.nov-sube[data-fase="bv"]\').forEach(function(e){e.innerHTML="Precio especial: USD "+P+(o.popup?" durante 24 horas desde que lo reclamaste.":" durante "+(o.dias||5)+" días desde tu primera visita.")+" Después, vuelve a USD <span data-p-reg>"+R+"</span>."});',
  FRASE+'q(\'p.nov-sube[data-fase="bv"]\').forEach(function(e){e.textContent=frase()});'),
 ('if(p)p.textContent="Es un precio especial con reloj propio: tienes USD "+P+(o.popup?" durante 24 horas desde que lo reclamaste.":" durante "+(o.dias||5)+" días desde tu primera visita a esta página.")+" Después, vuelve a USD "+R+"."}});',
  'if(p)p.textContent=frase(1)}});'),
 ('q(\'.mv-cupo-pie\').forEach(function(e){e.textContent="Tu precio de USD "+P+(o.popup?" dura 24 horas desde que lo reclamaste.":" dura "+(o.dias||5)+" días desde tu primera visita.")+" Después, vuelve a USD "+R+"."});',
  'q(\'.mv-cupo-pie\').forEach(function(e){e.textContent=frase()});'),
]
for f in P:
    h=open(f,encoding='utf-8').read(); c={}
    c['precio']=h.count(VIEJO_ELSE); h=h.replace(VIEJO_ELSE,NUEVO_ELSE)
    if POP_NUEVO not in h: c['pop']=h.count(POP_VIEJO); h=h.replace(POP_VIEJO,POP_NUEVO)
    for a,b in T: c[a[:14]]=h.count(a); h=h.replace(a,b)
    for i,(a,b) in enumerate(J): c['js%d'%i]=h.count(a); h=h.replace(a,b)
    open(f,'w',encoding='utf-8').write(h)
    print(f,c,'| quedan «5 días»:',len(re.findall(r'5 días',re.sub(r'7 días','',h))))
