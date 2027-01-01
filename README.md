# Denplayer

Blood-language static website (`examples/blood-lang`, the blood-lang.org snapshot), built with the pinned `anomalyco/blood-web` v1 toolchain in `.blood-web/`.

## Run

```sh
./dev.sh          # build + serve on http://127.0.0.1:4173
./dev.sh 8080     # custom port
```

## Manual build

Requires Blood `0.0.28` (`blood` on `PATH`) and `wasm-ld` (`brew install lld` on macOS).

```sh
BLOOD_CALLS=off blood check --all-errors
BLOOD_CALLS=off blood build bl_app.root -o target/page.wasm --emit cdylib --target wasm32-unknown-unknown --opt z
BLOOD_CALLS=off blood build bl_worker.root -o target/server.wasm --emit cdylib --target wasm32-unknown-unknown --opt z
BLOOD_CALLS=off blood build bl_seq.root -o target/seq.wasm --emit cdylib --target wasm32-unknown-unknown --opt z
BLOOD_CALLS=off blood build bl_anime_seq.root -o target/anime-seq.wasm --emit cdylib --target wasm32-unknown-unknown --opt z
BLOOD_CALLS=off blood build bl_req.root -o target/requiem.wasm --emit cdylib --target wasm32-unknown-unknown --opt z
BLOOD_CALLS=off blood build bl_site.main -o target/site-build
./target/site-build target/dist
```

`target/dist` contains the static site. Serve it with any static server, e.g. `python3 -m http.server 4173 --directory target/dist`.
Bun builds the v1 `js/blood-*.min.js` runtime files if missing (`bun build js/blood-dom.js --minify --outfile js/blood-dom.min.js`, same for `canvas2d`, `gpu`, `audio`, `worker`, `worklet`).

## Assets

Full site CSS, fonts, and public assets are mirrored in `assets/` (from `anomalyco/blood/site`), so `dev.sh` builds the complete styled website without an external checkout.
