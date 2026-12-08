#!/usr/bin/env python3
"""GH-300 本番水準 練習問題（10問×5セット）HTML 生成＋自動品質検証。

使い方（リポジトリ直下で）:  python3 gh-300/scripts/build_mock_exam.py
入力:    gh-300/scripts/mock_exam_data.json（正本データ）
出力:    gh-300/gh-300-mock-exam.html（単一ファイル・外部依存なし）
検証に 1 つでも FAIL があれば終了コード 1。

画面（CSS / JS）、HTML の検証、データ検証は共通ツール tools/mock_exam.py（＋ tools/mock_exam.css）にある。
このスクリプトはそれを GH-300 向けに実行するだけ。
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import mock_exam  # noqa: E402

if __name__ == "__main__":
    sys.exit(mock_exam.main())
