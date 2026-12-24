"""Dibuja las animaciones de la página: python assets/dibujar.py. Sin pasos externos; GitHub las muestra como imágenes.
Pivotes en 0,0 de cada grupo: así giran igual en todos los navegadores. Con «reducir movimiento» quedan quietas y completas."""
from pathlib import Path
A=Path(__file__).resolve().parent; T=14
def k(nombre,*pasos): return f"@keyframes {nombre}{{"+"".join(f"{','.join(f'{100*s/T:.2f}%' for s in (t if isinstance(t,tuple) else (t,)))}{{{c}}}" for t,c in pasos)+"}"
def ver(n,desde,hasta): # visible entre dos segundos
    return k(n,((0,desde),"opacity:0"),((desde+.15,hasta),"opacity:1"),((min(hasta+.3,T-.01),T),"opacity:0"))
CARA='''<circle cx="-29" cy="-8" r="11" fill="#7a4a2b"/><circle cx="29" cy="-8" r="11" fill="#7a4a2b"/><circle cx="-29" cy="-8" r="6" fill="#e9b98a"/><circle cx="29" cy="-8" r="6" fill="#e9b98a"/>
<path d="M-4-36c-2-7 2-11 7-13-1 4 1 6 3 7 3-3 5-4 8-3-3 3-3 6-3 10z" fill="#7a4a2b"/><ellipse cy="-8" rx="30" ry="31" fill="#7a4a2b"/>
<path d="M0-21c-6-7-21-6-21 8 0 6 3 10 6 12-3 3-5 6-5 9 0 9 9 14 20 14s20-5 20-14c0-3-2-6-5-9 3-2 6-6 6-12 0-14-15-15-21-8z" fill="#e9b98a"/>
<circle cx="-10" cy="-10" r="5" fill="#fff"/><circle cx="10" cy="-10" r="5" fill="#fff"/><circle cx="-9" cy="-9" r="2.6" fill="#1d1410"/><circle cx="11" cy="-9" r="2.6" fill="#1d1410"/>
<circle cx="-3" cy="2" r="1.4" fill="#4a2a17"/><circle cx="3" cy="2" r="1.4" fill="#4a2a17"/>'''
BOCAS={"risa":'<path d="M-11 8q11 13 22 0z" fill="#4a2a17"/><path d="M-8 9h16" stroke="#fff" stroke-width="2.5"/>',"pillo":'<path d="M-9 10q10 8 19-3" fill="none" stroke="#4a2a17" stroke-width="2.6" stroke-linecap="round"/>'}
CEJAS='<path d="M-17-19l11 4M17-19l-11 4" stroke="#4a2a17" stroke-width="3" stroke-linecap="round"/>'
def mono(x,y,color,izq,der,boca="risa",cejas=True,clase="",extra="",espejo=False):
    """x,y: los pies. izq y der: dibujo de cada brazo, con el hombro en 0,0."""
    return f'''<g transform="translate({x} {y}){' scale(-1 1)' if espejo else ''}"><g class="{clase}">
<path d="M-17-34q-30 4-26-20 2-9 9-7" fill="none" stroke="#7a4a2b" stroke-width="6" stroke-linecap="round"/>
<path d="M-10-22v20M10-22v20" stroke="#7a4a2b" stroke-width="11" stroke-linecap="round"/><path d="M-15 0h9M7 0h9" stroke="#e9b98a" stroke-width="7" stroke-linecap="round"/>
<ellipse cy="-42" rx="20" ry="26" fill="#7a4a2b"/><path d="M-19-50q19 10 38 0l1 14q-20 9-40 0z" fill="{color}"/>
<g transform="translate(-16 -56)">{izq}</g><g transform="translate(0 -86)">{CARA}{CEJAS if cejas else ""}{BOCAS[boca]}{extra}</g><g transform="translate(16 -56)">{der}</g></g></g>'''
def brazo(x,y): return f'<path d="M0 0L{x} {y}" stroke="#7a4a2b" stroke-width="9" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="6" fill="#e9b98a"/>'
martillo='<g class="golpe">'+brazo(26,-14)+'<path d="M26-10V-52" stroke="#c98b4a" stroke-width="6" stroke-linecap="round"/><rect x="8" y="-66" width="40" height="19" rx="4" fill="#aab7c2"/><rect x="38" y="-66" width="10" height="19" rx="3" fill="#7f8d99"/></g>'
lanza='<g class="lanza">'+brazo(20,-20)+'</g>'
tijera='<g class="corta">'+brazo(26,-4)+'<g transform="translate(34 -5)"><g class="hoja1"><path d="M-6 0L20-3" stroke="#d6dee4" stroke-width="5" stroke-linecap="round"/><circle cx="-10" cy="4" r="5" fill="none" stroke="#e2574c" stroke-width="3.5"/></g><g class="hoja2"><path d="M-6 0L20 3" stroke="#aab7c2" stroke-width="5" stroke-linecap="round"/><circle cx="-10" cy="-4" r="5" fill="none" stroke="#e2574c" stroke-width="3.5"/></g></g></g>'
lupa='<g class="mira">'+brazo(24,-14)+'<path d="M26-16l10-12" stroke="#f5c451" stroke-width="7" stroke-linecap="round"/><circle cx="46" cy="-40" r="17" fill="#dff5ea" fill-opacity=".45" stroke="#f5c451" stroke-width="5"/></g>'
lista=brazo(-12,20)+'<g transform="translate(-30 8)"><rect width="26" height="34" rx="3" fill="#c98b4a"/><rect x="3" y="4" width="20" height="27" fill="#fff"/><path d="M6 11h13M6 17h13M6 23h9" stroke="#e2574c" stroke-width="2.4"/></g>'
def archivo(n,t): return f'<g class="tiro t{n}"><path d="M-12-15h16l8 8v22h-24z" fill="#fff7e0" stroke="#4a2a17" stroke-width="2"/><text y="8" text-anchor="middle" font-size="15" font-weight="700" fill="#e2574c">{t}</text></g>'
pasos=[("Copian tu programa en una jaula",0,2.3),("Lo golpean por todos lados",2.6,7.6),("Te muestran qué se rompió",7.9,10.2),("Arreglado, lo intentan otra vez",10.5,13.6)]
css="\n".join([
 "text{font-family:'Segoe UI',system-ui,-apple-system,sans-serif}",
 f".golpe{{animation:golpe {T}s infinite}}.lanza{{animation:lanza {T}s infinite}}.hoja1{{animation:h1 .5s infinite alternate}}.hoja2{{animation:h2 .5s infinite alternate}}.mira{{animation:mira 1.6s infinite alternate ease-in-out}}",
 "@keyframes golpe{"+"".join(f"{100*t/T:.2f}%{{transform:rotate({g}deg)}}" for t,g in [(0,-25)]+[x for i in range(6) for x in ((2.6+i*.85,-35),(2.95+i*.85,62),(3.1+i*.85,50))]+[(8,-15),(10.8,-15)]+[x for i in range(2) for x in ((11+i*.8,-35),(11.35+i*.8,62),(11.5+i*.8,50))]+[(13,-15),(14,-25)])+"}",
 "@keyframes lanza{"+"".join(f"{100*t/T:.2f}%{{transform:rotate({g}deg)}}" for t,g in [(0,0)]+[x for i in range(5) for x in ((2.6+i,30),(2.9+i,-50),(3.3+i,0))]+[(14,0)])+"}",
 "@keyframes h1{to{transform:rotate(-22deg)}}@keyframes h2{to{transform:rotate(22deg)}}@keyframes mira{to{transform:rotate(14deg)}}",
 f".app{{animation:tiembla {T}s infinite}}", "@keyframes tiembla{"+"".join(f"{100*t/T:.2f}%{{transform:translate({x}px,{y}px) rotate({r}deg)}}" for t,x,y,r in [(0,0,0,0)]+[z for i in range(6) for z in ((2.92+i*.85,0,0,0),(2.98+i*.85,9,2,1.2),(3.08+i*.85,-6,-1,-.9),(3.2+i*.85,3,0,.4),(3.34+i*.85,0,0,0))]+[z for i in range(2) for z in ((11.33+i*.8,0,0,0),(11.4+i*.8,3,0,0),(11.5+i*.8,0,0,0))]+[(14,0,0,0)])+"}",
 *[f".g{i}{{animation:g{i} {T}s infinite}}"+ver(f"g{i}",t,10.2) for i,t in enumerate((2.98,3.85,4.7,5.55,6.4))],
 *[f".t{i}{{animation:t{i} {T}s infinite linear}}"+k(f"t{i}",((0,2.85+i),"opacity:0;transform:translate(0,0) rotate(0)"),(2.9+i,"opacity:1;transform:translate(0,0) rotate(0)"),(3.15+i,"opacity:1;transform:translate(70px,-52px) rotate(150deg)"),(3.4+i,"opacity:1;transform:translate(140px,-60px) rotate(300deg)"),(3.65+i,"opacity:1;transform:translate(205px,-20px) rotate(430deg)"),((3.75+i,T),"opacity:0;transform:translate(215px,-14px) rotate(440deg)")) for i in range(5)],
 f".jefe{{animation:jefe {T}s infinite ease-in-out}}"+k("jefe",((0,7.5),"transform:translate(520px,0)"),((8.3,10.2),"transform:translate(0,0)"),((11,T),"transform:translate(520px,0)")),
 f".mal{{animation:mal {T}s infinite}}"+ver("mal",3,10.2)+f".bien{{animation:bien {T}s infinite}}"+k("bien",((0,3),"opacity:1"),((3.15,10.2),"opacity:0"),((10.5,T),"opacity:1")),
 f".sello{{animation:sello {T}s infinite}}"+k("sello",((0,12.5),"opacity:0;transform:rotate(-12deg) scale(2.4)"),((12.75,13.7),"opacity:1;transform:rotate(-12deg) scale(1)"),(T,"opacity:0;transform:rotate(-12deg) scale(1)")),
 f".salta{{animation:salta {T}s infinite}}"+k("salta",((0,12.7),"transform:translateY(0)"),(12.95,"transform:translateY(-20px)"),(13.2,"transform:translateY(0)"),(13.45,"transform:translateY(-16px)"),((13.7,T),"transform:translateY(0)")),
 f".cable{{animation:bien {T}s infinite}}.roto{{animation:mal {T}s infinite}}",
 f".reja{{animation:reja {T}s infinite}}"+k("reja",(0,"transform:translateY(-330px)"),((1.4,13.6),"transform:translateY(0)"),(T,"transform:translateY(-330px)")),
 *[f".p{i}{{animation:p{i} {T}s infinite}}"+(k("p0",((0,b),"opacity:1"),((b+.25,T),"opacity:.0"),) if i==0 else ver(f"p{i}",a,b)) for i,(_,a,b) in enumerate(pasos)],
 "@media (prefers-reduced-motion:reduce){*{animation:none!important}.tiro,.sello,.p0,.p2,.p3,.bien,.cable{opacity:0}}"])
grietas=['M96 6l18 34-12 22 26 30','M250 30l-26 26 10 24-30 22','M170 186l-8-36 22-20-6-30','M14 120l40 8 14-18 34 12','M290 140l-38-6-16 16-28-10']
escena=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 400" role="img" aria-label="Los simios copian un programa en una jaula, lo golpean, muestran qué se rompió y vuelven a intentarlo cuando está arreglado">
<style>{css}</style>
<defs><clipPath id="c"><rect width="900" height="400" rx="22"/></clipPath></defs><g clip-path="url(#c)">
<rect width="900" height="400" fill="#12372a"/><path d="M0 60q90-50 180-10t190-14 200 12 180-14 150 22V0H0z" fill="#0d2a20"/><rect y="326" width="900" height="74" fill="#0d2a20"/><path d="M0 326h900" stroke="#1f5a45" stroke-width="3"/>
<g class="reja"><path d="M262 34h376M262 318h376" stroke="#6f8f83" stroke-width="7" stroke-linecap="round"/><path d="{''.join(f'M{x} 34v284' for x in range(272,640,44))}" stroke="#4d6d61" stroke-width="4"/></g>
<path class="cable" d="M608 262q60 60 150 62" fill="none" stroke="#f5c451" stroke-width="5"/><g class="roto"><path d="M608 262q24 34 62 48M700 318q30 6 58 6" fill="none" stroke="#f5c451" stroke-width="5"/><path d="M676 300l8-9M682 314l14-4M690 326l10 7" stroke="#ff8a5c" stroke-width="3.5" stroke-linecap="round"/></g>
<g transform="translate(296 88)"><g class="app"><rect width="308" height="196" rx="12" fill="#f7faf8" stroke="#071a13" stroke-width="4"/><path d="M2 14a12 12 0 0112-12h280a12 12 0 0112 12v18H2z" fill="#cfe3d9"/><circle cx="18" cy="17" r="5" fill="#e2574c"/><circle cx="35" cy="17" r="5" fill="#f5c451"/><circle cx="52" cy="17" r="5" fill="#3aa676"/><text x="154" y="22" text-anchor="middle" font-size="13" font-weight="600" fill="#12372a">Tu programa (copia)</text>
<rect x="18" y="48" width="122" height="12" rx="6" fill="#dbe7e1"/><rect x="18" y="70" width="94" height="12" rx="6" fill="#dbe7e1"/><path d="M20 176v-34h22v34zM50 176v-58h22v58zM80 176v-46h22v46zM110 176v-72h22v72z" fill="#9cc9b5"/>
<g class="bien"><circle cx="222" cy="112" r="38" fill="#3aa676"/><path d="M204 113l13 14 24-29" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>
<g class="mal"><circle cx="222" cy="112" r="38" fill="#e2574c"/><path d="M208 98l28 28M236 98l-28 28" stroke="#fff" stroke-width="8" stroke-linecap="round"/></g>
{''.join(f'<path class="g{i}" d="{d}" fill="none" stroke="#071a13" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>' for i,d in enumerate(grietas))}
<g transform="translate(154 118)"><g class="sello"><rect x="-86" y="-24" width="172" height="48" rx="8" fill="#f7faf8" stroke="#3aa676" stroke-width="5"/><text y="10" text-anchor="middle" font-size="27" font-weight="800" fill="#2c8a60">RESISTIÓ</text></g></g></g></g>
{mono(78,328,"#e2574c",brazo(-14,18),lanza,"pillo",clase="salta")}<g transform="translate(118 244)">{''.join(archivo(i,t) for i,t in enumerate(("?","∞","ñ","0","✕")))}</g>
{mono(232,328,"#f5c451",brazo(-14,18),martillo,clase="salta")}{mono(790,328,"#5aa9e6",brazo(-14,18),tijera,"pillo",clase="salta",espejo=True)}
<g class="jefe">{mono(640,332,"#3aa676",lista,lupa,"pillo",False,extra='<path d="M-20-36l4-14 10 8 6-12 6 12 10-8 4 14z" fill="#f5c451" stroke="#a87a12" stroke-width="1.5"/>',espejo=True)}</g>
{''.join(f'<g class="p{i}"><circle cx="{450-len(t)*5.1-20:.0f}" cy="365" r="15" fill="#f5c451"/><text x="{450-len(t)*5.1-20:.0f}" y="371" text-anchor="middle" font-size="17" font-weight="800" fill="#12372a">{i+1}</text><text x="{450-len(t)*5.1+4:.0f}" y="372" font-size="21" font-weight="600" fill="#eaf5ef">{t}</text></g>' for i,(t,_,_) in enumerate(pasos))}
</g></svg>'''
(A/"escena.svg").write_text(escena,encoding="utf-8",newline="\n")
L=[("&gt; /simios controlado 10%","#f5c451"),("Tope: 10 puntos de tu límite de 5 horas","#a9c9bb"),("Copia en la jaula, sin claves ni datos reales","#a9c9bb"),("Atacando… 10.182 casos","#eaf5ef"),("17 fallas: 4 críticas, 3 altas, 6 medias, 4 bajas","#ff8a7e"),("Informe listo en 13 minutos. Gastó 4 de 10 puntos","#7fd6ac"),("Tu código sigue intacto. ¿Qué arreglamos?","#eaf5ef")]
c="".join(f".l{i}{{animation:l{i} 12s infinite}}@keyframes l{i}{{0%,{6+i*9:.0f}%{{opacity:0}}{7+i*9:.0f}%,95%{{opacity:1}}100%{{opacity:0}}}}" for i in range(len(L)))
consola=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 330" role="img" aria-label="Resumen del primer ataque medido: 10.182 casos, 17 fallas, 13 minutos">
<style>text{{font-family:Consolas,'SF Mono',Menlo,monospace;font-size:20px}}{c}.cur{{animation:cur 1s steps(1) infinite}}@keyframes cur{{50%{{opacity:0}}}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="900" height="330" rx="16" fill="#0d1f18"/><path d="M0 16A16 16 0 0116 0h868a16 16 0 0116 16v26H0z" fill="#1b3a2e"/><circle cx="24" cy="21" r="7" fill="#e2574c"/><circle cx="46" cy="21" r="7" fill="#f5c451"/><circle cx="68" cy="21" r="7" fill="#3aa676"/>
{''.join(f'<text class="l{i}" x="30" y="{82+i*35}" fill="{col}">{t}</text>' for i,(t,col) in enumerate(L))}<rect class="cur" x="30" y="306" width="11" height="4" fill="#f5c451"/></svg>'''
(A/"consola.svg").write_text(consola,encoding="utf-8",newline="\n")

# ---- La tropa: cada uno con lo suyo
QUIETO="@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
LETRA="text{font-family:'Segoe UI',system-ui,-apple-system,sans-serif}"
def guardar(nombre,ancho,alto,etiqueta,css,cuerpo):
    (A/nombre).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" role="img" aria-label="{etiqueta}">\n<style>{LETRA}{css}{QUIETO}</style>\n<rect width="{ancho}" height="{alto}" rx="22" fill="#12372a"/>{cuerpo}</svg>',encoding="utf-8",newline="\n")
corona='<path d="M-20-36l4-14 10 8 6-12 6 12 10-8 4 14z" fill="#f5c451" stroke="#a87a12" stroke-width="1.5"/>'
peluca='<path d="M-34 8c-8-30-2-52 34-52s42 22 34 52c-8 3-12-2-11-9 2-18-5-28-23-28s-25 10-23 28c1 7-3 12-11 9z" fill="#eef1ee"/><path d="M-32-4h8M-33-14h8M32-4h-8M33-14h-8M-14-38q14-6 28 0" stroke="#b9c4be" stroke-width="2.5" stroke-linecap="round" fill="none"/>'
frasco='<g class="agita">'+brazo(24,-12)+'<path d="M20-20h9v-9l0-6h-9v6zM17-17h15l5 22a5 5 0 01-5 6H17a5 5 0 01-5-6z" transform="translate(0 -14)" fill="#b7e36a" stroke="#4a2a17" stroke-width="2"/><circle cx="21" cy="-20" r="2.6" fill="#4a2a17"/><circle cx="28" cy="-20" r="2.6" fill="#4a2a17"/><path d="M20-12h9" stroke="#4a2a17" stroke-width="2"/></g>'
raton='<g class="clic">'+brazo(24,2)+'<rect x="18" y="0" width="22" height="30" rx="11" fill="#fff" stroke="#4a2a17" stroke-width="2"/><path d="M29 0v12M18 12h22" stroke="#4a2a17" stroke-width="2"/></g><g class="chispa"><path d="M46-8l8-7M50 4h10M46 16l8 6" stroke="#f5c451" stroke-width="4" stroke-linecap="round"/></g>'
pesaA='<g class="pesa"><path d="M0 0L-10-34" stroke="#7a4a2b" stroke-width="9" stroke-linecap="round"/><path d="M32 0L42-34" stroke="#7a4a2b" stroke-width="9" stroke-linecap="round"/><path d="M-36-38H68" stroke="#aab7c2" stroke-width="6" stroke-linecap="round"/><path d="M-32-60v44M-42-52v28M64-60v44M74-52v28" stroke="#33434f" stroke-width="9" stroke-linecap="round"/></g>'
calcu=brazo(18,8)+'<g transform="translate(14 -8)"><rect width="30" height="40" rx="4" fill="#dfe8ee" stroke="#33434f" stroke-width="2"/><rect x="4" y="4" width="22" height="9" fill="#12372a"/>'+"".join(f'<rect class="tecla k{(f*3+c)%4}" x="{4+c*8}" y="{17+f*7}" width="6" height="5" rx="1" fill="#6f8f83"/>' for f in range(3) for c in range(3))+'</g>'
mazo='<g class="mazo">'+brazo(24,-14)+'<path d="M24-12L30-46" stroke="#8a5a2b" stroke-width="6" stroke-linecap="round"/><g transform="translate(31 -52) rotate(10)"><rect x="-19" y="-10" width="38" height="20" rx="4" fill="#a86b32"/><path d="M-12-10v20M12-10v20" stroke="#6d421b" stroke-width="3"/></g></g>'
mapa='<g class="mira">'+brazo(22,-6)+'<path d="M12-30l12 5 12-5 12 5v28l-12-5-12 5-12-5z" fill="#fff3d0" stroke="#4a2a17" stroke-width="2"/><path d="M18-16q8 6 14-2t10 4" fill="none" stroke="#e2574c" stroke-width="2.4" stroke-dasharray="4 3"/></g>'
vacio='<g/>'
TROPA=[("Explorador","Dibuja el mapa de lo atacable","#5aa9e6",lista,mapa,"risa",False,""),("Tramposo","Cuela datos imposibles","#e2574c",brazo(-14,18),frasco,"pillo",True,""),("Loco","Doble clic, cerrar, volver atrás","#f5c451",brazo(-14,18),raton,"risa",True,""),("Pesado","Lo aplasta con volumen","#c58cf0",pesaA,vacio,"pillo",True,""),
 ("Saboteador","Corta la red y bloquea archivos","#ff8a5c",brazo(-14,18),tijera,"pillo",True,""),("Auditor","Comprueba que los números calcen","#8fd3c1",brazo(-14,18),calcu,"risa",False,""),("Jefe","Repite cada falla y escribe","#3aa676",lista,lupa,"pillo",False,corona),("Juez","No atacó: revisa al Jefe","#33434f",brazo(-14,18),mazo,"pillo",True,peluca)]
css=(".mira{animation:mira 1.6s infinite alternate ease-in-out}@keyframes mira{to{transform:rotate(12deg)}}.agita{animation:ag .35s infinite alternate}@keyframes ag{from{transform:rotate(-7deg)}to{transform:rotate(9deg)}}"
 ".clic{animation:cl .45s infinite}@keyframes cl{0%,100%{transform:translateY(0)}40%{transform:translateY(5px)}}.chispa{animation:ch .45s infinite}@keyframes ch{0%,25%{opacity:0}40%,70%{opacity:1}100%{opacity:0}}.pesa{animation:pe 1.8s infinite ease-in-out}@keyframes pe{0%,100%{transform:translateY(16px)}50%{transform:translateY(-6px)}}"
 ".hoja1{animation:h1 .5s infinite alternate}.hoja2{animation:h2 .5s infinite alternate}@keyframes h1{to{transform:rotate(-22deg)}}@keyframes h2{to{transform:rotate(22deg)}}.mazo{animation:mz 1.5s infinite}@keyframes mz{0%,50%,100%{transform:rotate(-4deg)}62%{transform:rotate(48deg)}74%{transform:rotate(38deg)}}"
 +"".join(f".k{i}{{animation:te 1.2s {i*.3:.1f}s infinite}}" for i in range(4))+"@keyframes te{0%,100%{fill:#6f8f83}20%{fill:#f5c451}}"
 +"".join(f".b{i}{{animation:bo {1.4+i*.13:.2f}s {i*.11:.2f}s infinite ease-in-out}}" for i in range(8))+"@keyframes bo{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}")
cuerpo="".join(f'<ellipse cx="{112+i%4*225}" cy="{166+i//4*220}" rx="46" ry="7" fill="#0d2a20"/>{mono(112+i%4*225,164+i//4*220,c,iz,de,bo,ce,f"b{i}",ex)}<text x="{112+i%4*225}" y="{196+i//4*220}" text-anchor="middle" font-size="19" font-weight="700" fill="#f5c451">{n}</text><text x="{112+i%4*225}" y="{217+i//4*220}" text-anchor="middle" font-size="13.5" fill="#cfe3d9">{q}</text>' for i,(n,q,c,iz,de,bo,ce,ex) in enumerate(TROPA))
guardar("tropa.svg",900,458,"Los ocho simios: Explorador, Tramposo, Loco, Pesado, Saboteador, Auditor, Jefe y Juez, cada uno con su herramienta",css,cuerpo)

# ---- Los cruces: cada entrada contra cada patrón
ENTRADAS=["Formulario","Archivos","Base de datos","Botones","Lo que exporta"]
COLUMNAS=[(2,"a medias"),(5,"malo adentro"),(10,"apaga todo"),(16,"texto raro"),(17,"dos veces"),(18,"de fuera"),(25,"cuenta mala"),(26,"a la vista")]
# r resistió, f falló, s sellado, n no aplica
MATRIZ=["srrfrrnr","rfrnnrnr","frfnnrrs","nnrnfnnn","frnrrsrr"]
COLOR={"r":"#3aa676","f":"#e2574c","s":"#f5c451","n":"#1f5a45"}
DIBUJO={"r":'<path d="M-9 0l6 7 12-14" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',"f":'<path d="M-7-7L7 7M7-7L-7 7" stroke="#fff" stroke-width="5" stroke-linecap="round"/>',"s":'<circle r="8" fill="none" stroke="#12372a" stroke-width="3"/><path d="M-4 0l3 3 5-6" fill="none" stroke="#12372a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>',"n":'<path d="M-7 0H7" stroke="#6f8f83" stroke-width="4" stroke-linecap="round"/>'}
D=12
css=(f".c{{animation:ce {D}s infinite both}}@keyframes ce{{0%{{opacity:0;transform:scale(.2)}}2%{{opacity:1;transform:scale(1.25)}}3.5%,72%{{opacity:1;transform:scale(1)}}75%,100%{{opacity:0;transform:scale(1)}}}}"
 f".golpe{{animation:gp .8s infinite}}@keyframes gp{{0%,100%{{transform:rotate(-30deg)}}45%{{transform:rotate(55deg)}}60%{{transform:rotate(42deg)}}}}.salta{{animation:sa .8s infinite}}@keyframes sa{{0%,100%{{transform:translateY(0)}}25%{{transform:translateY(-7px)}}}}")
x0,y0,dx,dy=196,112,64,50
cuerpo=('<text x="36" y="44" font-size="22" font-weight="700" fill="#eaf5ef">Cada entrada contra cada patrón</text>'
 +"".join(f'<text x="{x0+c*dx}" y="74" text-anchor="middle" font-size="17" font-weight="800" fill="#f5c451">{n}</text><text x="{x0+c*dx}" y="88" text-anchor="middle" font-size="10.5" fill="#cfe3d9">{q}</text>' for c,(n,q) in enumerate(COLUMNAS))
 +"".join(f'<text x="36" y="{y0+f*dy+6}" font-size="16" fill="#eaf5ef">{e}</text>' for f,e in enumerate(ENTRADAS))
 +"".join(f'<rect x="{x0+c*dx-28}" y="{y0+f*dy-20}" width="56" height="40" rx="7" fill="#0d2a20"/><g transform="translate({x0+c*dx} {y0+f*dy})"><g class="c" style="animation-delay:{(f*8+c)*.15:.2f}s"><rect x="-28" y="-20" width="56" height="40" rx="7" fill="{COLOR[m]}"/>{DIBUJO[m]}</g></g>' for f,fila in enumerate(MATRIZ) for c,m in enumerate(fila))
 +f'<g transform="translate(36 372)">'+"".join(f'<g transform="translate({x} 0)"><rect width="30" height="22" rx="5" fill="{COLOR[k]}"/><g transform="translate(15 11) scale(.7)">{DIBUJO[k]}</g><text x="40" y="16" font-size="15" fill="#cfe3d9">{q}</text></g>' for x,k,q in ((0,"r","Resistió"),(128,"f","Falló"),(236,"s","Sellado: ya resistió antes"),(470,"n","No aplica")))+'</g>'
 +f'<ellipse cx="788" cy="322" rx="62" ry="8" fill="#0d2a20"/><g transform="translate(800 320) scale(1.25)">{mono(0,0,"#f5c451",brazo(-14,18),martillo,clase="salta",espejo=True)}</g>')
guardar("cruces.svg",900,416,"Una tabla se va llenando: cada entrada del programa se ataca con cada patrón y queda como resistió, falló, sellado o no aplica",css,cuerpo)

# ---- El Juez
D=13
def v(n,a,b): return f".{n}{{animation:{n} {D}s infinite}}@keyframes {n}{{0%,{100*a/D:.1f}%{{opacity:0}}{100*(a+.2)/D:.1f}%,{100*b/D:.1f}%{{opacity:1}}{min(100,100*(b+.3)/D):.1f}%,100%{{opacity:0}}}}"
def timbre(n,a,b): return f".{n}{{animation:{n} {D}s infinite}}@keyframes {n}{{0%,{100*a/D:.1f}%{{opacity:0;transform:rotate(-9deg) scale(2.2)}}{100*(a+.2)/D:.1f}%,{100*b/D:.1f}%{{opacity:1;transform:rotate(-9deg) scale(1)}}{min(100,100*(b+.3)/D):.1f}%,100%{{opacity:0;transform:rotate(-9deg) scale(1)}}}}"
golpes=[3,5.4,7.8,11.2]
css=("@keyframes mz{0%{transform:rotate(8deg)}"+"".join(f"{100*(g-.35)/D:.1f}%{{transform:rotate(-6deg)}}{100*g/D:.1f}%{{transform:rotate(52deg)}}{100*(g+.3)/D:.1f}%{{transform:rotate(40deg)}}{100*(g+.7)/D:.1f}%{{transform:rotate(8deg)}}" for g in golpes)+f"100%{{transform:rotate(8deg)}}}}.mazo{{animation:mz {D}s infinite}}"
 +timbre("s1",3,12.4)+timbre("s2",5.4,12.4)+timbre("s3",7.8,12.4)+timbre("s4",11.2,12.6)
 +f".vuelve{{animation:vu {D}s infinite ease-in-out}}@keyframes vu{{0%,{100*8.4/D:.1f}%{{transform:translate(0,0)}}{100*9.2/D:.1f}%,{100*10/D:.1f}%{{transform:translate(46px,0)}}{100*10.6/D:.1f}%,100%{{transform:translate(0,0)}}}}"
 +v("d1",0,2.6)+v("d2",2.9,8)+v("d3",8.3,10.7)+v("d4",11,12.6)+v("ok",10.4,12.4)
 +"@media (prefers-reduced-motion:reduce){.d1,.d2,.d3,.s3{opacity:0}}")
def sello(cl,x,y,txt,col,an): return f'<g transform="translate({x} {y})"><g class="{cl}"><rect x="{-an/2}" y="-17" width="{an}" height="34" rx="6" fill="#f7faf8" stroke="{col}" stroke-width="4"/><text y="7" text-anchor="middle" font-size="18" font-weight="800" fill="{col}">{txt}</text></g></g>'
def ficha(y,tit,sub,cl=""): return f'<g class="{cl}"><rect x="330" y="{y}" width="530" height="66" rx="10" fill="#f7faf8"/><text x="352" y="{y+29}" font-size="18" font-weight="700" fill="#12372a">{tit}</text><text x="352" y="{y+51}" font-size="14" fill="#4d6d61">{sub}</text>'
cuerpo=(f'<path d="M0 318h900" stroke="#1f5a45" stroke-width="3"/><g transform="translate(160 306) scale(1.75)">{mono(0,0,"#33434f",brazo(-14,18),mazo,"pillo",True,extra=peluca)}</g><path d="M60 262h210v58H60z" fill="#8a5a2b"/><path d="M48 250h234v16H48z" fill="#a86b32"/><path d="M80 278h170v26H80z" fill="none" stroke="#6d421b" stroke-width="3"/>'
 +ficha(34,"«Cerrar pierde lo escrito»","Falla alta: la repite con la ventana real")+sello("s1",766,67,"SE REPITE","#2c8a60",136)+'</g>'
 +ficha(122,"«Con el uso no crece»","Muestra que nadie eligió: hace 1.483 vueltas propias")+sello("s2",766,155,"RESISTE","#2c8a60",120)+'</g>'
 +ficha(210,"«Resiste 2.300 registros»","Todos eran del tipo fácil. Con otros, falla","vuelve")+sello("s3",766,243,"DEVUELTO","#c8453b",136).replace('<g class="s3">','<g class="s3">')+'</g>'
 +"".join(f'<text class="{c}" x="450" y="362" text-anchor="middle" font-size="20" font-weight="600" fill="#eaf5ef">{q}</text>' for c,q in (("d1","Recibe el informe. Él no participó en el ataque"),("d2","Repite lo grave y una muestra de lo que resistió"),("d3","Lo que no calza vuelve al Jefe para corregirlo"),("d4","Recién entonces hay veredicto"))))
guardar("juez.svg",900,392,"El simio Juez repite las fallas graves y una muestra de lo que resistió; lo que no coincide vuelve al Jefe",css,cuerpo)

# ---- Antes y después de arreglar
APPS=[("App que redacta documentos","8.860 casos, luego 9.273",714,2,"y ninguno afecta a la persona"),("App que respalda y restaura","3.045 casos las dos veces",642,0,"")]
D=9; ESC=.9
css=(f".a{{animation:a {D}s infinite cubic-bezier(.2,.8,.2,1)}}@keyframes a{{0%{{transform:scaleX(0)}}16%,95%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}.n{{animation:n {D}s infinite}}@keyframes n{{0%,12%{{opacity:0}}18%,95%{{opacity:1}}100%{{opacity:0}}}}.m{{animation:m {D}s infinite}}@keyframes m{{0%,58%{{opacity:0}}64%,95%{{opacity:1}}100%{{opacity:0}}}}"
 +"".join(f".b{i}{{animation:b{i} {D}s infinite cubic-bezier(.2,.8,.2,1)}}@keyframes b{i}{{0%,32%{{transform:scaleX(1);opacity:0}}35%{{transform:scaleX(1);opacity:1}}60%,95%{{transform:scaleX({max(d,1)/a:.4f});opacity:{1 if d else .0}}}100%{{transform:scaleX({max(d,1)/a:.4f});opacity:0}}}}" for i,(_,_,a,d,_) in enumerate(APPS))
 +"@media (prefers-reduced-motion:reduce){"+"".join(f".b{i}{{transform:scaleX({max(d,1)/a:.4f})}}" for i,(_,_,a,d,_) in enumerate(APPS))+"}")
cuerpo='<text x="36" y="44" font-size="22" font-weight="700" fill="#eaf5ef">Casos con falla: el mismo ataque, antes y después de arreglar</text>'
for i,(q,casos,a,d,nota) in enumerate(APPS):
    y=80+i*150
    cuerpo+=(f'<text x="36" y="{y}" font-size="17" font-weight="600" fill="#f5c451">{q}</text><text x="864" y="{y}" text-anchor="end" font-size="14" fill="#a9c9bb">{casos}</text>'
     f'<g transform="translate(108 {y+14})"><rect class="a" width="{a*ESC:.0f}" height="34" rx="4" fill="#e2574c"/></g><text x="36" y="{y+37}" font-size="15" fill="#cfe3d9">Antes</text><text class="n" x="{118+a*ESC:.0f}" y="{y+41}" font-size="26" font-weight="800" fill="#fff">{a}</text>'
     f'<g transform="translate(108 {y+58})"><rect class="b{i}" width="{a*ESC:.0f}" height="34" rx="4" fill="#3aa676"/></g><text x="36" y="{y+81}" font-size="15" fill="#cfe3d9">Después</text><text class="m" x="120" y="{y+85}" font-size="26" font-weight="800" fill="#fff">{d}</text>'+(f'<text class="m" x="146" y="{y+82}" font-size="15" fill="#a9c9bb">{nota}</text>' if nota else ""))
guardar("resultados.svg",900,362,"El mismo ataque antes y después de arreglar: de 714 casos con falla a 2 en una app, y de 642 a 0 en otra",css,cuerpo)

# ---- Las 9 áreas, con el ejemplo real de docs/
import sys
sys.path.insert(0,str(A.parent/"scripts"))
import evaluar, memoria
ejemplo=A.parent/"docs"/"ejemplo-evaluacion.json"
if ejemplo.is_file():
    e=evaluar.leer(ejemplo); filas=evaluar.estados(e); juez,_=evaluar.fallo(e)
    TONO={"Cumple":("#3aa676","#fff"),"Con reparos":("#f5c451","#12372a"),"No cumple":("#e2574c","#fff"),"Parcial":("#5aa9e6","#0d1f18"),"No evaluado":("#6f8f83","#fff"),"No aplica":("#6f8f83","#fff")}
    PREG=dict((f[0],f[2]) for f in memoria.filas(memoria.leer("evaluacion.md").split("## Resultado")[0])[1:])
    D=11
    css=f".t{{animation:t {D}s infinite both}}@keyframes t{{0%{{opacity:0;transform:scale(1.6)}}3%,78%{{opacity:1;transform:scale(1)}}81%,100%{{opacity:0;transform:scale(1)}}}}.v{{animation:v {D}s infinite}}@keyframes v{{0%,40%{{opacity:0}}44%,94%{{opacity:1}}97%,100%{{opacity:0}}}}"
    cuerpo='<text x="36" y="44" font-size="22" font-weight="700" fill="#eaf5ef">Un ataque real, evaluado en 9 áreas</text>'
    for i,x in enumerate(filas):
        X,Y=36+i%3*280,66+i//3*112; col,letra=TONO[x["estado"]]
        partes=PREG[x["area"]].split(); corte=next((k for k in range(len(partes),0,-1) if len(" ".join(partes[:k]))<=36),1)
        cuerpo+=(f'<rect x="{X}" y="{Y}" width="268" height="100" rx="12" fill="#0d2a20"/><text x="{X+16}" y="{Y+28}" font-size="17" font-weight="700" fill="#eaf5ef">{x["area"]}</text>'
          f'<text x="{X+16}" y="{Y+48}" font-size="12.5" fill="#a9c9bb">{" ".join(partes[:corte])}</text><text x="{X+16}" y="{Y+63}" font-size="12.5" fill="#a9c9bb">{" ".join(partes[corte:])}</text>'
          f'<g transform="translate({X+66} {Y+82})"><g class="t" style="animation-delay:{.4+i*.4:.1f}s"><rect x="-50" y="-12" width="100" height="24" rx="12" fill="{col}"/><text y="5" text-anchor="middle" font-size="13.5" font-weight="700" fill="{letra}">{x["estado"]}</text></g></g><text x="{X+252}" y="{Y+86}" text-anchor="end" font-size="12.5" fill="#a9c9bb">{x["mirados"]} de {x["aplican"]} patrones</text>')
    v=evaluar.veredicto(e,filas,juez).split(":")[0].split(".")[0].capitalize()
    cuerpo+=f'<g class="v"><text x="450" y="438" text-anchor="middle" font-size="20" font-weight="700" fill="#f5c451">{v} · Juez: {juez.lower()}</text></g>'
    guardar("areas.svg",900,464,"Las 9 áreas de un ataque real: "+", ".join(f'{x["area"]}, {x["estado"].lower()}' for x in filas),css,cuerpo)
