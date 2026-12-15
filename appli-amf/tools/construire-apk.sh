#!/usr/bin/env bash
# Construit l'APK signé de Certif AMF.
# Prérequis : JDK 17+, Gradle 8.13+, SDK Android (platform 35, build-tools 35) dans
# android/local.properties (sdk.dir=...), et la clé de signature :
#   CERTIFAMF_KEYSTORE=/chemin/certifamf.jks  CERTIFAMF_KEYSTORE_PASSWORD=...
set -euo pipefail
ICI="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$ICI/tools/extraire.py"
rm -rf "$ICI/android/app/src/main/assets/www"
mkdir -p "$ICI/android/app/src/main/assets"
cp -r "$ICI/web" "$ICI/android/app/src/main/assets/www"
(cd "$ICI/android" && gradle -q --no-daemon assembleRelease)
cp "$ICI/android/app/build/outputs/apk/release/app-release.apk" "$ICI/Certif-AMF.apk"
echo "APK : $ICI/Certif-AMF.apk"
