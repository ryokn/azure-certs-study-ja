# GH-300 対話解説ビデオ

- 再生ページ: https://ryokn.github.io/azure-certs-study-ja/gh-300/videos/ （`index.html`）
- 動画ファイル（MP4 全9回）: GitHub Releases [gh-300-videos-v1](https://github.com/ryokn/azure-certs-study-ja/releases/tag/gh-300-videos-v1) の添付ファイル。リポジトリの Git ツリーには入れません（ルートの `.gitignore` で `*.mp4` / `*.mov` / `*.webm` を除外）。
  - 各回の URL: `https://github.com/ryokn/azure-certs-study-ja/releases/download/gh-300-videos-v1/epNN.mp4`（再生ページの `<video>` がここを参照）
- `ep01.mp4`〜`ep09.mp4`: 全9回（学習ガイドの章ごと）。ずんだもん × 四国めたん、音声 1.5 倍速、1280×720 H.264/AAC、faststart。
- `posters/epNN.jpg`: 各回のポスター画像（再生前に表示）。
- `scripts/epNN.md`: 各回の台本（場面ごとに図解・比較表・画面イメージの HTML を含む）。
- `scripts/render.py`: 台本 → VOICEVOX 音声 + HTML→PNG（headless Chrome）→ ffmpeg で MP4。出力先はリポジトリ外の作業ディレクトリにする。
- `scripts/run_all.sh`: 回ごとに順番にレンダリング（完成済みの回はスキップ）。中断に備えて `nohup` でバックグラウンド実行し、ログで進捗を確認する。
- `release.sh`: Release 作成コマンド（`gh release create gh-300-videos-v1 ...`）。公開操作なので、ユーザーが頼んだときだけ実行する。
- `../../tools/release-videos.sh`: 試験を問わず使える汎用版（`<exam> <tag> <dir> <ファイル...>`）。

内容は学習ガイド正本 `../gh-300-study-guide.md` に基づく解説で、練習問題・解答は含みません。
