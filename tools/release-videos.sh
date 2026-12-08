#!/bin/bash
# 動画（MP4）を GitHub Releases の添付ファイルとして公開するための汎用コマンド。
# どの試験でも同じ方針：動画は Git ツリーに入れず Releases で管理する（docs/skills/video-asset-management.md）。
# ★ 公開操作。ユーザーが明示的に頼んだときだけ実行する。既定では実行せず、コマンドを表示するだけ（ドライラン）。
#
# 使い方:
#   bash tools/release-videos.sh <exam> <tag> <dir> [options] [file ...]
#
#   <exam>   試験名（例: gh-300）。タイトルの既定値に使う
#   <tag>    Release のタグ（例: gh-300-videos-v1）
#   <dir>    添付する動画ファイルがあるリポジトリ外のディレクトリ
#   file     添付するファイル名（dir からの相対）。省略時は <dir> の *.mp4 を名前順にすべて
#
# options:
#   --title TEXT        Release のタイトル（既定: "<EXAM> 解説動画"）
#   --notes-file PATH   Release の説明（Markdown）
#   --execute           実際に Release を作成する（付けない場合は表示のみ）
#
# 例（GH-300）:
#   bash tools/release-videos.sh gh-300 gh-300-videos-v1 /workspace/gh300-release-assets \
#     --title "GH-300 解説動画（全9回）" --notes-file gh-300/videos/release-notes.md
set -euo pipefail

REPO="${REPO:-ryokn/azure-certs-study-ja}"

usage() { sed -n '2,20p' "$0" | sed 's/^# \{0,1\}//'; exit 1; }
[ $# -ge 3 ] || usage
exam="$1"; tag="$2"; dir="$3"; shift 3

title=""; notes_file=""; execute=0; names=()
while [ $# -gt 0 ]; do
  case "$1" in
    --title) title="$2"; shift 2 ;;
    --notes-file) notes_file="$2"; shift 2 ;;
    --execute) execute=1; shift ;;
    -h|--help) usage ;;
    *) names+=("$1"); shift ;;
  esac
done
[ -n "$title" ] || title="$(echo "$exam" | tr '[:lower:]' '[:upper:]') 解説動画"

if [ ${#names[@]} -eq 0 ]; then
  while IFS= read -r f; do names+=("$(basename "$f")"); done < <(find "$dir" -maxdepth 1 -type f -name '*.mp4' | sort)
fi

files=(); missing=0
for n in "${names[@]}"; do
  f="$dir/$n"; files+=("$f")
  if [ ! -s "$f" ]; then echo "ファイルがありません: $f" >&2; missing=1; fi
done
[ ${#files[@]} -gt 0 ] || { echo "添付するファイルがありません: $dir" >&2; exit 1; }

cmd=(gh release create "$tag" "${files[@]}" --repo "$REPO" --target main --title "$title")
[ -n "$notes_file" ] && cmd+=(--notes-file "$notes_file")

if [ $execute -eq 0 ]; then
  echo "[dry-run] 次のコマンドで Release を作成します（--execute を付けたときだけ実行）:"
  printf '  gh release create %s' "$tag"
  printf ' %s' "${files[@]}"
  printf ' \\\n    --repo %s --target main \\\n    --title "%s"' "$REPO" "$title"
  [ -n "$notes_file" ] && printf ' \\\n    --notes-file %s' "$notes_file"
  printf '\n'
  exit $missing
fi

[ $missing -eq 0 ] || exit 1
if gh release view "$tag" --repo "$REPO" >/dev/null 2>&1; then
  echo "Release $tag はすでに存在します。上書きしません。" >&2; exit 1
fi
"${cmd[@]}"
