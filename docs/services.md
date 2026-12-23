# Apps and subscriptions

**English** | [日本語](services.ja.md)

Researched on 2026-12-24. The grade says how each fact was checked:

- **A**: checked against the raw text of the official page
- **B**: official page read through a summarizing tool, not word for word
- **C**: search excerpt or third-party article only

## What survives cancelling the Google plan

| Item | After cancelling | Grade |
| --- | --- | --- |
| Paid benefits | Last until the end of the billing period ([help](https://support.google.com/googleone/answer/9056360?hl=en)) | A |
| Google Flow | Free: 20 Nano Banana 3 images a day at 1K, 400 a day across Nano Banana 2.1 and 2 Lite, 200 upscales to 2K a day. Images cost 0 credits ([limits](https://support.google.com/flow/answer/16729550?hl=en)) | A |
| Flow's SVG Editor and Image Extract | Not available without a plan (same page) | A |
| Flow in Japan | Supported. Only extra AI credits can't be bought there ([countries](https://support.google.com/flow/answer/16353544?hl=en)) | A |
| Gemini app | Nano Banana 3 works on the free tier; the number of images isn't published ([limits](https://support.google.com/gemini/answer/16275805?hl=en)) | B |
| Gemini API | Separate from the subscription. See [api.md](api.md) | A |

Deleting the Google One service, as opposed to cancelling the plan, can end access at once even with time left ([terms](https://one.google.com/terms-of-service), grade B).

Every Google image carries SynthID, an invisible watermark. Flow's visible watermark can be switched off ([help](https://support.google.com/flow/answer/16353333?hl=en), grade B).

## Other services

Prices in yen are the Japanese ones.

| Service | Free tier | Cheapest paid | Rights on the free tier | SVG | Grade |
| --- | --- | --- | --- | --- | --- |
| [ChatGPT](https://chatgpt.com/ja-JP/pricing/) | Yes, amount not published | Go ¥1,400, Plus ¥3,000 | Output is yours | Not mentioned | B |
| [Recraft](https://www.recraft.ai/pricing) | 100 credits a month | Basic $12 a month | **Owned by Recraft, public, no commercial use** | Yes | Rights A, rest B |
| [Ideogram](https://docs.ideogram.ai/plans-and-pricing/available-plans) | None for new accounts | Prepaid from $10 | Commercial use allowed; public without a plan | Yes | B |
| [Adobe Firefly](https://www.adobe.com/jp/products/firefly/plans.html) | Yes, amount not published | Standard ¥1,580 | Commercial use allowed for Firefly models | Unconfirmed | B |
| [Canva](https://www.canva.com/ja_jp/pricing/) | Yes, amount not published | Pro ¥1,180 | Commercial use allowed | Paid only | B, rights C |
| [Bing Image Creator](https://www.bing.com/images/create/help) | 15 fast creations a day | Unconfirmed | Commercial use not addressed; visible watermark | Unconfirmed | B |
| [Krea](https://www.krea.ai/pricing) | 100 units a day | Basic $9 | Official page contradicts itself | Unconfirmed | B |
| [Midjourney](https://www.midjourney.com/pricing) | None on the web | Basic $10 | Commercial use allowed on paid plans | Unconfirmed | C |
| [Leonardo](https://www.leonardo.ai/pricing) | 150 tokens a day | Essential $12 | Public, non-exclusive licence | Unconfirmed | C |
| Grok, Meta AI | Yes, amount not published | Unconfirmed | Unconfirmed | Unconfirmed | C |
| [Claude](https://support.claude.com/en/articles/9002504-can-claude-produce-images) | No image generation | - | - | Writes it as code | B |

For a public repo's logo, **avoid Recraft's free plan and the consumer version of Copilot**. Recraft owns the free images, and Copilot's [terms](https://www.microsoft.com/en-us/microsoft-copilot/for-individuals/termsofuse) limit it to personal use (grade B).

## Images from Codex CLI

With ChatGPT Plus or higher, Codex can generate images ([how to](https://learn.chatgpt.com/docs/image-generation), [pricing](https://learn.chatgpt.com/docs/pricing), grade A).

```bash
codex -i ref1.png '$imagegen Draw a project mark in the same style as the attached image: ...'
```

- It uses `gpt-image-2` and draws on the normal Codex allowance, 3 to 5 times as fast on average as a similar turn without an image.
- The Free plan is explicitly excluded. Go has no column in the feature table, so whether it works there is unconfirmed.
- If you sign in to Codex with an API key, API prices apply.
