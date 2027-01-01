# Denplayer

Situs komunitas **Denplayer** — 50+ builder di Padang, Sumatera Barat yang membangun proyek **AI**, **blockchain**, dan **game**.

Dibangun dengan [Blood](https://github.com/anomalyco/blood) (`0.0.28`) memakai toolchain v1 `.blood-web/`, sistem visual printed-sheet ink (WebGL2 ink-water hero, grain, rough-edge stamps) dan 13 island interaktif yang seluruhnya sudah disesuaikan untuk konten & SEO Denplayer (bahasa Indonesia, keyword AI/blockchain/game/Padang, JSON-LD Organization, Open Graph `id_ID`, Twitter card, robots, sitemap, `llms.txt`).

## Jalankan

```sh
./dev.sh          # build + serve di http://127.0.0.1:4173
./dev.sh 8080     # port lain
```

Butuh `blood 0.0.28` di `PATH` dan `wasm-ld` (`brew install lld` di macOS).

## Struktur

- `examples/blood-lang/app/ex_*.blood` — 13 island animasi (hero, kecepatan build, metaprogramming, verifikasi model, native ui, property test, typed effects, incremental build, tipe terbatasi, WebAssembly, pinjaman, konkurensi, bounds safety).
- `examples/blood-lang/site/main.blood` — site builder, head/SEO, JSON-LD, band komunitas Denplayer, 404.
- `assets/css/denplayer.css` — overlay animasi (drop breathe, stamp land, marquee, bar grow, scroll-driven band reveal, pulse).
- `assets/public/logo.png`, `assets/public/llms.txt` — logo & ringkasan komunitas.
- `.blood-web/` — paket `anomalyco/blood-web` v1 yang di-pin (`web`, `web_build`).

## Statistik

Angka (`50+` member, 3 jalur, sprint 14 hari, 40% AI / 33% game / 27% blockchain) adalah **placeholder ilustratif** untuk peluncuran; ganti konstanta di `examples/blood-lang/site/main.blood` saat registry live tersedia.
