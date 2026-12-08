#!/bin/bash
# GH-300 対話解説ビデオ（全9回）を GitHub Releases（タグ gh-300-videos-v1）の添付ファイルとして公開するコマンド。
# 共通ツール ../../tools/release-videos.sh を GH-300 用の引数で呼び出すだけ。
# ★ 公開操作。ユーザーが明示的に頼んだときだけ実行する。既定では実行せず、コマンドを表示するだけ（ドライラン）。
#
# 使い方:
#   bash gh-300/videos/release.sh              # 実行するコマンドを表示するだけ（ドライラン）
#   bash gh-300/videos/release.sh --execute    # 実際に Release を作成して MP4 を添付する
#
# 添付元ディレクトリは環境変数 ASSETS_DIR で変更できる（既定: /workspace/gh300-release-assets）。
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
exec bash "$here/../../tools/release-videos.sh" gh-300 gh-300-videos-v1 "${ASSETS_DIR:-/workspace/gh300-release-assets}" \
  --title "GH-300 解説動画（全9回）" \
  --notes-file "gh-300/videos/release-notes.md" \
  "$@"
