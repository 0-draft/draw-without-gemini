<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/0-draft/.github/main/images/marks/draw-without-gemini-dark.png"><img alt="" src="https://raw.githubusercontent.com/0-draft/.github/main/images/marks/draw-without-gemini-light.png" width="150" align="right"></picture>

# Gemini 解約後の画像生成

[English](README.md) | **日本語**

有料の Gemini を解約したあと、プロジェクトのロゴや README の挿絵をどう作るかの調査。2026-12-24 時点。

## 結論

新しいサブスクは要らない。用途ごとに、無料かほぼ無料の方法がある。

| 作るもの | 方法 | 費用 |
| --- | --- | --- |
| 線画のマーク、アイコン | Claude Code に SVG を直接書かせる | 追加 0 円 |
| ポップなイラストのロゴ、ヘッダー、挿絵 | [Google Flow](https://flow.google.com/) の無料枠 (Nano Banana 3 が 20 枚/日)。[手順](docs/pop-logo.ja.md) | 0 円 |
| スクリプトから自動で作る、本物の透過や SVG が要る | Gemini API の `gemini-nano-banana-3` | 1 枚 約 $0.034、前払い $5 から |
| 外に出したくない、回数を気にせず試したい | ローカルの mflux + FLUX.2 klein 4B | 0 円。無印 M1 で 1 枚 103 秒、細かい指示は外しやすい |

- 解約しても、請求期間の終わりまでは有料枠が使える。使えなくなるのは有料の上限だけで、Nano Banana 自体は無料枠でも API でも使える。
- ChatGPT Plus (¥3,000/月) は画像だけが目的なら要らない。Codex など他の用途でも使うなら、`$imagegen` が付いてくる。
- Recraft の無料枠はロゴに使わない。画像の所有権が Recraft 側にあり、商用不可。

## 試した結果

Claude に [`samples/claude-code-envelope.svg`](samples/claude-code-envelope.svg) を書かせた。黒 `#121214` の手描き風の線とオレンジ `#FF5B14` の四角という既存マークの画風に合わせた。色は指定どおりで透過、サイズは 1KB 未満。

<picture><source media="(prefers-color-scheme: dark)" srcset="samples/claude-code-envelope-dark.svg"><img src="samples/claude-code-envelope.svg" width="160" alt="オレンジの四角で封をした封筒の線画"></picture>

Gemini で作った 256px のマーク 14 個を、`trace_mark.py` で SVG にした。14 個とも目視で元絵とほぼ区別がつかず、色は指定の 2 色だけになった。画素の誤差 (RMSE) は 1.8〜3.7%。

Google Flow では、[docs/pop-logo.ja.md](docs/pop-logo.ja.md) のプロンプトで、Nano Banana 3 はぶら下がった黄色いプラグまで指示どおりに描いた。期限が残っている有料プランで試したので、無料枠の枚数は公式ページの値であり、使って確かめたものではない。

ローカル生成は、無印 M1 で 1 枚 103 秒かかり、指示をいくつか外した。[docs/local.ja.md](docs/local.ja.md) を参照。

Gemini API の本番呼び出しは、キーと課金が要るので試していない。

## スクリプト

```bash
# 2 色の線画 PNG を、HEX がぴったり合った透過 SVG にする
uv run scripts/trace_mark.py mark.png mark.svg

# Gemini API で作る。--dry-run なら送信せず中身だけ見られる
export GEMINI_API_KEY=...
uv run scripts/generate.py "prompt" -o mark.png --ref a.png --ref b.png --transparent
uv run scripts/generate.py "prompt" -o mark.svg

# 完成したロゴの透過を確かめ、各サイズを書き出す
scripts/finish_logo.sh downloaded.png out/logo
```

`generate.py` は公式ドキュメントの仕様に沿って書き、手元の疑似サーバーで動作を確かめた。本物の API ではまだ動かしていない。

## 詳細

- [docs/pop-logo.ja.md](docs/pop-logo.ja.md): Flow でポップなロゴを作る手順と、完成済みのプロンプト
- [docs/services.ja.md](docs/services.ja.md): 解約後に残るもの、アプリとサブスクの比較
- [docs/api.ja.md](docs/api.ja.md): API の値段、機能、廃止予定
- [docs/local.ja.md](docs/local.ja.md): M1 / 16GB で動くもの

値段と上限はすぐ変わる。申し込む前に、リンク先の公式ページで確認する。

## ライセンス

コードは [MIT](LICENSE)、文章と画像は [CC BY 4.0](LICENSE-CONTENT)。
