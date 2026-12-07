#!/usr/bin/env bash
# Build the submission folder:  ./make_submission.sh            -> submission/11248480_NguyenKhacThu_AI66A/
# Also zip it when ready:        ./make_submission.sh --zip
set -euo pipefail
NAME="11248480_NguyenKhacThu_AI66A"
cd "$(dirname "$0")"
OUT="submission/$NAME"; rm -rf submission; mkdir -p "$OUT/${NAME}_repo"
cp paper/main.pdf    "$OUT/${NAME}_paper.pdf"
cp slides/slides.pdf "$OUT/${NAME}_slides.pdf"
cp -r README.md requirements.txt .gitignore make_submission.sh src data outputs paper slides "$OUT/${NAME}_repo/"
rm -rf "$OUT/${NAME}_repo/src/__pycache__" "$OUT/${NAME}_repo/data/processed/results.pkl"
echo "Folder ready: $OUT"
if [[ "${1:-}" == "--zip" ]]; then
  (cd submission && zip -qr "$NAME.zip" "$NAME")
  echo "Zip ready: submission/$NAME.zip ($(du -h "submission/$NAME.zip" | cut -f1))"
fi
