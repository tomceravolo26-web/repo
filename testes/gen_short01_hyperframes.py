"""Gera index.html (HyperFrames) do Short 01 do café, a partir do timing real da narração.
Mesmo roteiro, mesma voz e mesmo mix do Short feito no motor cine, para comparar só o visual."""
import json, re
T = json.load(open("/home/claude/POR-TRAS-DE-TUDO/FACTORY/episodes/EP002-CAFE/03_AUDIO/short01/timing.json"))
S = {(s["para"], s["sent"]): s for s in T["sentences"]}
st = lambda p, s: S[(p, s)]["start"]
DUR = 43.24
SPELL = {"Nova Iórque": "Nova York", "dois mil setecentos e sessenta e nove reais": "2.769 reais", "dois mil e vinte e quatro": "2024",
         "dois mil e vinte e cinco": "2025", "quase cem por cento": "quase 100%"}
HOT = re.compile(r"(dobrou|recorde|bolsa|dólar|caf[ée]|100%|2\.769|Vietnã|campo|chuva|disparou)", re.I)

# ---------- legendas cinéticas: grupos de 3 palavras, tempo por caractere dentro de cada frase ----------
groups = []
for s in T["sentences"]:
    txt = s["text"]
    for a, b in SPELL.items(): txt = txt.replace(a, b)
    words = txt.split(); t0, t1 = s["start"], s["end"]
    tot = sum(len(w) + 1 for w in words); acc = t0; timed = []
    for w in words:
        d = (t1 - t0) * (len(w) + 1) / tot; timed.append((w, acc, acc + d)); acc += d
    for i in range(0, len(timed), 3): groups.append(timed[i:i + 3])
cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    gs, ge = g[0][1] - .05, g[-1][2] + .02
    if gi + 1 < len(groups): ge = min(ge, groups[gi + 1][0][1] - .06)
    spans = "".join(f'<span id="w{gi}_{k}" class="w{" hot" if HOT.search(w) else ""}">{w}</span> ' for k, (w, a, b) in enumerate(g))
    cap_html.append(f'<div id="cg{gi}" class="cg">{spans}</div>')
    cap_js.append(f'tl.set("#cg{gi}",{{opacity:1,visibility:"visible"}},{gs:.3f});tl.from("#cg{gi}",{{y:24,scale:.94,duration:.16,ease:"back.out(2)"}},{gs:.3f});')
    for k, (w, a, b) in enumerate(g):
        cap_js.append(f'tl.to("#w{gi}_{k}",{{color:"#F0A96F",scale:1.12,duration:.08}},{a:.3f});tl.to("#w{gi}_{k}",{{color:"#F3E7D3",scale:1,duration:.1}},{b:.3f});' if not HOT.search(w) else
                      f'tl.to("#w{gi}_{k}",{{scale:1.18,duration:.1,ease:"back.out(3)"}},{a:.3f});tl.to("#w{gi}_{k}",{{scale:1,duration:.12}},{b:.3f});')
    cap_js.append(f'tl.to("#cg{gi}",{{opacity:0,duration:.08}},{ge - .08:.3f});tl.set("#cg{gi}",{{opacity:0,visibility:"hidden"}},{ge:.3f});')

# ---------- cenas ----------
cuts = [0, st(0, 1), st(1, 0), st(2, 0), st(2, 1), st(3, 0), st(4, 0), st(5, 0), DUR]
names = ["a", "b", "c", "d", "e", "f", "g", "h"]
def clip(i, inner):
    return f'<div id="sc_{names[i]}" class="clip scene" data-start="{cuts[i]:.3f}" data-duration="{cuts[i+1]-cuts[i]:.3f}" data-track-index="1"><div class="inner" id="in_{names[i]}">{inner}</div></div>'
KR = '<img class="bg" src="assets/kraft.png">'
sc = []
sc.append(clip(0, KR + '''<img id="glowA" class="abs" src="assets/warm_glow.png" style="left:-60px;top:420px;width:760px">
<div id="hA1" class="title" style="top:330px;font-size:94px">O CAFÉ QUASE</div><div id="hA2" class="title terra" style="top:445px;font-size:150px">DOBROU</div>
<img id="pkA" class="abs" src="assets/package.png" style="left:130px;top:700px;width:330px">
<img id="tagA" class="abs" src="assets/price_tag.png" style="left:470px;top:790px;width:410px">
<div id="cA" class="num terra" style="left:520px;top:815px;width:350px;font-size:88px">+0%</div><div class="lab" style="left:470px;top:990px;width:410px">em 18 meses</div>'''))
sc.append(clip(1, KR + '''<img id="shB" class="abs" src="assets/ic_shelf.png" style="left:260px;top:380px;width:560px">
<svg class="abs" style="left:240px;top:360px" width="600" height="600"><path id="xB1" d="M60,60 L540,540" stroke="#C8643B" stroke-width="34" stroke-linecap="round" fill="none"/><path id="xB2" d="M540,60 L60,540" stroke="#C8643B" stroke-width="34" stroke-linecap="round" fill="none"/></svg>
<div id="tB" class="title" style="top:1010px;font-size:84px">NÃO É O MERCADO</div>'''))
sc.append(clip(2, KR + '''<img class="abs" src="assets/thermo.png" style="left:110px;top:330px;width:300px">
<div id="fillC" class="abs" style="left:238px;top:385px;width:44px;height:700px;background:#C8643B;border-radius:22px;transform-origin:50% 100%"></div>
<div id="cC" class="num terra" style="left:400px;top:480px;width:488px;font-size:126px">+0%</div>
<div id="lC1" class="lab" style="left:400px;top:660px;width:488px;font-size:46px">café moído</div>
<div id="lC2" class="chip" style="left:420px;top:760px;width:450px">jan/2024 → jun/2025</div>
<div id="lC3" class="lab small" style="left:400px;top:880px;width:488px">Fonte: IPCA/IBGE</div>'''))
sc.append(clip(3, '''<img id="skyD" class="abs" src="assets/sky_morning.png" style="left:-1100px;top:0;height:1300px">
<img id="farD" class="abs" src="assets/hills_far.png" style="left:-1100px;top:560px;height:900px">
<img id="midD" class="abs" src="assets/hills_mid.png" style="left:-1100px;top:780px;height:1000px">
<img id="frD" class="abs" src="assets/field_front.png" style="left:-1300px;top:1080px;height:1000px">
<div id="tD1" class="title" style="top:330px;font-size:92px">TUDO COMEÇOU</div><div id="tD2" class="title leaf" style="top:440px;font-size:130px">NO CAMPO</div>'''))
sc.append(clip(4, '''<div class="abs" style="left:0;top:0;width:1080px;height:1920px;background:#E9C892"></div><img id="crE" class="abs" src="assets/crack.png" style="left:-500px;top:900px;height:1100px">
<img id="sunE" class="abs" src="assets/sun_icon.png" style="left:330px;top:330px;width:420px">
<div id="chE1" class="chip dark" style="left:140px;top:880px;width:340px">Brasil</div><div id="chE2" class="chip" style="left:520px;top:880px;width:340px">Vietnã</div>
<div id="lE" class="lab" style="left:120px;top:1010px;width:768px;font-size:44px">os 2 maiores produtores</div>'''))
sc.append(clip(5, '''<div class="abs" style="left:0;top:0;width:1080px;height:1920px;background:#DCD6CC"></div>
<img id="bdF" class="abs" src="assets/board.png" style="left:90px;top:520px;width:900px">
<div id="chF" class="chip dark" style="left:170px;top:350px;width:640px">bolsa de Nova York</div>
<img id="usdF" class="abs" src="assets/coin_usd.png" style="left:610px;top:310px;width:260px">
<div id="tF" class="title leaf" style="top:330px;left:0;width:480px;text-align:left;font-size:96px">DÓLAR</div><div id="tF2" class="title leaf" style="top:430px;left:0;width:480px;text-align:left;font-size:96px">ALTO</div>'''))
sc.append(clip(6, KR + '''<img class="abs" src="assets/warm_glow.png" style="left:40px;top:260px;width:1000px">
<img id="skG" class="abs" src="assets/sack.png" style="left:300px;top:330px;width:480px">
<img id="tagG" class="abs" src="assets/price_tag.png" style="left:150px;top:900px;width:720px">
<div id="cG" class="num terra" style="left:230px;top:938px;width:620px;font-size:100px">R$ 0</div>
<div id="stG" class="stamp" style="left:210px;top:560px;width:600px">RECORDE</div>
<div class="lab small" style="left:120px;top:300px;width:768px">saca de 60 kg · fev/2025 · Cepea</div>'''))
sc.append(clip(7, KR + '''<div id="tH1" class="title" style="top:330px;font-size:86px">POR QUE DEMOROU</div><div id="tH2" class="title leaf" style="top:440px;font-size:100px">PRA BAIXAR?</div>
<svg class="abs" style="left:110px;top:560px" width="860" height="520"><path d="M30,20 L30,490 L840,490" stroke="#2B1A12" stroke-width="5" fill="none" opacity=".6"/>
<path id="upH" d="M60,470 L360,90" stroke="#C8643B" stroke-width="16" fill="none" stroke-linecap="round"/>
<path id="dnH" d="M360,90 h56 v42 h56 v42 h56 v42 h56 v42 h56 v42 h56 v42 h56 v42 h56" stroke="#6E8B4E" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div id="endH" class="abs" style="left:150px;top:310px;width:780px;height:270px;background:#2B1A12;border-radius:36px;opacity:0"><img src="assets/logo.png" style="width:640px;margin:10px 70px"></div>
<div id="chH" class="chip" style="left:190px;top:640px;width:700px;opacity:0">vídeo completo no canal</div>'''))

c = {i: cuts[i] for i in range(len(cuts))}
js = f'''
const cnt=(sel,to,t0,d,pre,suf,dec)=>{{const o={{v:0}};tl.to(o,{{v:to,duration:d,ease:"power2.out",onUpdate:()=>{{document.querySelector(sel).textContent=pre+o.v.toFixed(dec).replace(".",",").replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,".")+suf}}}},t0);}};
// A: gancho já visível no quadro 0
tl.fromTo("#in_a",{{scale:1.07}},{{scale:1,duration:2.6,ease:"power1.out"}},0);
tl.fromTo("#hA2",{{scale:1.25}},{{scale:1,duration:.35,ease:"back.out(3)"}},0);
tl.fromTo("#pkA",{{scale:.82}},{{scale:1.05,duration:2.4,ease:"power2.out"}},0);
cnt("#cA",99.5,0,2.4,"+","%",1);
// B
tl.from("#shB",{{scale:.6,opacity:0,duration:.25,ease:"back.out(2)"}},{c[1]:.3f});
tl.fromTo(["#xB1","#xB2"],{{strokeDasharray:700,strokeDashoffset:700}},{{strokeDashoffset:0,duration:.25,stagger:.15}},{c[1]+.35:.3f});
tl.from("#tB",{{y:60,opacity:0,duration:.25}},{c[1]+.6:.3f});
// C
tl.from("#in_c",{{x:1080,duration:.28,ease:"power3.out"}},{c[2]:.3f});
tl.fromTo("#fillC",{{scaleY:.02}},{{scaleY:1,duration:6.5,ease:"power1.inOut"}},{c[2]+.3:.3f});
cnt("#cC",99.5,{c[2]+.3:.3f},6.5,"+","%",1);
tl.from("#lC1",{{opacity:0,y:30,duration:.3}},{c[2]+.8:.3f}); tl.from("#lC2",{{scale:0,duration:.3,ease:"back.out(2)"}},{st(1,0)+3.2:.3f}); tl.from("#lC3",{{opacity:0,duration:.3}},{c[2]+1.4:.3f});
tl.to("#cC",{{scale:1.1,duration:.15,yoyo:true,repeat:1}},{c[2]+6.8:.3f});
// D: travelling com parallax
tl.to("#skyD",{{x:-150,duration:1.7,ease:"none"}},{c[3]:.3f}); tl.to("#farD",{{x:-260,duration:1.7,ease:"none"}},{c[3]:.3f});
tl.to("#midD",{{x:-420,duration:1.7,ease:"none"}},{c[3]:.3f}); tl.to("#frD",{{x:-640,duration:1.7,ease:"none"}},{c[3]:.3f});
tl.from("#tD1",{{y:-40,opacity:0,duration:.25}},{c[3]:.3f}); tl.from("#tD2",{{scale:1.4,opacity:0,duration:.3,ease:"back.out(2)"}},{c[3]+.2:.3f});
// E
tl.from("#in_e",{{opacity:0,duration:.06}},{c[4]:.3f}); tl.to("#sunE",{{rotation:60,duration:6.5,ease:"none"}},{c[4]:.3f});
tl.fromTo("#sunE",{{scale:.7}},{{scale:1.1,duration:1.2,ease:"power2.out"}},{c[4]:.3f}); tl.to("#crE",{{x:-160,duration:6.5,ease:"none"}},{c[4]:.3f});
tl.from("#chE1",{{scale:0,duration:.3,ease:"back.out(2.5)"}},{c[4]+2.9:.3f}); tl.from("#chE2",{{scale:0,duration:.3,ease:"back.out(2.5)"}},{c[4]+3.6:.3f});
tl.from("#lE",{{opacity:0,y:30,duration:.3}},{c[4]+4.3:.3f});
// F
tl.from("#bdF",{{y:700,duration:.5,ease:"power3.out"}},{c[5]:.3f}); tl.from("#chF",{{scale:0,duration:.3,ease:"back.out(2)"}},{c[5]+.4:.3f});
tl.to("#bdF",{{scale:1.06,duration:4.5,ease:"none"}},{c[5]+.5:.3f});
tl.to("#chF",{{opacity:0,duration:.15}},{st(3,1):.3f});
tl.fromTo("#usdF",{{scale:0}},{{scale:1.25,duration:.45,ease:"back.out(2.5)"}},{st(3,1):.3f}); tl.set("#usdF",{{opacity:0}},0); tl.set("#usdF",{{opacity:1}},{st(3,1):.3f});
tl.fromTo(["#tF","#tF2"],{{x:-500}},{{x:130,duration:.3,stagger:.08,ease:"power3.out"}},{st(3,1)+.1:.3f});
// G
tl.from("#skG",{{scale:.4,opacity:0,duration:.35,ease:"back.out(2)"}},{c[6]:.3f}); tl.from("#tagG",{{y:300,opacity:0,duration:.35}},{c[6]+.4:.3f});
cnt("#cG",2769.45,{c[6]+1.0:.3f},4.8,"R$ ","",2);
tl.fromTo("#stG",{{scale:3,opacity:0,rotation:-8}},{{scale:1,opacity:1,rotation:-8,duration:.22,ease:"power4.in"}},{st(4,1):.3f});
tl.fromTo("#in_g",{{x:0}},{{x:14,duration:.05,yoyo:true,repeat:5}},{st(4,1)+.22:.3f});
// H
tl.fromTo("#upH",{{strokeDasharray:600,strokeDashoffset:600}},{{strokeDashoffset:0,duration:.6,ease:"power2.in"}},{c[7]+.1:.3f});
tl.fromTo("#dnH",{{strokeDasharray:1000,strokeDashoffset:1000}},{{strokeDashoffset:0,duration:1.8,ease:"none"}},{c[7]+.7:.3f});
tl.from(["#tH1","#tH2"],{{y:50,opacity:0,duration:.25,stagger:.12}},{c[7]:.3f});
tl.to(["#tH1","#tH2"],{{opacity:0,duration:.2}},{st(5,1):.3f});
tl.to("#endH",{{opacity:1,duration:.3}},{st(5,1):.3f}); tl.from("#endH",{{scale:.8,duration:.4,ease:"back.out(2)"}},{st(5,1):.3f});
tl.to("#chH",{{opacity:1,duration:.3}},{st(5,1)+.3:.3f});
// legendas
{"".join(cap_js)}
'''
html = f'''<!doctype html>
<html lang="pt-BR" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:"Bitter";src:url("assets/fonts/Bitter.ttf");font-weight:100 900}}
@font-face{{font-family:"DM Sans";src:url("assets/fonts/DMSans.ttf");font-weight:100 1000}}
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;overflow:hidden;background:#F3E7D3}}
#root{{width:1080px;height:1920px;position:relative;font-family:"DM Sans"}}
.scene{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden}} .inner{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
.bg{{position:absolute;left:-1000px;top:0;height:1920px}} .abs{{position:absolute}}
.title{{position:absolute;left:120px;width:768px;text-align:center;font-family:"Bitter";font-weight:900;color:#2B1A12;line-height:1}}
.terra{{color:#B5552F}} .leaf{{color:#4E6B36}}
.num{{position:absolute;text-align:center;font-family:"Bitter";font-weight:900;line-height:1.3}}
.lab{{position:absolute;text-align:center;font-weight:700;font-size:40px;color:#8A5A3B}} .small{{font-size:30px}}
.chip{{position:absolute;height:96px;line-height:96px;border-radius:48px;background:#C8643B;color:#F3E7D3;text-align:center;font-weight:700;font-size:44px}} .chip.dark{{background:#2B1A12}}
.stamp{{position:absolute;height:150px;line-height:150px;border:10px solid #C8643B;border-radius:20px;color:#C8643B;text-align:center;font-family:"Bitter";font-weight:900;font-size:110px;background:rgba(243,231,211,.85)}}
.cg{{position:absolute;left:120px;top:1070px;width:768px;text-align:center;opacity:0;visibility:hidden;font-weight:800;font-size:68px;line-height:1.12;color:#F3E7D3;
 text-shadow:0 0 2px #2B1A12,0 4px 0 #2B1A12,4px 0 0 #2B1A12,-4px 0 0 #2B1A12,0 -4px 0 #2B1A12,3px 3px 0 #2B1A12,-3px 3px 0 #2B1A12,3px -3px 0 #2B1A12,-3px -3px 0 #2B1A12}}
.w{{display:inline-block}} .w.hot{{color:#F0A96F}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{"".join(sc)}
<div id="caps" class="clip" data-start="0" data-duration="{DUR}" data-track-index="2" data-track-kind="captions" style="position:absolute;left:0;top:0;width:1080px;height:1920px">{"".join(cap_html)}</div>
<audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{DUR}" data-track-index="3"></audio>
</div>
<script>const tl=gsap.timeline({{paused:true}});{js}
window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
open("/home/claude/hf/proj/cafe/index.html", "w").write(html)
print("ok", len(groups), "grupos de legenda")
