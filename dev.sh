#!/bin/sh
# Build the Denplayer site and Blood-native dev server, then run the foreground
# dev server (tools/dev). Watches examples/blood-lang/ + assets/ and rebuilds +
# auto-reloads open browser tabs on save.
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
(cd tools/dev && blood build dn_dev.main -o ../../target/dn-dev)
exec ./target/dn-dev "$PORT"
