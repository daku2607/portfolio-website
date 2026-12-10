import sys
sys.path.insert(0, '/home/user/work')
from variants2 import A as A2

A = dict(A2)
A["css"]=A2["css"].replace(".v1 ",".vA ")
A.update(file="version-a-faden.html", n="A", name="Faden", cfg=dict(rings=[.39,.69,.97], gap=14, offset=[-90,-45,-60], coreSub=[]))

B = dict(n="B", file="version-b-brief.html", name="Brief", body="top",
  fonts="family=Instrument+Serif:ital@0;1&family=Geist:wght@400;500;600",
  cfg=dict(rings=[.39,.69,.97], gap=16, offset=[-90,-45,-60], coreSub=[]),
  css="""/* VOICE klar, warm, wie ein gut geschriebener Brief an jemanden, den man kennenlernen will
   IDEA keine feste Spalte: oben eine schmale Leiste, in die das Porträt wandert; Abschnitte mit Überschrift links und Inhalt rechts wie ein Briefbogen
   PICTURE großes, ruhiges Porträt rechts im Einstieg, später klein in der Leiste
   COLOUR warmes Grau, Nachtblau als Tinte, ein Rostrot für alles Aktive
   TYPE Instrument Serif für Überschriften, Geist für Text und Struktur
   LAYOUT volle Breite, Überschriften links, Inhalte rechts; Projekte als Karten; Downloads schweben unten rechts */
:root{--bg:#f2f1ed;--paper:#fff;--ink:#17202e;--soft:#384151;--mute:#596171;--faint:#9aa0a9;--line:#dcdbd5;--acc:#9b4a26;--ph:#e5e4df;--r0:#17202e;--r1:#c79a82;--r2:#cfcdc6;--ringc:#d6d4cd;--serif:"Instrument Serif",Georgia,serif;--sans:"Geist",system-ui,sans-serif;--r:10px;--mask:none;--side:0px}
body.top{font-family:var(--sans);font-size:16.5px;line-height:1.62}
.top .h2{font:400 44px/1.05 var(--serif);letter-spacing:-.01em}
.top .h3{font:400 30px/1.1 var(--serif)}
.top .lede{font:400 19px/1.55 var(--sans);color:var(--soft)}
.top .hero h1{font:400 clamp(44px,5vw,72px)/1.02 var(--serif);letter-spacing:-.015em;max-width:13em}
.top .hin{grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:clamp(32px,6vw,96px)}
.top .hslot{order:2;width:100%;max-width:440px;margin:0;justify-self:end;aspect-ratio:4/5;border-radius:12px;overflow:hidden}
.top .hslot img{object-position:50% 30%}
.top .slot,.top .slot img{border-radius:12px}
.top .fly{border-radius:12px;object-position:50% 30%}
.top .hid{margin-top:28px;padding-top:18px}
.top .hact{justify-content:center;max-width:1240px}
.top .hero{min-height:min(820px,92svh)}
.top .page{grid-template-columns:minmax(0,1fr);max-width:1240px}
.top main{max-width:none;padding-top:0}
.top .side{display:none}
.top .mtabs{display:flex;position:sticky;top:0;z-index:20;height:64px;align-items:center;gap:28px;margin:0 calc(50% - 50vw);padding:0 max(calc(50vw - 620px + var(--pad)),var(--pad));background:var(--bg);border-bottom:1px solid var(--line);overflow-x:auto;scrollbar-width:none}
.top .mtabs::-webkit-scrollbar{display:none}
.top .mslot{flex:none;width:40px;height:40px;border-radius:8px;overflow:hidden;margin-right:4px}
.top .mtabs a{flex:none;display:flex;align-items:center;height:100%;font:500 14.5px/1 var(--sans);color:var(--mute);box-shadow:inset 0 -2px 0 transparent;transition:color .15s ease}
.top .mtabs a.on{color:var(--ink);box-shadow:inset 0 -2px 0 var(--acc)}
.top main>section{display:grid;grid-template-columns:260px minmax(0,1fr);column-gap:clamp(32px,5vw,80px);align-items:start}
.top main>section>*{grid-column:2}
.top main>section>.h2{grid-column:1;grid-row:1/span 30;position:sticky;top:96px}
.top main>section:first-of-type{margin-top:72px}
.top main>section.skills{display:block}
.top main>section.contact{display:block}
.top .lede:first-of-type,.top section>.h2+*{margin-top:0}
.top .about .lede{font:400 30px/1.25 var(--serif);color:var(--ink);max-width:24em}
.top .more p{font-size:17px}
.top .about .seek{background:var(--paper);border:0;border-radius:var(--r);padding:28px 32px 30px;box-shadow:0 0 0 1px var(--line)}
.top .fields li::before{background:var(--acc)}
.top .stage .h2{font-size:44px}
.top .bub{font-weight:500;border-width:1px}
.top .bub[data-ring="0"]{background:var(--ink);border-color:var(--ink);color:#fff}
.top .bub[data-ring="1"]{background:#fff;border-color:var(--r1)}
.top .bub[aria-expanded=true]{background:var(--acc);border-color:var(--acc);color:#fff}
.top .orbit :is(ellipse,rect)[data-r="0"]{stroke:var(--acc);stroke-opacity:.5}
.top .kgrid{border:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:1px solid var(--ink)}
.top .kc{display:block;border:0;border-right:1px solid var(--line);padding:18px 22px 6px 0;margin-right:22px}
.top .kc:last-child{border-right:0;margin-right:0}
.top .kc h3{font:400 26px/1.15 var(--serif);margin-bottom:12px;color:var(--acc)}
.top .kc ul{font:400 15.5px/1.55 var(--sans)}
.top .ways{grid-template-columns:repeat(2,minmax(0,1fr));gap:40px}
.top .way h3{font:400 28px/1.1 var(--serif);margin-bottom:10px}
.top .way ol>li{grid-template-columns:minmax(0,1fr);gap:2px;padding:14px 0}
.top .way ol>li:first-child{border-top:1px solid var(--ink)}
.top .way h4{font-size:16.5px}
.top .way p,.top .way ul{font-size:15.5px}
.top .work{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;border:0}
.top .work>li:first-child{grid-column:1/-1}
.top .row{grid-template-columns:minmax(0,1fr);gap:0;align-items:start;height:100%;padding:8px 8px 20px;border:0;border-radius:var(--r);background:var(--paper);box-shadow:0 0 0 1px var(--line);transition:box-shadow .2s ease,transform .2s var(--out)}
.top .row .th{border-radius:6px;aspect-ratio:16/10}
.top .row .tx{padding:14px 10px 0}
.top .row b{font:400 26px/1.1 var(--serif)}
.top .row .go{display:none}
.top .work>li:first-child .row{grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);align-items:center;padding:10px}
.top .work>li:first-child .row .tx{padding:10px 18px}
.top .work>li:first-child .row b{font-size:34px}
.top .work .mini{grid-column:1/-1;border:0;border-top:1px solid var(--line);padding-top:20px}
.top .docs{grid-template-columns:minmax(0,.8fr) minmax(0,1fr)}
.top .contact .cgrid{align-items:start}
.top .contact .h2{position:static}
.top .mbar{display:none}
.top .tcta{display:flex;gap:8px;margin-left:auto;padding-left:16px}
.top .tcta .dl{min-height:40px;padding:0 16px;font-size:14px;flex-direction:row;align-items:center;box-shadow:none}
.top .mbar .dl{min-height:44px;padding:6px 16px;font-size:14.5px;align-items:center;justify-content:center}
.top .mbar .dl small{display:none}
.top .mbar .ibtn{width:44px;justify-content:center;color:var(--ink)}
@media (hover:hover) and (pointer:fine){.top .row:hover{box-shadow:0 0 0 1px var(--ink),0 14px 34px rgba(23,32,46,.10);transform:translateY(-2px)}.top .mtabs a:hover{color:var(--ink)}}
@media (max-width:1100px){.top main>section{grid-template-columns:minmax(0,1fr)}.top main>section>.h2{grid-column:1;grid-row:auto;position:static;margin-bottom:18px}.top main>section>*{grid-column:1}}
@media (max-width:900px){
  .top .hin{grid-template-columns:minmax(0,1fr)}
  .top .hslot{order:0;justify-self:start;width:min(220px,58vw);max-width:none;margin:0}
  .top .hero h1{font-size:clamp(36px,9.4vw,48px)}
  .top .mtabs{height:var(--tabh);gap:18px;padding:0 var(--pad)}
  .top .mslot{width:36px;height:36px}
  .top .tcta{display:none}
  .top .mbar{left:0;right:0;bottom:0;border-radius:0;display:grid;grid-template-columns:1fr 1fr 44px;padding:8px max(4vw,12px) calc(8px + env(safe-area-inset-bottom));box-shadow:0 -1px 0 var(--line)}
  .top .h2,.top .stage .h2{font-size:36px}
  .top .about .lede{font-size:24px}
  .top .kgrid{grid-template-columns:minmax(0,1fr)}
  .top .kc{border-right:0;margin:0;border-bottom:1px solid var(--line);padding:16px 0}
  .top .ways,.top .work,.top .docs{grid-template-columns:minmax(0,1fr)}
  .top .work>li:first-child .row{grid-template-columns:minmax(0,1fr)}
  .top .work>li:first-child .row b{font-size:28px}
  .top .row{grid-template-columns:minmax(0,1fr)}
}
""")

VARIANTS = [A, B]
