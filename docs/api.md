# Pay-as-you-go APIs

**English** | [日本語](api.ja.md)

Researched on 2026-12-24. Grades are explained in [services.md](services.md).

## Price per image

One output image in the 1024 px class. Input (prompt and reference images) is extra. Monthly cost is the unit price times the number of images.

| Model | Each | 10 | 50 | 200 | Grade |
| --- | --- | --- | --- | --- | --- |
| Cloudflare FLUX.2 klein 4B | About $0.001 (about 95 a day free) | $0 | $0 | $0 | B |
| GPT Image 2.5 medium | $0.01317 | $0.13 | $0.66 | $2.63 | B |
| FLUX 3.1 Image Fast | $0.015 | $0.15 | $0.75 | $3.00 | B |
| FLUX 3.1 Image Quality | $0.03 | $0.30 | $1.50 | $6.00 | B |
| **Gemini Nano Banana 3** | $0.0336 | $0.34 | $1.68 | $6.72 | A |
| Grok Imagine Image 2.0 | $0.04 | $0.40 | $2.00 | $8.00 | B |
| GPT Image 2.6 medium | $0.04347 | $0.43 | $2.17 | $8.69 | B |
| **Recraft V4 Styles Vector (SVG)** | $0.05 | $0.50 | $2.50 | $10.00 | A |
| Ideogram 4.6 medium | $0.06 | $0.60 | $3.00 | $12.00 | B |
| Recraft V4.1 Vector (SVG) | $0.08 | $0.80 | $4.00 | $16.00 | A |

Sources: [Gemini](https://aistudio.google.com/docs/pricing), [OpenAI](https://developers.openai.com/api/docs/guides/image-generation), [BFL](https://bfl.ai/pricing), [Recraft](https://www.recraft.ai/docs/api-reference/pricing), [Ideogram](https://developer.ideogram.ai/v2/ideogram-api/models), [xAI](https://docs.grok.com/docs/pricing), [Cloudflare](https://developers.cloudflare.com/workers-ai/platform/pricing/)

At a few dozen images a month the unit price hardly matters. The minimum top-up and its expiry matter more.

| Service | Minimum | Expires | Grade |
| --- | --- | --- | --- |
| [Gemini](https://aistudio.google.com/docs/billing) | Usually $5 | 12 months | B |
| [OpenAI](https://help.openai.com/en/articles/8264644-setting-up-and-managing-prepaid-api-billing) | $5 | 180 days when bought in Japan | B |
| [Ideogram](https://ideogram.ai/features/api-pricing) | $10 | 365 days | B |
| [Recraft](https://www.recraft.ai/docs/api-reference/pricing) | 1,000 units = $1 | Never | Unit A, expiry B |

## Features that matter for logos

| Feature | Gemini Nano Banana 3 | GPT Image 2.6 | Recraft V4 Styles |
| --- | --- | --- | --- |
| Reference images | 14 (B) | 16 (B) | Builds a style from 1 to 10 (A) |
| Real transparency | `background: "transparent"` (A) | `background: "transparent"` (A) | Background removal API (A) |
| SVG output | `task: "svg_layering"` (A) | `output_format: "svg"`, needs project access (A) | Vector models (A) |
| Watch out for | No free API tier for image models (A) | May ask for organization verification (A) | Colours are only "preferred" (B) |

None of these APIs promises an exact hex match. To get exact colours, convert to SVG with [`scripts/trace_mark.py`](../scripts/trace_mark.py).

Google may use input from the free Gemini API tier to improve its products, but not input from paid use ([terms](https://aistudio.google.com/docs/terms), grade B).

## Quality rankings

Ranks only. These compare general-purpose images, not line-art logos (grade B).

| Ranking | First place | Nano Banana 3 |
| --- | --- | --- |
| [Arena, generation](https://arena.ai/leaderboard/text-to-image) | GPT Image 2.5 Sunburst | 8th |
| [Arena, editing](https://arena.ai/leaderboard/image-edit) | GPT Image 2.5 Sunburst | 5th |
| [Artificial Analysis, generation](https://artificialanalysis.ai/image/leaderboard/text-to-image) | GPT Image 2.6 Sunburst (max, $0.21 an image) | 5th |

## Skip these

Older articles still recommend them, but they are gone or about to go (grade B).

- Imagen 4: shut down on 2026-08-17 ([deprecations](https://aistudio.google.com/docs/deprecations))
- `gemini-2.5-flash-image`: shuts down on 2027-03-15 (same page)
- DALL-E 2 and 3, `gpt-image-1`, `gpt-image-1.5`: already shut down. `gpt-image-2` follows on 2027-02-10 ([deprecations](https://developers.openai.com/api/docs/deprecations))
- Stability AI's image API: ended on 2026-12-10 ([release notes](https://docs.stability.ai/release-notes.md))
