"""Generate original profile assets using only the Python standard library."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

themes = {
    "dark": dict(bg="#0D1625", surface="#132137", border="#2A3D55", text="#F0F5FA", muted="#A7B8CB", faint="#7890AB", cyan="#66DEE4", orange="#FFAD6B", grid="#25394E"),
    "light": dict(bg="#F4F8FB", surface="#FFFFFF", border="#CEDAE5", text="#14263A", muted="#405A70", faint="#61788D", cyan="#007D86", orange="#B95012", grid="#DCE6EF"),
}
langs = {
    "en": dict(role="Software Architecture  /  Technical Leadership", sub="IT Management  ·  Software Engineering  ·  Product Delivery", exp="YEARS IN TECH", infra="SERVERS MANAGED", peak="PEAK REQUESTS / SEC", city="LEÓN, MEXICO", motto="Design for reliability. Build for impact."),
    "es": dict(role="Arquitectura de software  /  Liderazgo técnico", sub="Gestión de TI  ·  Ingeniería de software  ·  Entrega de producto", exp="AÑOS EN TECNOLOGÍA", infra="SERVIDORES GESTIONADOS", peak="SOLICITUDES / S EN PICO", city="LEÓN, MÉXICO", motto="Diseñar para la confiabilidad. Construir con impacto."),
}
projects = [
    ("mini-crm", "Mini CRM", "Case study", "Caso de estudio", "Sales pipeline, automation and traceable software delivery.", "Pipeline de ventas, automatización y entrega trazable.", "Next.js / TypeScript / PostgreSQL / n8n", "crm"),
    ("specforge", "SpecForge", "Pre-alpha", "Pre-alfa", "Specification-driven engineering for human and AI collaboration.", "Ingeniería guiada por especificaciones para humanos e IA.", "Python / CLI / Specification-driven development", "spec"),
    ("pipelineforge", "PipelineForge", "v0.1", "v0.1", "Analyze CI/CD trade-offs, cost scenarios and delivery controls.", "Analiza CI/CD, escenarios de costos y controles de entrega.", "Python / GitHub Actions / CI/CD", "pipeline"),
    ("qr-studio", "QR Studio", "Portfolio", "Portafolio", "Design, export and locally verify static QR codes.", "Diseña, exporta y verifica códigos QR estáticos localmente.", "React / TypeScript / Vite / Web Workers", "qr"),
]

def txt(x,y,s,size,fill,weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{escape(s)}</text>'

def rect(x,y,w,h,fill,stroke="none",radius=12,sw=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def line(x1,y1,x2,y2,color,w=1.5,dash=""):
    ds=f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"{ds}/>'

def svg(w,h,title,content):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title>{content}</svg>\n'

def icon(kind,x,y,c):
    # custom simple line art, confined to a 42px square
    start=f'<g transform="translate({x} {y})" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
    paths={
       "crm":'<rect x="2" y="3" width="40" height="35" rx="5"/><path d="M2 13h40M15 17v17M29 17v17"/><path d="M6 18h5M6 23h5M19 18h6M19 27h6M33 18h5M33 23h5"/>',
       "spec":'<path d="M10 3h18l9 9v27H10zM28 3v10h9M16 21h15M16 27h11M16 33h15"/><path d="M4 10v31h27"/>',
       "pipeline":'<rect x="2" y="3" width="15" height="12" rx="3"/><rect x="27" y="16" width="15" height="12" rx="3"/><rect x="2" y="29" width="15" height="12" rx="3"/><path d="M17 9h8v13h2M17 35h8V22M7 9h5M32 22h5M7 35h5"/>',
       "qr":'<rect x="2" y="2" width="14" height="14" rx="2"/><rect x="28" y="2" width="14" height="14" rx="2"/><rect x="2" y="28" width="14" height="14" rx="2"/><path d="M7 7h4v4H7zM33 7h4v4h-4zM7 33h4v4H7zM21 3v8M21 20h6v6h-6v9m7-15h5v8h9M29 42v-7h7v7M42 34v8"/>'
    }
    return start+paths[kind]+"</g>"

def hero(theme, lang):
    t=themes[theme]; l=langs[lang]; a=[]
    a.append(rect(1,1,958,318,t["bg"],t["border"],20,2))
    a.append(rect(24,26,912,212,t["surface"],t["border"],13,1))
    # Right-hand engineering motif: connected components on a restrained grid
    a.append(rect(661,39,260,185,t["bg"],t["border"],11,1))
    for x in range(679,914,20): a.append(line(x,48,x,214,t["grid"],.8))
    for y in range(49,215,20): a.append(line(674,y,910,y,t["grid"],.8))
    a.append(f'<path d="M733 91 H786 Q793 91 793 98 V128 H854 M733 173 H786 Q793 173 793 166 V139 H854" fill="none" stroke="{t["cyan"]}" stroke-width="2.4" stroke-linejoin="round"/>')
    for x,y in [(733,91),(733,173),(854,128),(854,139)]:
        a.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{t["orange"]}"/>')
    for x,y,lab in [(682,65,"API"),(682,148,"DATA"),(855,105,"AI")]:
        a.append(rect(x,y,54,52,t["surface"],t["border"],8,1.4))
        a.append(txt(x+27,y+31,lab,14,t["text"],700,'text-anchor="middle"'))
    a.append(rect(767,110,53,49,t["cyan"],"none",8))
    a.append(txt(793.5,141,"SM",19,t["bg"],700,'text-anchor="middle"'))
    # Main title, role, specialty.
    a.append(rect(43,43,6,20,t["orange"],"none",3))
    a.append(txt(61,59,"SALVADORANDRADE  •  "+l["city"],14,t["muted"],700,'letter-spacing="1.2"'))
    a.append(txt(42,114,"Salvador Martínez",49,t["text"],700,'letter-spacing="-1.4"'))
    a.append(txt(42,166,"Andrade",49,t["text"],700,'letter-spacing="-1.4"'))
    a.append(txt(43,195,l["role"],22,t["cyan"],700))
    a.append(txt(43,220,l["sub"],16,t["muted"]))
    # career highlights, explicitly historical rather than live GitHub stats
    for i,(value,label) in enumerate([("14+",l["exp"]),("30+",l["infra"]),("180",l["peak"])]):
        x=46+i*307
        if i: a.append(line(x-15,254,x-15,301,t["border"],1.2))
        a.append(txt(x,284,value,29,t["text"],700))
        a.append(txt(x+76,265,label,11.7,t["muted"],700,'letter-spacing="0.4"'))
        a.append(line(x+76,279,x+101,279,t["orange"],2))
    return svg(960,320,f"Salvador Martínez Andrade — {l['role']}; 14+ {l['exp']}, 30+ {l['infra']}, 180 {l['peak']}",''.join(a))

def project(theme,lang,data):
    t=themes[theme]
    slug,title,en_tag,es_tag,en,es,stack,kind=data
    tag=en_tag if lang=="en" else es_tag
    desc=en if lang=="en" else es
    a=[rect(1,1,958,133,t["bg"],t["border"],14,2),rect(20,20,95,95,t["surface"],t["border"],11,1),icon(kind,46,46,t["cyan"])]
    a.append(txt(136,40,title,28,t["text"],700))
    a.append(txt(136,74,desc,19,t["muted"]))
    a.append(txt(136,104,stack,15,t["cyan"],700))
    tagw=max(90,len(tag)*8.3+27); tagx=935-tagw-35
    a.append(rect(tagx,20,tagw,28,t["surface"],t["border"],14,1))
    a.append(txt(tagx+tagw/2,39,tag,13,t["orange"],700,'text-anchor="middle"'))
    a.append(f'<path d="M914 86h19m-8-8 8 8-8 8" stroke="{t["cyan"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    return svg(960,135,f"{title} — {tag}. {desc} {stack}",''.join(a))

for theme in themes:
    for lang in langs:
        (ASSETS/f"hero-{lang}-{theme}.svg").write_text(hero(theme,lang),encoding="utf-8")
        for p in projects:
            (ASSETS/f"{p[0]}-{lang}-{theme}.svg").write_text(project(theme,lang,p),encoding="utf-8")
