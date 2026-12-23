# アプリ・サブスクの比較

[English](services.md) | **日本語**

2026-12-24 調査。確度の印は次のとおり。

- **A**: 公式ページの原文を直接取って照合した
- **B**: 公式ページを要約ツール経由で読んだ (原文の目視ではない)
- **C**: 検索結果の抜粋、または第三者の記事だけ

## Google を解約したあとに残るもの

| もの | 解約後 | 確度 |
| --- | --- | --- |
| 有料特典 | 請求期間の終わりまで使える ([ヘルプ](https://support.google.com/googleone/answer/9056360?hl=en)) | A |
| Google Flow | 無料で使える。Nano Banana 3 が 1K で 20 枚/日、Nano Banana 2.1 と 2 Lite が合算 400 枚/日、2K アップスケール 200 回/日。画像は 0 クレジット ([上限表](https://support.google.com/flow/answer/16729550?hl=en)) | A |
| Flow の SVG Editor / Image Extract | プランなしでは不可 (同上) | A |
| Flow の日本提供 | 対応国。日本で買えないのは追加の AI クレジットだけ ([対応国](https://support.google.com/flow/answer/16353544?hl=en)) | A |
| Gemini アプリ | 無料枠でも Nano Banana 3 を使える。枚数は非公表 ([上限](https://support.google.com/gemini/answer/16275805?hl=en)) | B |
| Gemini API | サブスクとは別建て。詳細は [api.ja.md](api.ja.md) | A |

Google One の「解約」ではなくサービス自体の「削除」をすると、期間が残っていても即終了することがある ([規約](https://one.google.com/terms-of-service)、確度 B)。

Google の画像には不可視の透かし SynthID が必ず入る。Flow の可視透かしは切り替えられる ([ヘルプ](https://support.google.com/flow/answer/16353333?hl=en)、確度 B)。

## 他サービス

| サービス | 無料枠 | 最安の有料 | 無料枠の権利 | SVG | 確度 |
| --- | --- | --- | --- | --- | --- |
| [ChatGPT](https://chatgpt.com/ja-JP/pricing/) | あり。枚数は非公表 | Go ¥1,400、Plus ¥3,000 | 出力は自分のもの | 記載なし | B |
| [Recraft](https://www.recraft.ai/pricing) | 100 クレジット/月 | Basic $12/月 | **Recraft の所有、公開、商用不可** | 可 | 権利は A、他は B |
| [Ideogram](https://docs.ideogram.ai/plans-and-pricing/available-plans) | 新規は 0 | 前払い $10 から | 商用可、プランなしは公開 | 可 | B |
| [Adobe Firefly](https://www.adobe.com/jp/products/firefly/plans.html) | あり。数は非公表 | Standard ¥1,580 | Firefly モデルは商用可 | 未確認 | B |
| [Canva](https://www.canva.com/ja_jp/pricing/) | あり。数は非公表 | Pro ¥1,180 | 商用可 | 有料のみ | B、権利は C |
| [Bing Image Creator](https://www.bing.com/images/create/help) | 高速 15 回/日 | 未確認 | 商用可否の明記なし、可視透かしあり | 未確認 | B |
| [Krea](https://www.krea.ai/pricing) | 100 units/日 | Basic $9 | 公式内で記述が矛盾 | 未確認 | B |
| [Midjourney](https://www.midjourney.com/pricing) | Web はなし | Basic $10 | 有料は商用可 | 未確認 | C |
| [Leonardo](https://www.leonardo.ai/pricing) | 150 トークン/日 | Essential $12 | 公開、非独占ライセンス | 未確認 | C |
| Grok、Meta AI | あり。数は非公表 | 未確認 | 未確認 | 未確認 | C |
| [Claude](https://support.claude.com/en/articles/9002504-can-claude-produce-images) | 画像生成なし | - | - | コードとして書ける | B |

公開リポのロゴに **Recraft の無料枠と個人版 Copilot は使わない**。前者は所有権が Recraft、後者は [規約](https://www.microsoft.com/en-us/microsoft-copilot/for-individuals/termsofuse) が個人利用に限っている (確度 B)。

## Codex CLI で作る

ChatGPT Plus 以上なら Codex の中で画像を作れる ([使い方](https://learn.chatgpt.com/docs/image-generation)、[料金](https://learn.chatgpt.com/docs/pricing)、確度 A)。

```bash
codex -i ref1.png '$imagegen Draw a project mark in the same style as the attached image: ...'
```

- モデルは `gpt-image-2`。通常の Codex 枠を、画像なしのターンの平均 3〜5 倍で消費する。
- Free は不可と明記されている。Go は対応表に列がなく、使えるか未確認。
- API キーでログインしている場合は API 料金になる。
