---
name: video-asset-management
description: >-
  動画（MP4など）を作る・更新する・リポジトリで扱うときに必ず読む。動画ファイルはGitツリーに入れず、GitHub
  Releasesの添付ファイルとして管理するルールと手順。
---
# 動画アセット管理ルール

動画（MP4/MOV/WebMなど、大きなメディア）はどの試験・どのプロジェクトでも**リポジトリのGitツリーに含めない**。実体はGitHub Releasesの添付ファイル（必要ならYouTube限定公開も）で管理し、リポジトリに置くのはソースと視聴ページだけにする。

## リポジトリに置くもの
- 台本（scripts/*.md）、レンダリング用ツール・設定、素材（立ち絵などの小さな画像）、ポスター画像
- 視聴ページ（index.html / README）。各話は Releases の download URL（`https://github.com/<owner>/<repo>/releases/download/<tag>/<file>`）か YouTube リンクで参照する
- `.gitignore` に `*.mp4` などを追加して、うっかりコミットするのを防ぐ

## 置かないもの
- MP4などの動画、まとめ動画、中間レンダリング出力。Git LFSも使わない

## 手順
1. 開発作業なので、先に dev-work-routing のチェック（ローカル優先）を行う。
2. 動画はリポジトリ外の作業ディレクトリ（`build`/`dist` などの名前は避ける）でレンダリングする。
3. タグ名は `<exam>-videos-v<N>` にする。各話のファイル名を固定し（例: `ep01.mp4`）、全話まとめがあれば `<exam>-all.mp4` にする。
4. 視聴ページのリンクを Releases の URL に向ける。
5. Release の作成とアップロードは**公開操作**。ユーザーが明示的に頼んだときだけ実行する（`gh release create <tag> <files> --title ... --notes ...`）。それまではコマンドをスクリプトとして用意しておくだけにする。
6. 既存の動画がツリーにあれば `git rm --cached` で外して `.gitignore` に追加する。Pagesの再生が壊れないよう、Release の公開とマージの順番をユーザーに伝える（Release を先に公開する）。
7. push、PR、マージ、YouTube へのアップロードはユーザーが頼んだときだけ行う。

## 上限（GitHub公式）
- 1ファイルあたり2 GiB未満、1リリースあたり最大1000ファイル。リリース全体の合計サイズと帯域には上限なし。Gitに直接入れられるのは1ファイル100 MBまで。
