# 従量課金 API の比較

[English](api.md) | **日本語**

2026-12-24 調査。確度の印は [services.ja.md](services.ja.md) と同じ。

## 1 枚あたりの値段

1024px 級の出力 1 枚。入力 (プロンプト、参照画像) の料金は別。月額は単価 × 枚数。

| モデル | 単価 | 10 枚 | 50 枚 | 200 枚 | 確度 |
| --- | --- | --- | --- | --- | --- |
| Cloudflare FLUX.2 klein 4B | 約 $0.001 (無料枠 約 95 枚/日) | $0 | $0 | $0 | B |
| GPT Image 2.5 medium | $0.01317 | $0.13 | $0.66 | $2.63 | B |
| FLUX 3.1 Image Fast | $0.015 | $0.15 | $0.75 | $3.00 | B |
| FLUX 3.1 Image Quality | $0.03 | $0.30 | $1.50 | $6.00 | B |
| **Gemini Nano Banana 3** | $0.0336 | $0.34 | $1.68 | $6.72 | A |
| Grok Imagine Image 2.0 | $0.04 | $0.40 | $2.00 | $8.00 | B |
| GPT Image 2.6 medium | $0.04347 | $0.43 | $2.17 | $8.69 | B |
| **Recraft V4 Styles Vector (SVG)** | $0.05 | $0.50 | $2.50 | $10.00 | A |
| Ideogram 4.6 medium | $0.06 | $0.60 | $3.00 | $12.00 | B |
| Recraft V4.1 Vector (SVG) | $0.08 | $0.80 | $4.00 | $16.00 | A |

出典: [Gemini](https://aistudio.google.com/docs/pricing)、[OpenAI](https://developers.openai.com/api/docs/guides/image-generation)、[BFL](https://bfl.ai/pricing)、[Recraft](https://www.recraft.ai/docs/api-reference/pricing)、[Ideogram](https://developer.ideogram.ai/v2/ideogram-api/models)、[xAI](https://docs.grok.com/docs/pricing)、[Cloudflare](https://developers.cloudflare.com/workers-ai/platform/pricing/)

月数十枚なら単価の差は誤差で、前払いの最低額と失効のほうが効く。

| サービス | 最低額 | 失効 | 確度 |
| --- | --- | --- | --- |
| [Gemini](https://aistudio.google.com/docs/billing) | 通常 $5 | 12 か月 | B |
| [OpenAI](https://help.openai.com/en/articles/8264644-setting-up-and-managing-prepaid-api-billing) | $5 | 日本での購入は 180 日 | B |
| [Ideogram](https://ideogram.ai/features/api-pricing) | $10 | 365 日 | B |
| [Recraft](https://www.recraft.ai/docs/api-reference/pricing) | 1,000 units = $1 | なし | 単位は A、失効は B |

## ロゴに要る機能

| 機能 | Gemini Nano Banana 3 | GPT Image 2.6 | Recraft V4 Styles |
| --- | --- | --- | --- |
| 参照画像 | 14 枚 (B) | 16 枚 (B) | 1〜10 枚から style を作る (A) |
| 本物の透過 | `background: "transparent"` (A) | `background: "transparent"` (A) | 背景除去 API (A) |
| SVG 出力 | `task: "svg_layering"` (A) | `output_format: "svg"`、アクセス権が要る (A) | ベクター版モデル (A) |
| 注意 | 画像モデルに API 無料枠なし (A) | 本人確認を求められることがある (A) | 色指定は「優先色」扱い (B) |

どの API も HEX の完全一致は保証していない。色をきっちり合わせるなら [`scripts/trace_mark.py`](../scripts/trace_mark.py) で SVG にする。

Gemini は無料枠の入力が製品改善に使われるが、有料利用では使われない ([規約](https://aistudio.google.com/docs/terms)、確度 B)。

## 品質ランキング

順位だけ載せる。線画ロゴの評価ではなく、汎用画像の人気投票に近い (確度 B)。

| ランキング | 1 位 | Nano Banana 3 |
| --- | --- | --- |
| [Arena 生成](https://arena.ai/leaderboard/text-to-image) | GPT Image 2.5 Sunburst | 8 位 |
| [Arena 編集](https://arena.ai/leaderboard/image-edit) | GPT Image 2.5 Sunburst | 5 位 |
| [Artificial Analysis 生成](https://artificialanalysis.ai/image/leaderboard/text-to-image) | GPT Image 2.6 Sunburst (max、1 枚 $0.21) | 5 位 |

## 選ばないほうがいいもの

古い記事がまだ勧めているが、もう使えないか、じきに止まる (確度 B)。

- Imagen 4: 2026-08-17 に停止済み ([廃止一覧](https://aistudio.google.com/docs/deprecations))
- `gemini-2.5-flash-image`: 2027-03-15 停止予定 (同上)
- DALL-E 2/3、`gpt-image-1`、`gpt-image-1.5`: 停止済み。`gpt-image-2` は 2027-02-10 停止予定 ([廃止一覧](https://developers.openai.com/api/docs/deprecations))
- Stability AI の画像 API: 2026-12-10 に終了 ([リリースノート](https://docs.stability.ai/release-notes.md))
