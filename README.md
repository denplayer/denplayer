# Denplayer

Community website for **Denplayer** — 50+ builders in Padang, Sumatera Barat, Indonesia shipping projects across **AI**, **blockchain**, and **games**.

Built in [Blood](https://github.com/anomalyco/blood) (`0.0.28`) on the pinned v1 `.blood-web/` toolchain: printed-sheet ink visual system (WebGL2 ink-water hero, grain, rough-edge stamps), 13 live interactive islands, and English SEO metadata (Organization + WebSite JSON-LD, Open Graph, Twitter card, keywords, canonical, robots, sitemap, `llms.txt`).

## Run

```sh
./dev.sh          # build + serve on http://127.0.0.1:4173
./dev.sh 8080     # custom port
```

Requires `blood 0.0.28` on `PATH` and `wasm-ld` (`brew install lld` on macOS).

## Structure

- `examples/blood-lang/app/ex_*.blood` — 13 animated islands (hero, build speed, metaprogramming, model checking, native UI, property tests, typed effects, incremental build, refinement types, WebAssembly, borrowing, concurrency, bounds safety).
- `examples/blood-lang/site/main.blood` — site builder, SEO head, JSON-LD, Denplayer editorial bands, 404.
- `assets/css/denplayer.css` — animation overlay (drop breathe, stamp land, marquee, bar grow, scroll-driven band reveal, pulse).
- `assets/public/logo.png`, `assets/public/llms.txt` — logo and community overview.
- `.blood-web/` — pinned `anomalyco/blood-web` v1 packages (`web`, `web_build`).

## Statistics

The numbers (`50+` members, 3 tracks, 14-day sprints, 40% AI / 33% game / 27% blockchain) are **illustrative launch placeholders**; update the constants in `examples/blood-lang/site/main.blood` once the live registry is connected.
