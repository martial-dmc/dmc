import re,pathlib,sys
from playwright.sync_api import sync_playwright
R=pathlib.Path("/home/claude/fiches")
FONT="".join(f'@font-face{{font-family:{fam};font-weight:{w};font-style:normal;src:url(file://{R}/fonts/{fam.lower()}-latin-{w}-normal.woff2) format("woff2")}}' for fam,ws in [("Inter",[400,500,600,700]),("Montserrat",[700,800])] for w in ws)
def page(n):
    p=(R/f"new/{n}.dc.html").read_text()
    hel=p[p.find("<helmet>")+8:p.find("</helmet>")]
    style="".join(re.findall(r"<style>(.*?)</style>",hel,re.S))
    body=p[p.find("</helmet>")+9:p.find("</x-dc>")]
    def img(m):
        f=next((R/"img").glob(m.group(1)+".*")); return f"file://{f}"
    body=re.sub(r"/_blob/([0-9a-f]+)",img,body); style=re.sub(r"/_blob/([0-9a-f]+)",img,style)
    return style,f'<div class="pg">{body}</div>'
def build(name,parts,title):
    ss,bb=zip(*[page(x) for x in parts])
    html=f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{title}</title><style>{FONT}@page{{size:794px 1123px;margin:0}}html,body{{margin:0}}*{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}.pg{{width:794px;height:1123px;overflow:hidden;page-break-after:always;position:relative}}{ss[0]}</style></head><body>{"".join(bb)}</body></html>'
    f=R/f"out/{name}.html"; f.write_text(html); return f
jobs=[("Fiche-formation-Fast-PMP",["V2-Recto","V2-Verso"],"Fiche formation Fast PMP — DM Consulting"),("Fiche-formation-Fast-PMP-Integral",["Integral-Recto","Integral-Verso"],"Fiche formation Fast PMP Intégral — DM Consulting")]
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for name,parts,title in jobs:
        f=build(name,parts,title)
        pg=b.new_page(viewport={"width":794,"height":1123}); pg.goto(f"file://{f}"); pg.wait_for_timeout(400)
        over=pg.evaluate("[...document.querySelectorAll('.pg')].map(e=>[e.scrollHeight,e.firstElementChild?e.firstElementChild.getBoundingClientRect().height:0])")
        fonts=pg.evaluate("[...document.fonts].filter(f=>f.status=='loaded').length")
        print(name,"hauteurs",over,"fonts",fonts)
        pg.pdf(path=str(R/f"out/{name}.pdf"),width="794px",height="1123px",print_background=True)
        for i in range(len(parts)):
            pg.screenshot(path=str(R/f"out/{name}-{i+1}.png"),clip={"x":0,"y":1123*i,"width":794,"height":1123},full_page=True)
        pg.close()
    b.close()
