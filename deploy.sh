#!/usr/bin/env bash
# Deploy Peta Semesta Logika ke GitHub Pages dari Termux.
#
#   bash deploy.sh                 # repo bawaan: peta-semesta-logika
#   bash deploy.sh nama-lain       # nama repo lain
#
# Yang dikerjakan:
#   1. Memastikan git dan gh terpasang, dan gh login sebagai Masalikov-1 (berhenti bila akun lain).
#   2. Commit isi folder ini ke branch main.
#   3. Membuat repo publik Masalikov-1/<repo> lalu push (atau push saja bila repo sudah ada).
#   4. Menyalakan GitHub Pages dari branch main, folder akar.
#   5. Menunggu build Pages selesai dan memeriksa situsnya menjawab.
# Aman dijalankan ulang: setelah mengubah sesuatu, jalankan lagi untuk deploy ulang.
set -euo pipefail

AKUN="Masalikov-1"
REPO="${1:-peta-semesta-logika}"
URL="https://$(printf '%s' "$AKUN" | tr '[:upper:]' '[:lower:]').github.io/${REPO}/"

info() { printf '\033[1;33m»\033[0m %s\n' "$*"; }
ok()   { printf '\033[1;32m✓\033[0m %s\n' "$*"; }
gagal(){ printf '\033[1;31m✗\033[0m %s\n' "$*" >&2; exit 1; }

cd "$(dirname "$0")"
[ -f index.html ] && [ -d js ] || gagal "index.html atau js/ tidak ada. Jalankan skrip ini dari folder hasil ekstrak zip."

# 1 · Alat dan akun
for alat in git gh; do
  command -v "$alat" >/dev/null 2>&1 || gagal "$alat belum terpasang. Jalankan: pkg install git gh"
done
if ! gh auth status >/dev/null 2>&1; then
  gagal "gh belum login. Jalankan: gh auth login  (GitHub.com → HTTPS → Login with a web browser), lalu ulangi."
fi
LOGIN="$(gh api user --jq .login)"
if [ "$(printf '%s' "$LOGIN" | tr '[:upper:]' '[:lower:]')" != "$(printf '%s' "$AKUN" | tr '[:upper:]' '[:lower:]')" ]; then
  gagal "gh login sebagai '$LOGIN', bukan $AKUN. Jalankan: gh auth login  dan pilih akun $AKUN."
fi
gh auth setup-git >/dev/null
ok "Login sebagai $LOGIN"

# 2 · Commit
if [ ! -d .git ]; then
  git init -q -b main
  info "Repo git baru dibuat"
fi
git checkout -q -B main
if [ -z "$(git config user.name || true)" ]; then
  git config user.name "$(gh api user --jq '.name // .login')"
fi
if [ -z "$(git config user.email || true)" ]; then
  git config user.email "$(gh api user --jq '.id')+${LOGIN}@users.noreply.github.com"
fi
git add -A
if git diff --cached --quiet; then
  info "Tidak ada perubahan baru untuk di-commit"
else
  if git rev-parse -q --verify HEAD >/dev/null; then
    git commit -q -m "Perbarui Peta Semesta Logika ($(date '+%Y-%m-%d %H:%M'))"
  else
    git commit -q -m "Peta Semesta Logika: peta argumen Bab 8–9 (Rev II, Futuristic Ancient Sacred)"
  fi
  ok "Commit: $(git log --oneline -1)"
fi

# 3 · Repo dan push
if gh repo view "$AKUN/$REPO" >/dev/null 2>&1; then
  git remote get-url origin >/dev/null 2>&1 || git remote add origin "https://github.com/$AKUN/$REPO.git"
  git remote set-url origin "https://github.com/$AKUN/$REPO.git"
  git push -q -u origin main
  ok "Push ke $AKUN/$REPO"
else
  git remote remove origin >/dev/null 2>&1 || true
  gh repo create "$AKUN/$REPO" --public --source=. --remote=origin --push \
    --description "Peta argumen interaktif: spektra logika tertata dan mathesis universalis (Python, TypeScript, D3.js)" >/dev/null
  ok "Repo publik $AKUN/$REPO dibuat dan di-push"
fi

# 4 · Pages dari main, folder akar
if gh api "repos/$AKUN/$REPO/pages" >/dev/null 2>&1; then
  info "GitHub Pages sudah aktif"
else
  if gh api -X POST "repos/$AKUN/$REPO/pages" -f "source[branch]=main" -f "source[path]=/" >/dev/null 2>&1; then
    ok "GitHub Pages dinyalakan (main, folder akar)"
  else
    gagal "Gagal menyalakan Pages lewat API. Lewat browser: github.com/$AKUN/$REPO/settings/pages → Deploy from a branch → main / (root) → Save. Lalu jalankan skrip ini lagi."
  fi
fi

# 5 · Tunggu build dan periksa situs
info "Menunggu build Pages (biasanya 1–2 menit)…"
status=""
for _ in $(seq 1 36); do
  status="$(gh api "repos/$AKUN/$REPO/pages/builds/latest" --jq .status 2>/dev/null || true)"
  [ "$status" = "built" ] && break
  [ "$status" = "errored" ] && gagal "Build Pages gagal. Lihat tab Actions: https://github.com/$AKUN/$REPO/actions"
  sleep 5
done
if [ "$status" != "built" ]; then
  info "Build belum selesai dalam 3 menit (status: ${status:-belum ada}). Pantau di https://github.com/$AKUN/$REPO/actions"
  info "Situs akan tayang di $URL"
  exit 0
fi
ok "Build Pages selesai"

if command -v curl >/dev/null 2>&1; then
  kode="000"
  for _ in $(seq 1 12); do
    kode="$(curl -s -o /dev/null -w '%{http_code}' "$URL" || true)"
    [ "$kode" = "200" ] && break
    sleep 5
  done
  if [ "$kode" = "200" ]; then ok "Situs menjawab 200"; else info "Situs belum menjawab 200 (kode $kode); CDN GitHub kadang butuh semenit lagi."; fi
fi
printf '\n  %s\n\n' "$URL"
