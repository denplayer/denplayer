#!/bin/sh
# Build the Denplayer site once, then run the foreground dev server.
# Watches examples/blood-lang/ and assets/ and rebuilds + auto-reloads on save.
# Usage: ./dev.sh [port]   (default 4173)
set -eu
cd "$(dirname "$0")"
PORT="${1:-4173}"
export BLOOD_CALLS=off
mkdir -p target

blood build bl_app.root -o target/page.wasm --emit cdylib --target wasm32-unknown-unknown --opt z
blood build bl_site.main -o target/site-build
cp target/page.wasm target/blood-lang-page.wasm
rm -rf target/dist
./target/site-build target/dist
exec python3 scripts/dev-server.py "$PORT"
