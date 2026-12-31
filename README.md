<div align="center">
  <img src="./site/brand/logo.svg" alt="SOLIS STUDIO Logo" width="240" />

  <h1>SOLIS STUDIO — Interactive 3D WebGL &amp; Glassmorphic Storytelling Experience</h1>

  <p>
    <strong>A buildless, self-contained 3D WebGL experience blending 19 animated glTF scenes, 8 custom GLSL shaders, spatial audio, bespoke editorial art, and a high-concurrency Python HTTP/1.1 + gzip server.</strong>
  </p>

  <p>
    <a href="https://annorisfdez.github.io/solis-studio/">
      <img src="https://img.shields.io/badge/Live%20Demo-annorisfdez.github.io%2Fsolis--studio-5B3FD6?style=for-the-badge&labelColor=12152B" alt="Live Demo" />
    </a>
    &nbsp;
    <a href="https://github.com/annorisfdez/solis-studio">
      <img src="https://img.shields.io/badge/GitHub-annorisfdez%2Fsolis--studio-14B8A6?style=for-the-badge&labelColor=12152B" alt="GitHub Repository" />
    </a>
  </p>

  <p>
    <img src="https://img.shields.io/badge/WebGL-19%20glTF%20Scenes-5B3FD6?style=for-the-badge&logo=webgl&logoColor=FFFFFF" alt="WebGL 19 glTF Scenes" />
    <img src="https://img.shields.io/badge/GLSL-8%20Custom%20Shaders-C84B9E?style=for-the-badge&logoColor=FFFFFF" alt="GLSL Shaders" />
    <img src="https://img.shields.io/badge/Python-HTTP%2F1.1%20%2B%20Gzip-12152B?style=for-the-badge&logo=python&logoColor=FFFFFF" alt="Python Server" />
    <img src="https://img.shields.io/badge/Assets-91.7%25%20Lighter-14B8A6?style=for-the-badge&labelColor=12152B" alt="91.7% Lighter Assets" />
    <img src="https://img.shields.io/badge/Build%20Step-Zero-F07167?style=for-the-badge&labelColor=12152B" alt="Zero Build Step" />
  </p>
</div>

---

<div align="center">
  <a href="https://annorisfdez.github.io/solis-studio/">
    <img src="./docs/screenshots/solis-studio-demo.gif" alt="SOLIS STUDIO live interactive 3D WebGL walkthrough" width="100%" />
  </a>
  <br />
  <sub><em>Live 3D WebGL tour — <a href="https://annorisfdez.github.io/solis-studio/">launch the interactive studio</a>.</em></sub>
</div>

---

## What It Does

**SOLIS STUDIO** is a standalone interactive 3D web experience exploring how small choices shape human conversations and modern AI-assisted customer experiences. Instead of scrolling a static landing page, visitors enter a viewport-locked WebGL studio featuring animated 3D characters, frosted-glass editorial cards, organic SVG speech choreography, spatial audio stems, and custom 3D glassmorphic illustrations — served with zero trackers and zero build steps.

---

## What Problem It Solves

Heavy 3D web showcases frequently stall on cold loads, drown users in cookie banners and tracking scripts, or require brittle bundler setups just to run locally. **SOLIS STUDIO** solves this by compressing editorial assets by **91.7%**, removing all third-party trackers, and shipping a hardened multi-threaded Python `HTTP/1.1` + gzip server that delivers 60 concurrent assets with zero socket resets.

---

## Who It's For

- **Creative directors and digital studios** seeking an expressive 3D WebGL storytelling experience with refined glassmorphic art direction.
- **Small and medium businesses** showcasing customer support, lead qualification, and appointment booking concepts through memorable interactive media.
- **Frontend and WebGL developers** studying glTF scene choreography, custom GLSL shading, asset compression, and high-concurrency local static serving.

---

## Key Features

- **19 Animated glTF Scenes & 8 Custom GLSL Shaders:** Full 3D character, prop, and title rigs paired with `blit`, `bloom`, `blur`, `circle`, `floor`, `gradient`, `noise`, and `orm` shaders plus HDRI reflections.
- **Glassmorphic Art Direction (`solis-polish.css`):** Ambient violet-coral aurora lighting, frosted-glass stage cards (`backdrop-filter: blur(26px)`), obsidian-glass action pills, and gradient `Distinct Style Script` emphasis accents.
- **Spatial Audio Runtime:** 38 bundled `.ogg`, `.mp3`, and `.wav` interactive audio stems controlled by a floating sound toggle.
- **Six Custom 3D Editorial Illustrations:** Matte-ceramic and frosted-glass studio renders compressed from **7.14 MB down to 608 KB** (**-91.7%**).
- **Hardened Python HTTP/1.1 + Gzip Server (`server.py`):** Features `request_queue_size = 128`, on-the-fly gzip compression (`vendors.js` `-72.1%`, `king.gltf` `-95.7%`), explicit MIME types for `.gltf`/`.glsl`/`.hdr`/`.woff2`, and automatic port fallback (`4190–4200`).
- **Privacy-First & Zero Build Step:** Zero Google Tag Manager, zero analytics, zero cookie popups, and zero `npm install` requirements.

---

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **3D Graphics & Shaders** | WebGL, Three.js, 19 `.gltf` Rigs, 8 Custom GLSL Shader Pairs, HDRI Cubemap |
| **UI & Art Direction** | Vue 2 Runtime, `solis-polish.css` Glassmorphism, SVG Choreography, Lottie |
| **Typography** | `Adieu`, `Distinct Style Script`, `Manrope` (fluid viewport scaling) |
| **Audio** | 38 Spatial Audio Stems (`.ogg`, `.mp3`, `.wav`) |
| **Local Server** | Custom Python 3 `SolisHTTPServer` (`HTTP/1.1` keep-alive + gzip) |
| **Hosting** | GitHub Pages (automated zero-backend static deployment) |

---

## Live Demo

Explore the live interactive 3D studio here: **[https://annorisfdez.github.io/solis-studio/](https://annorisfdez.github.io/solis-studio/)**

**What to try:**
1. Click into the **3D WebGL hero stage** and listen with the frosted pearl audio toggle to experience layered spatial sound.
2. Open the top-right **`?` About overlay** to inspect the organic curved reveal and gradient script typography.
3. Enter a colleague's name (or skip) to step into the **interactive 3D workplace scenarios** with reactive character expressions and chapter pagination.

---

## How to Install & Run Locally

No `npm install`, Docker, or build tooling is needed — only **Python 3**.

### Option 1 — Terminal (recommended)

```bash
git clone https://github.com/annorisfdez/solis-studio.git
cd solis-studio
python3 server.py
```

Open `http://127.0.0.1:4190/` in your browser (override the port with `PORT=4205 python3 server.py` if needed).

### Option 2 — macOS One-Click Launcher

Double-click `Start.command` in Finder to launch the server and open your browser automatically.

> Always serve the project via `server.py` rather than opening `site/index.html` over `file://`, as WebGL shaders, `.gltf` binaries, and spatial audio require HTTP serving.

---

## Key Screenshots

### Live Interactive Stages

| 3D WebGL Hero Stage (`1440×900`) | Frosted-Glass Intro Stage |
| :---: | :---: |
| <img src="./docs/screenshots/01-hero-stage.png" alt="SOLIS STUDIO 3D WebGL Hero Stage" width="420" /> | <img src="./docs/screenshots/02-intro-stage.png" alt="SOLIS STUDIO Frosted-Glass Intro Stage" width="420" /> |

| Organic About Overlay (`?`) | Personalization Input Stage |
| :---: | :---: |
| <img src="./docs/screenshots/03-about-overlay.png" alt="SOLIS STUDIO About Overlay" width="420" /> | <img src="./docs/screenshots/04-personalization-input.png" alt="SOLIS STUDIO Personalization Input" width="420" /> |

| Interactive 3D Scenario Stage | Mobile Responsive View (`390×844`) |
| :---: | :---: |
| <img src="./docs/screenshots/05-scenario-stage.png" alt="SOLIS STUDIO Interactive 3D Scenario Stage" width="420" /> | <img src="./docs/screenshots/06-mobile-intro.png" alt="SOLIS STUDIO Mobile Responsive Intro" width="220" /> |

### Original 3D Editorial Illustrations

| AI Automation Core (`header-image.png`) | 24/7 Customer Support (`the_joke.png`) | Lead Qualification (`the_client.png`) |
| :---: | :---: | :---: |
| <img src="./site/image/summary/header-image.png" alt="AI Automation Core" width="240" /> | <img src="./site/image/summary/the_joke.png" alt="24/7 Customer Support Automation" width="240" /> | <img src="./site/image/summary/the_client.png" alt="Lead Qualification and Sales" width="240" /> |

| Appointment Booking (`the_outing.png`) | Multi-Channel Workflows (`low-end-video-01.png`) | Scalable SMB Growth (`low-end-video-02.png`) |
| :---: | :---: | :---: |
| <img src="./site/image/summary/the_outing.png" alt="Automated Appointment Booking" width="240" /> | <img src="./site/image/summary/low-end-video-01.png" alt="Multi-Channel AI Workflows" width="240" /> | <img src="./site/image/summary/low-end-video-02.png" alt="Scalable SMB Growth" width="240" /> |

---

## What I Learned Building It

- **Hardening cold-load concurrency:** Raising the server listen backlog from `5` to `128` and adding gzip compression turned a flaky 60-asset burst into a reliable `60/60 HTTP 200` cold load.
- **Aggressive yet clean asset optimization:** Compressing custom editorial PNGs by **91.7%** (saving `6.55 MB`), gzipping `king.gltf` by **95.7%**, and eliminating broken favicon 404s drastically improved first paint.
- **Non-destructive visual polish:** Layering glassmorphism, aurora rim light, and fluid typography via `solis-polish.css` elevated the art direction without modifying compiled WebGL render loops.
- **Privacy-first interactive state:** Keeping user names and scenario choices strictly in browser memory removes cookies, consent friction, and server complexity.

---

## Project Status & Future Improvements

**Current status:** Live, optimized, and deployed on GitHub Pages with verified desktop (`1440×900`) and mobile (`390×844`) responsiveness, zero trackers, and zero build dependencies.

**Planned improvements:**
- Optional low-power graphics preset honoring `prefers-reduced-motion` and battery constraints.
- Expanded keyboard navigation shortcuts across scenarios and chapter pagination.
- Automated Playwright cold-load smoke test added to continuous integration.
- Additional localized subtitle tracks for interactive audio scenes.
