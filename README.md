<div align="center">

<img src=".github/assets/banner.svg" alt="SOLIS STUDIO — Interactive AI Automation Studio" width="100%" />

# SOLIS STUDIO · Interactive 3D WebGL Experience

**Human-centered interactive storytelling meets glassmorphic art direction.** — A buildless, self-contained 3D WebGL experience crafted with custom editorial imagery, frosted-glass UI choreography, and a high-concurrency Python HTTP/1.1 + gzip local server.

[![Launch Live Demo](https://img.shields.io/badge/%F0%9F%9A%80_LAUNCH_LIVE_DEMO-annorisfdez.github.io%2Fsolis--studio-5b3fd6?style=for-the-badge&logo=githubpages&logoColor=ffffff&labelColor=12152b)](https://annorisfdez.github.io/solis-studio/)
<br/>

[![WebGL + glTF](https://img.shields.io/badge/WebGL-19_glTF_3D_Scenes-5b3fd6?style=flat-square&logo=webgl&logoColor=ffffff)](#technical-architecture--project-structure)
[![CSS3 Art Direction](https://img.shields.io/badge/CSS3-Glassmorphism_%26_Aurora-c84b9e?style=flat-square&logo=css3&logoColor=ffffff)](#visual-system-typography--motion)
[![Performance](https://img.shields.io/badge/Images-91.7%25_Lighter-14b8a6?style=flat-square)](#performance--engineering-highlights)
[![HTTP/1.1 + Gzip](https://img.shields.io/badge/Server-Python_HTTP%2F1.1_%2B_Gzip-12152b?style=flat-square&logo=python&logoColor=ffffff)](#running-locally)
[![Dependencies](https://img.shields.io/badge/Build_Step-Zero-f07167?style=flat-square)](#running-locally)

[What is SOLIS STUDIO?](#what-is-solis-studio) · [Visual Walkthrough](#visual-page-walkthrough) · [3D Editorial Gallery](#original-3d-editorial-imagery-gallery) · [Design System](#visual-system-typography--motion) · [Performance](#performance--engineering-highlights) · [Run Locally](#running-locally)

<br />

<img src="docs/screenshots/solis-studio-demo.gif" alt="SOLIS STUDIO live interactive tour — 3D WebGL hero, frosted-glass intro stage, About overlay, personalization input, and interactive scenario" width="100%" />

</div>

---

## Table of Contents

- [What is SOLIS STUDIO?](#what-is-solis-studio)
- [Visual Page Walkthrough](#visual-page-walkthrough)
- [Original 3D Editorial Imagery Gallery](#original-3d-editorial-imagery-gallery)
- [Visual System, Typography & Motion](#visual-system-typography--motion)
- [Performance & Engineering Highlights](#performance--engineering-highlights)
- [Technical Architecture & Project Structure](#technical-architecture--project-structure)
- [Running Locally](#running-locally)

---

## What is SOLIS STUDIO?

**SOLIS STUDIO** is a standalone interactive 3D web experience exploring how small choices shape human conversations and modern AI-assisted customer experiences. Instead of static landing pages, visitors step directly into a viewport-locked WebGL studio with animated 3D characters, organic SVG speech choreography, layered ambient audio, and a bespoke glassmorphic visual layer ([`solis-polish.css`](site/brand/solis-polish.css)).

Everything runs locally with **zero external tracking, zero cookie banners, and zero build tooling**—just double-click [`Start.command`](Start.command) on macOS or run `python3 server.py` from any terminal.

### Key Highlights

- **Cinematic Studio Atmosphere & Glassmorphic UI (`solis-polish.css`):** Layers vivid WebGL color grading, ambient violet-coral aurora rim lighting, a frosted-glass **SOLIS STUDIO** header capsule, airy frosted-glass stage cards, obsidian-glass bottom pills, and gradient handwritten script accents without disturbing a single WebGL frame or GSAP transition.
- **Full 3D WebGL + Spatial Audio Runtime:** Bundles all 19 `.gltf` character and stage models, 8 custom GLSL shader pairs (`blit`, `bloom`, `blur`, `circle`, `floor`, `gradient`, `noise`, `orm`), HDRI environment lighting, and 38 interactive audio stems in `.ogg` / `.mp3` / `.wav`.
- **Six Original 3D Glassmorphic Editorial Illustrations:** Custom studio renders created specifically for SOLIS STUDIO covering AI core orchestration, 24/7 customer support, lead qualification, automated appointment booking, multi-channel workflows, and SMB growth.
- **Privacy-First & Zero Trackers:** Google Tag Manager, third-party analytics, external debug scripts, and blocking cookie consent popups are completely removed. Names and responses stay strictly in browser memory.
- **High-Concurrency Local Server (`server.py`):** Custom `SolisHTTPServer` with `HTTP/1.1` keep-alive, `request_queue_size = 128`, on-the-fly gzip compression, explicit MIME types for `.gltf` / `.glsl` / `.hdr` / `.woff2`, smart `Cache-Control`, and automatic port fallback.

---

## Visual Page Walkthrough

Every screenshot below was captured directly from the live rendered experience at `1440×900` desktop and `390×844` mobile viewports.

### 1. 3D WebGL Hero Stage (`/`)

<img src="docs/screenshots/01-hero-stage.png" alt="SOLIS STUDIO 3D WebGL Hero stage with floating sculptural letters, frosted-glass header capsule, and obsidian sound indicator pill" width="100%" />

- **On Screen:** A full-bleed WebGL studio canvas renders floating 3D sculptural typography bathed in soft violet-periwinkle aurora lighting, framed by the frosted-glass **SOLIS STUDIO · AI AUTOMATION STUDIO** top-left capsule and a crisp obsidian-glass sound cue pill anchored cleanly at the bottom.
- **Clean First Impression:** No cookie popup or third-party banner interrupts the hero—visitors jump straight into the experience with zero friction.

---

### 2. Frosted-Glass Intro Stage (`/intro`)

<img src="docs/screenshots/02-intro-stage.png" alt="SOLIS STUDIO Intro screen featuring a centered frosted-glass editorial card, gradient script typography, and glassmorphic audio toggle" width="100%" />

- **On Screen:** The opening statement sits inside a translucent frosted-glass editorial stage card (`backdrop-filter: blur(26px) saturate(185%)`, luminous hairline border, deep ambient shadow) paired with the top-right obsidian `?` trigger and the bottom-right frosted pearl sound toggle.
- **Typography:** Wide geometric `Adieu` display headlines in deep obsidian-indigo (`#12152b`) pair with `Manrope` body copy for effortless legibility against the animated 3D horizon.

---

### 3. About Overlay (`?`)

<img src="docs/screenshots/03-about-overlay.png" alt="SOLIS STUDIO full-screen organic About overlay with gradient handwritten emphasis typography and clean editorial layout" width="100%" />

- **On Screen:** Clicking the top-right `?` button reveals a sweeping organic white overlay with custom smooth scrollbars, gradient `Distinct Style Script` display accents (`#5b3fd6 → #c84b9e → #f07167`), and clean **SOLIS STUDIO** project narrative.

---

### 4. Personalization Input (`/closest-colleague-name`)

<img src="docs/screenshots/04-personalization-input.png" alt="SOLIS STUDIO colleague name personalization stage inside a frosted-glass card with gradient script accent and obsidian Skip button" width="100%" />

- **On Screen:** A centered frosted-glass input card invites the visitor to personalize the scenarios with a colleague or friend's name, featuring an animated gradient focus underline, crisp `aria-label` accessibility, and an elevated obsidian-glass **SKIP THIS STEP** pill floating cleanly above the bottom viewport edge.

---

### 5. Interactive 3D Scenario Stage (`/the-joke`)

<img src="docs/screenshots/05-scenario-stage.png" alt="SOLIS STUDIO interactive 3D scenario stage with animated characters, organic speech choreography, and floating glass pagination dock" width="100%" />

- **On Screen:** Three interactive workplace scenarios unfold in full 3D with dynamic camera framing, reactive character expressions (including the restored `astro_comforted.png` texture), shape-coded response buttons, and a vertical frosted-glass pagination dock that only appears once scenarios begin.

---

### 6. Responsive Mobile Experience (`390×844`)

<div align="center">
<img src="docs/screenshots/06-mobile-intro.png" alt="SOLIS STUDIO mobile responsive view at 390x844 showing crisp header logo capsule, frosted stage card, and safe-area controls" width="360" />
</div>

- **On Screen:** At `390×844`, the **SOLIS STUDIO** header capsule scales cleanly without clipping, bottom pills wrap naturally within viewport margins, and safe-area insets keep every control comfortably reachable on touch devices.

---

## Original 3D Editorial Imagery Gallery

Six custom matte-ceramic and frosted-glass 3D illustrations live in [`site/image/summary/`](site/image/summary/), color-matched to the studio's lavender, periwinkle, deep indigo, warm coral, and butter-gold palette—and compressed by **91.7%** for near-instant loading:

| AI Automation Core | 24/7 Customer Support | Lead Qualification & Sales |
| :---: | :---: | :---: |
| <img src="site/image/summary/header-image.png" alt="AI Automation Core" width="260" /> | <img src="site/image/summary/the_joke.png" alt="24/7 Customer Support Automation" width="260" /> | <img src="site/image/summary/the_client.png" alt="Lead Qualification and Sales Closing" width="260" /> |
| `header-image.png` *(108 KB)* | `the_joke.png` *(114 KB)* | `the_client.png` *(89 KB)* |

| Automated Appointment Booking | Multi-Channel AI Workflows | Scalable SMB Growth |
| :---: | :---: | :---: |
| <img src="site/image/summary/the_outing.png" alt="Automated Appointment Booking" width="260" /> | <img src="site/image/summary/low-end-video-01.png" alt="Multi-Channel AI Workflow Automation" width="260" /> | <img src="site/image/summary/low-end-video-02.png" alt="Scalable SMB Growth" width="260" /> |
| `the_outing.png` *(128 KB)* | `low-end-video-01.png` *(92 KB)* | `low-end-video-02.png` *(91 KB)* |

---

## Visual System, Typography & Motion

| Token / Element | Specification | Role |
| :--- | :--- | :--- |
| **Primary Ink** | `#12152b` (Obsidian Indigo) | Display headings, logo wordmark, high-contrast UI |
| **Script Accent Gradient** | `#5b3fd6 → #c84b9e → #f07167` | Inline `Distinct Style Script` editorial emphasis words |
| **Studio Atmosphere** | `#c9b2c5 → #afb6e5` + Aurora Glow | Ambient WebGL canvas + non-blocking studio rim light |
| **Glassmorphic Cards** | `rgba(255, 255, 255, 0.58–0.78)` + `blur(22–26px)` | Header capsule, `/intro` & name stage cards, pagination dock |
| **Obsidian Controls** | `rgba(18, 21, 43, 0.86)` + `#ffffff` | Floating bottom pills, Skip CTA, active chapter badges |
| **Display & Body Fonts** | `Adieu`, `Distinct Style Script`, `Manrope` | Fluid viewport-scaled typography (`480px → 1920px`) |

---

## Performance & Engineering Highlights

Before publishing, the entire asset pipeline and local server were audited and hardened across real concurrent cold-load bursts:

| Optimization | Before | After | Impact |
| :--- | ---: | ---: | :---: |
| **6 Editorial Summary PNGs** | 7.14 MB | **608 KB** | **-91.7% (6.55 MB saved)** |
| **`vendors.js` (HTTP Gzip)** | 1.65 MB | **461 KB** | **-72.1%** |
| **`king.gltf` (HTTP Gzip)** | 400 KB | **17 KB** | **-95.7%** |
| **Favicon Payload (`/favicon.ico` + 64px PNG)** | 530 KB + 404 | **1.7 KB + 4.3 KB (200 OK)** | **0 404s** |
| **Concurrent Cold-Load Burst (60 assets)** | Socket resets (`backlog=5`) | **60/60 HTTP 200 (`backlog=128`)** | **Zero stalls** |

---

## Technical Architecture & Project Structure

```text
solis-studio/
├── .github/assets/
│   └── banner.svg              # Custom GitHub showcase banner
├── docs/screenshots/
│   ├── solis-studio-demo.gif   # Animated UI walkthrough GIF
│   ├── 01-hero-stage.png       # Desktop 1440×900 WebGL Hero
│   ├── 02-intro-stage.png      # Desktop frosted-glass Intro stage
│   ├── 03-about-overlay.png    # Organic About overlay
│   ├── 04-personalization-input.png
│   ├── 05-scenario-stage.png   # 3D interactive scenario + dock
│   └── 06-mobile-intro.png     # Mobile 390×844 responsive view
├── site/
│   ├── index.html              # WCAG-compliant entry + metadata
│   ├── favicon.ico             # 32×32 ICO favicon
│   ├── brand/
│   │   ├── solis-polish.css    # Glassmorphic & aurora visual polish layer
│   │   ├── logo.svg            # Crisp geometric SOLIS STUDIO lockup
│   │   ├── favicon.svg         # Vector emblem favicon
│   │   └── favicon-64.png      # 64×64 touch icon
│   ├── image/                  # 6 custom 3D illustrations, face textures, pagination
│   ├── models/                 # 19 glTF 3D character, prop, and title rigs
│   ├── shaders/                # 8 GLSL vertex/fragment shader pairs
│   ├── hdri/ & pisaRGBM16/     # Studio specular HDRI & cubemap reflections
│   └── version/1646761673841/  # Vue 2 + Three.js runtime, fonts, Lottie & audio
├── server.py                   # Hardened Python HTTP/1.1 + Gzip local server
├── Start.command               # One-click macOS launcher
└── PROJECT.txt                 # Concise project metadata
```

---

## Running Locally

No `npm install`, Docker, or build step is required—only **Python 3**.

### Option 1 — macOS One-Click Launcher
Double-click [`Start.command`](Start.command) in Finder. It starts the local server and opens your browser automatically.

### Option 2 — Terminal
```bash
git clone https://github.com/annorisfdez/solis-studio.git
cd solis-studio
python3 server.py
```

Then open **http://127.0.0.1:4190/** in your browser. If port `4190` is already in use, `server.py` automatically falls back to the next available port (`4191–4200`), or you can specify one manually:

```bash
PORT=4205 python3 server.py
```

> **Note:** Always open the experience via `server.py` rather than opening `site/index.html` directly over `file://`, as WebGL shaders, glTF binaries, and spatial audio require HTTP serving.
