# GH-300 対話解説ビデオ

- 再生ページ: https://ryokn.github.io/azure-certs-study-ja/gh-300/videos/ （`index.html`）
- `ep01.mp4`〜`ep09.mp4`: 全9回（学習ガイドの章ごと）。ずんだもん × 四国めたん、音声 1.5 倍速、1280×720 H.264/AAC、faststart。
- `scripts/epNN.md`: 各回の台本（場面ごとに図解・比較表・画面イメージの HTML を含む）。
- `scripts/render.py`: 台本 → VOICEVOX 音声 + HTML→PNG（headless Chrome）→ ffmpeg で MP4。
- `scripts/run_all.sh`: 回ごとに順番にレンダリング（完成済みの回はスキップ）。中断に備えて `nohup` でバックグラウンド実行し、ログで進捗を確認する。

内容は学習ガイド正本 `../gh-300-study-guide.md` に基づく解説で、練習問題・解答は含みません。
