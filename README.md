# TEAM craft

バスケットボールの戦術を、動く作戦ボードで見て・作って・共有するWebアプリ。

- `index.html` … アプリ本体（1ファイル）。`src/build.py` が生成するので、直接は編集しない
- `api/generate.js` … AIでプレーを作るサーバー側の処理（Vercel Functions、Vercel AI Gateway経由）
- `src/base.html` … 元になるページ（全競技・日本語版）
- `src/cloud.js` … ログイン、クラウド保存、共有リンク、AI作成の画面側コード
- `src/build.py` … `base.html` をバスケ専用・TEAM craft仕様に変換して `index.html` を作る
- `src/config.json` … SupabaseのURLと公開キー

## 変更の流れ

```
python3 src/build.py   # index.html を作り直す
git commit -am "..." && git push   # Vercelが自動で公開
```

## データ（Supabase: team-craft）

- `tc_store` … ユーザーごとのプレーとプレーブック（本人だけ読み書き可）
- `tc_shares` … 共有リンクの中身（`tc_get_share` でIDを知っている人だけ読める）
- `tc_ai_usage` … AI作成の回数（1人1日30回まで。`tc_ai_take`）
