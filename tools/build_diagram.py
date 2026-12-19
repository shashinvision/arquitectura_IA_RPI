#!/usr/bin/env python3
"""Genera el diagrama .drawio (1920x1080) de los 2 agentes Hermes, sin datos sensibles, con iconos embebidos."""
import os
import urllib.parse
from xml.sax.saxutils import escape

W, H = 1920, 1080
cells = []
_id = 0
ICONS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons")


def nid():
    global _id
    _id += 1
    return f"c{_id}"


def vertex(x, y, w, h, value, style):
    c = nid()
    cells.append(
        f'<mxCell id="{c}" value="{escape(value, {chr(34): "&quot;"})}" style="{style}" vertex="1" parent="1">'
        f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>'
    )
    return c


def text(x, y, w, h, value, size, color, bold=False, align="left", extra=""):
    style = (
        f"text;html=1;strokeColor=none;fillColor=none;align={align};verticalAlign=top;"
        f"whiteSpace=wrap;fontColor={color};fontSize={size};"
        + ("fontStyle=1;" if bold else "")
        + extra
    )
    return vertex(x, y, w, h, value, style)


def icon(x, y, size, name):
    """Inserta un SVG embebido como data URI (queda dentro del .drawio, sin dependencias)."""
    with open(os.path.join(ICONS, name), "r", encoding="utf-8") as f:
        svg = f.read().strip()
    enc = urllib.parse.quote(svg, safe="")
    style = f"shape=image;html=1;imageAspect=0;aspect=fixed;strokeColor=none;fillColor=none;image=data:image/svg+xml,{enc};"
    return vertex(x, y, size, size, "", style)


def edge(src, tgt, value, color, style_extra="", points=None, exit_=None, entry=None,
         label_color=None, font_size=14):
    c = nid()
    st = (
        "edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=block;endFill=1;"
        f"strokeWidth=2.5;strokeColor={color};fontColor={label_color or color};fontSize={font_size};"
        "fontStyle=1;labelBackgroundColor=#0b0f14;"
    )
    if exit_:
        st += f"exitX={exit_[0]};exitY={exit_[1]};exitDx=0;exitDy=0;"
    if entry:
        st += f"entryX={entry[0]};entryY={entry[1]};entryDx=0;entryDy=0;"
    st += style_extra
    geo = '<mxGeometry relative="1" as="geometry">'
    if points:
        geo += '<Array as="points">' + "".join(
            f'<mxPoint x="{px}" y="{py}"/>' for px, py in points
        ) + "</Array>"
    geo += "</mxGeometry>"
    cells.append(
        f'<mxCell id="{c}" value="{escape(value, {chr(34): "&quot;"})}" style="{st}" edge="1" parent="1" '
        f'source="{src}" target="{tgt}">{geo}</mxCell>'
    )
    return c


BG = "#0b0f14"
CARD = "#11161d"
TXT = "#e6edf3"
MUTED = "#8b949e"
MAC = "#4ea8ff"
PI = "#3fb950"
TG = "#2aabee"
PUR = "#a371f7"
ORA = "#ffa657"

# fondo
vertex(0, 0, W, H, "", f"rounded=0;html=1;fillColor={BG};strokeColor=none;locked=1;")

# titulo
text(70, 26, 1500, 46, "Arquitectura de mis 2 agentes Hermes", 36, TXT, bold=True)
text(70, 78, 1780, 26,
     "MacBook Pro + Raspberry Pi  ·  control por Telegram  ·  CLI con IA  ·  Pi.Dev  ·  todo vía OpenRouter",
     17, MUTED)

# ---------- Telegram ----------
tg = vertex(70, 130, 400, 118, "", f"rounded=1;arcSize=14;html=1;fillColor=#0f2a3a;strokeColor={TG};strokeWidth=2.5;")
text(94, 142, 300, 30, "Tú · Telegram", 22, TXT, bold=True)
text(94, 178, 300, 22, "2 bots privados · 1 por máquina", 14, "#9fc6e0")
text(94, 202, 300, 22, "controlas ambos desde el celular", 14, "#9fc6e0")
icon(406, 142, 46, "telegram.svg")

# ---------- tarjetas de agentes ----------
mac = vertex(70, 350, 700, 400, "", f"rounded=1;arcSize=7;html=1;fillColor={CARD};strokeColor={MAC};strokeWidth=2.5;")
text(100, 366, 600, 34, "MacBook Pro M3", 26, TXT, bold=True)
text(100, 404, 600, 22, "Agente Hermes principal · gateway launchd", 14, MUTED)
icon(700, 362, 46, "apple.svg")

pi = vertex(1150, 350, 700, 400, "", f"rounded=1;arcSize=7;html=1;fillColor={CARD};strokeColor={PI};strokeWidth=2.5;")
text(1180, 366, 600, 34, "Raspberry Pi · CasaOS", 26, TXT, bold=True)
text(1180, 404, 600, 22, "Agente Hermes 24/7 · Debian arm64", 14, MUTED)
icon(1780, 362, 46, "raspberrypi.svg")

CHIP = ("rounded=1;arcSize=16;html=1;fillColor=#1b2430;strokeColor=#2f3b4a;fontColor=#c9d1d9;"
        "fontSize=15;align=left;verticalAlign=middle;spacingLeft=60;spacingRight=8;")


def chip(x, y, title, sub, ic):
    vertex(x, y, 312, 72, f"<b>{title}</b><br><span style='color:#8b949e;font-size:13px'>{sub}</span>", CHIP)
    icon(x + 14, y + 18, 36, ic)


mac_chips = [
    ("Gateway Hermes", "servicio launchd · autoarranque", "lucide_bot.svg"),
    ("Memoria + Skills", "persistentes · propias del Mac", "lucide_brain.svg"),
    ("Terminal real", "bash · archivos · git · navegador", "lucide_square-terminal.svg"),
    ("Cron + webhooks", "tareas programadas", "lucide_clock.svg"),
    ("CLI de Hermes", "hermes en la terminal", "lucide_terminal.svg"),
    ("Pi.Dev (pi -p)", "Hermes delega coding aquí", "lucide_code.svg"),
]
xs = [94, 434]
ys = [456, 540, 624]
for i, (t, s, ic) in enumerate(mac_chips):
    chip(xs[i % 2], ys[i // 2], t, s, ic)

pi_chips = [
    ("Gateway Hermes", "systemd · arranque al boot", "lucide_bot.svg"),
    ("Memoria + Skills", "persistentes · propias de la Pi", "lucide_brain.svg"),
    ("Docker", "apps y servicios en contenedores", "docker.svg"),
    ("Cloudflare Tunnel", "expone apps sin abrir puertos", "cloudflare.svg"),
    ("SSH server", "solo desde la red local", "lucide_lock.svg"),
    ("Hermes CLI", "por SSH desde el Mac", "lucide_terminal.svg"),
]
xs2 = [1174, 1514]
for i, (t, s, ic) in enumerate(pi_chips):
    chip(xs2[i % 2], ys[i // 2], t, s, ic)

# ---------- flechas Telegram ----------
edge(tg, mac, "Bot Mac", TG, exit_=(0.5, 1), entry=(0.2, 0), font_size=14)
edge(tg, pi, "Bot Pi", TG, exit_=(1, 0.5), entry=(0.642, 0), points=[(1600, 189)])

# ---------- puente SSH ----------
edge(mac, pi, "ssh pi   (Mac → Pi)", PI, exit_=(1, 0.375), entry=(0, 0.375), font_size=14)
edge(pi, mac, "ssh mac   (Pi → Mac)", PI, exit_=(0, 0.675), entry=(1, 0.675), font_size=14)

vertex(790, 540, 340, 60, "", f"rounded=1;arcSize=50;html=1;fillColor=#0d2016;strokeColor={PI};strokeWidth=2;")
text(790, 548, 340, 22, "SSH con llave privada", 14, TXT, bold=True, align="center")
text(790, 572, 340, 20, "misma LAN · sin contraseñas", 13, "#7ee2a0", align="center")

# ---------- fila CLI con IA ----------
text(130, 776, 900, 24, "CLI CON IA  ·  la terminal, no una interfaz gráfica", 15, "#d2a8ff", bold=True, extra="letterSpacing=1;")

CLI = ("rounded=1;arcSize=18;html=1;fillColor=#1d1830;strokeColor=#5b3fa0;fontColor=#d2a8ff;"
       "fontSize=14;verticalAlign=middle;align=left;spacingLeft=54;spacingRight=8;")

cli_flow = [
    (440, 310, "1 · Hermes CLI / TUI", "pides una tarea de código", "lucide_terminal.svg"),
    (790, 330, "2 · Pi.Dev (pi -p)", "lee, edita y corre tests", "lucide_code.svg"),
    (1160, 310, "3 · git", "diff y commits revisables", "lucide_git-branch.svg"),
    (1490, 270, "4 · tú revisas", "apruebas y sigues", "lucide_circle-check.svg"),
]
ids_flow = []
for x, w, t, s, ic in cli_flow:
    cid = vertex(x, 812, w, 64,
                 f"<b>{t}</b><br><span style='color:#8b949e;font-size:13px'>{s}</span>", CLI)
    icon(x + 12, 828, 32, ic)
    ids_flow.append(cid)
for a, b in zip(ids_flow, ids_flow[1:]):
    edge(a, b, "", PUR, exit_=(1, 0.5), entry=(0, 0.5))

# ---------- banda OpenRouter ----------
ora = vertex(70, 920, 1780, 130, "", f"rounded=1;arcSize=14;html=1;fillColor=#1f1811;strokeColor={ORA};strokeWidth=2.5;")
text(100, 936, 900, 32, "OpenRouter · un solo proveedor para todo", 24, TXT, bold=True)
text(100, 976, 1650, 26,
     "Mismo modelo (deepseek-v4.1-flash) para Hermes Mac, Hermes Pi y Pi.Dev", 15, "#d9b48f")
text(100, 1016, 1650, 22, "cambias de modelo en un solo lugar y los tres lo usan", 14, MUTED)
icon(1782, 938, 46, "openrouter.svg")

# flechas a OpenRouter
edge(mac, ora, "HTTPS", ORA, exit_=(0.0429, 1), entry=(0.01685, 0), label_color=ORA, font_size=13)
edge(pi, ora, "HTTPS", ORA, exit_=(0.95, 1), entry=(0.9803, 0), label_color=ORA, font_size=13)
edge(ids_flow[1], ora, "", ORA, exit_=(0.5, 1), entry=(0.4972, 0), label_color=ORA, font_size=13)

xml = f'''<mxfile host="app.diagrams.net" agent="Hermes" version="24.0.0" type="device">
  <diagram id="hermes-arch" name="Arquitectura Hermes">
    <mxGraphModel dx="1200" dy="720" grid="0" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{W}" pageHeight="{H}" math="0" shadow="0">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        {chr(10).join(cells)}
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
'''

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "agentes-hermes-arquitectura.drawio")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(xml)
print("written", out, len(xml))
