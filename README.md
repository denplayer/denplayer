# Denplayer

Community website for **Denplayer** — 50+ builders in Padang, Indonesia shipping projects in **AI**, **blockchain**, and **games**.

Built in [Blood](https://github.com/anomalyco/blood) (`0.0.28`) using the pinned v1 `.blood-web/` toolchain and the printed-sheet ink visual system (live WebGL2 ink-water hero, pointer ripples, ink grain, rough-edge stamps, copy feedback, sound toggle).

## Run

```sh
./dev.sh          # build + serve on http://127.0.0.1:4173
./dev.sh 8080     # custom port
```

Requires `blood 0.0.28` on `PATH` and `wasm-ld` (`brew install lld` on macOS).

## Structure

- `examples/blood-lang/app/ex_hero.blood` — Denplayer hero island (shader, tabs, copy, audio).
- `examples/blood-lang/site/main.blood` — static site builder, home page, editorial bands, SEO/JSON-LD.
- `assets/css/denplayer.css` — Denplayer overlay on the ink sheet system.
- `assets/public/logo.png` — Denplayer logo.
- `assets/public/llms.txt` — community overview.
- `.blood-web/` — pinned `anomalyco/blood-web` v1 packages (`web`, `web_build`).

## Statistics

The numbers on the site (50+ members, 3 tracks, 14-day sprints, 40% AI / 33% game / 27% blockchain) are **illustrative launch placeholders** until the live member/project registry is connected. Replace the constants in `examples/blood-lang/site/main.blood`.
