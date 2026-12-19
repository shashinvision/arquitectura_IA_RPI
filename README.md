# Arquitectura de mis 2 agentes Hermes (Mac + Raspberry Pi)

![Diagrama de arquitectura](agentes-hermes-arquitectura.png)

Diagrama de la arquitectura que uso para mi canal: **dos agentes [Hermes Agent](https://hermes-agent.nousresearch.com/docs)** (Nous Research) —uno en un MacBook Pro y otro en una Raspberry Pi con CasaOS—, controlados los dos desde **Telegram**, comunicados entre sí por **SSH**, con la codificación delegada a **Pi.Dev** desde la terminal y todos los modelos pasando por **OpenRouter**.

## Qué muestra el diagrama

- **Control por Telegram** — Dos bots privados (uno por máquina) con los que hablas desde el celular. Cada bot entrega el mensaje al gateway de su respectivo agente.
- **Agente Hermes en el Mac** — Gateway como servicio de usuario (arranque automático), con memoria y skills persistentes propias, terminal real (bash, archivos, git, navegador), cron/webhooks, CLI de Hermes y Pi.Dev instalado para delegar tareas de código.
- **Agente Hermes en la Raspberry Pi** — Gateway como servicio systemd que arranca al boot (24/7), con memoria y skills propias, **Docker/CasaOS** para las apps y servicios alojados, **Cloudflare Tunnel** para exponer apps sin abrir puertos, servidor SSH restringido a la red local y Hermes CLI accesible por SSH desde el Mac.
- **Comunicación entre agentes** — SSH bidireccional con llave privada, solo en la misma red local y sin contraseñas.
- **CLI con IA** — El flujo de trabajo en la terminal: `1` Hermes CLI/TUI → `2` Pi.Dev (`pi -p`, delega la tarea de código) → `3` git (diff y commits revisables) → `4` tú revisas y apruebas.
- **OpenRouter** — Un solo proveedor y un mismo modelo (`deepseek-v4.1-flash`) para Hermes Mac, Hermes Pi y Pi.Dev; cambias de modelo en un solo lugar y los tres lo usan.

## Archivos

| Archivo | Descripción |
|---|---|
| `agentes-hermes-arquitectura.png` | Diagrama final en PNG, **1920×1080**, fondo oscuro. Listo para el video. |
| `agentes-hermes-arquitectura.svg` | Misma versión en vectorial (iconos embebidos). |
| `agentes-hermes-arquitectura.drawio` | Fuente editable. Se abre y edita con [draw.io](https://app.diagrams.net/) (los iconos van embebidos, no requiere archivos externos). |
| `tools/build_diagram.py` | Script en Python que genera el `.drawio` (layout, textos, colores e iconos). |
| `tools/icons/` | Iconos SVG usados por el script (ver **Créditos**). |
| `caratula-youtube.png` | Miniatura del video, 1280×720. |
| `tools/caratula-youtube.html` | Fuente HTML de la miniatura (se renderiza a 1280×720 en el navegador). |

## Cómo editarlo

1. Abre `agentes-hermes-arquitectura.drawio` en draw.io (web o escritorio), haz los cambios y guarda.
2. Exporta de nuevo:

```bash
# PNG 1920x1080 (draw.io agrega un borde de ~4 px; recórtalo si lo necesitas exacto)
drawio --export --format png --scale 1 --border 0 \
  --output agentes-hermes-arquitectura.png agentes-hermes-arquitectura.drawio

# SVG
drawio --export --format svg --border 0 \
  --output agentes-hermes-arquitectura.svg agentes-hermes-arquitectura.drawio
```

En macOS el binario suele estar en `/Applications/draw.io.app/Contents/MacOS/draw.io`.

## Cómo regenerarlo desde cero

```bash
python3 tools/build_diagram.py
```

El script es determinista y sobrescribe `agentes-hermes-arquitectura.drawio` en la raíz del repo. Después exporta PNG/SVG como se indica arriba.

## Stack

| Pieza | Qué es |
|---|---|
| Hermes Agent v1.0.5 | Agente de IA de Nous Research con memoria, skills, cron, gateway de mensajería y CLI. |
| OpenRouter | Pasarela de modelos; aquí, `deepseek-v4.1-flash` para los dos Hermes y Pi.Dev. |
| Pi.Dev (`pi`) | Agente de codificación minimalista que Hermes invoca con `pi -p` para implementar en el repo. |
| Telegram | Canal de control de ambos agentes (un bot por máquina). |
| SSH con llave privada | Comunicación Mac ↔ Raspberry Pi solo en la red local. |
| Docker / CasaOS | Apps y servicios que aloja la Raspberry Pi. |
| Cloudflare Tunnel | Publica las apps de la Pi sin abrir puertos en el router. |

## Nota sobre datos

El diagrama y este README no publican datos de las máquinas: sin direcciones IP, hostnames, usuarios, rutas, tokens, claves ni nombres de bots. Las etiquetas son genéricas a propósito porque el material es para el canal de YouTube.

## Créditos de iconos

- Logos de marca (Telegram, Apple, Raspberry Pi, Docker, Cloudflare, OpenRouter): [Simple Icons](https://simpleicons.org/) (CC0 1.0). Las marcas y logotipos pertenecen a sus respectivos dueños.
- Iconos de interfaz: [Lucide](https://lucide.dev/) (licencia ISC), vía [Iconify](https://iconify.design/).
