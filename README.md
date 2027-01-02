# Denplayer

Community website for **Denplayer** — 50+ builders in Padang, Sumatera Barat, Indonesia shipping projects across **AI**, **blockchain**, and **games**.

Written in Blood (`0.0.28`) on the local `.blood-web/` toolchain, with a printed-sheet ink visual system and 13 live interactive islands. The full-width hero background is the exact fluid-playground simulation from the `finale` island (bound to `#hero-fluid` via a dedicated `hero_play` island slot, with live pointer capture and keyboard handlers), interactive through the transparent hero foreground; the foreground shows only the DENPLAYER wordmark and a one-line description. The fluid playground section below renders the same full-bleed stage. All public copy is Denplayer-focused English; the Blood toolchain is build-time only and never mentioned on the site.

## Run

```sh
./dev.sh          # build + watch + auto-reload on http://127.0.0.1:4173
./dev.sh 8080     # custom port
```

`dev.sh` runs in the foreground and watches `examples/blood-lang/` and `assets/`:
every save rebuilds the WASM + site and reloads open browser tabs automatically (Ctrl+C to stop).

Requires `blood 0.0.28` on `PATH` and `wasm-ld` (`brew install lld` on macOS).

## Structure

- `examples/blood-lang/app/ex_*.blood` — 13 animated islands (hero, ship velocity, generative pipelines, model checking, game lab, property test, agent tools, fast iterations, smart guardrails, playable in the browser, safe shared state, parallel agents, memory safe).
- `examples/blood-lang/site/main.blood` — site builder, English SEO head, JSON-LD, Denplayer editorial bands, 404. The drum rhythm is mounted globally as the `topbar` island on every page: expanded seamlessly at the top (no browser/window chrome, just the grid and controls), collapses into a centered MacBook-style notch after 16px of scroll, and expands on hover/focus to edit the pattern.
- `assets/css/denplayer.css` — animation overlay (drop breathe, stamp land, marquee, bar grow, scroll-driven band reveal, pulse).
- `assets/public/logo.png`, `assets/public/llms.txt` — logo and community overview.
- `.blood-web/` — pinned `anomalyco/blood-web` v1 packages (`web`, `web_build`).

## Statistics

The numbers (`50+` members, 3 tracks, 14-day sprints, 40% AI / 33% game / 27% blockchain) are **illustrative launch placeholders**; update the constants in `examples/blood-lang/site/main.blood` once the live registry is connected.
