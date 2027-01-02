<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/0-draft/.github/main/images/marks/draw-without-gemini-dark.png"><img alt="" src="https://raw.githubusercontent.com/0-draft/.github/main/images/marks/draw-without-gemini-light.png" width="150" align="right"></picture>

# Draw without Gemini

**English** | [日本語](README.ja.md)

Notes on making project logos and README illustrations after cancelling a paid Gemini plan. Researched on 2026-12-24.

## Short answer

You don't need another subscription. Each job has a free or nearly free tool:

| Job | How | Cost |
| --- | --- | --- |
| Line-art marks and icons | Have Claude Code write the SVG directly | Nothing extra |
| Pop illustrated logos, headers, drawings | The free tier of [Google Flow](https://flow.google.com/) (20 Nano Banana 3 images a day). [Step-by-step guide](docs/pop-logo.md) | Free |
| Scripted generation, real transparency or SVG | `gemini-nano-banana-3` on the Gemini API | About $0.034 per image, prepaid from $5 |
| Images that must stay on your machine, or unlimited tries | mflux with FLUX.2 klein 4B, run locally | Free; 103 s per image on a base M1, and it follows instructions less closely |

- After you cancel, the paid limits last until the end of the billing period. Only those limits go away: Nano Banana itself still works on the free tier and through the API.
- ChatGPT Plus (¥3,000 a month in Japan) isn't worth it for images alone. If you also want it for Codex, `$imagegen` comes with it.
- Don't make logos on Recraft's free plan. Recraft owns those images and they aren't licensed for commercial use.

## What I tried

Claude wrote [`samples/claude-code-envelope.svg`](samples/claude-code-envelope.svg). It follows the style of an existing set of marks: a hand-drawn `#121214` line and one orange `#FF5B14` square. The colours are exact, the background is transparent and the file is under 1 KB.

<picture><source media="(prefers-color-scheme: dark)" srcset="samples/claude-code-envelope-dark.svg"><img src="samples/claude-code-envelope.svg" width="160" alt="Line drawing of an envelope sealed with an orange square"></picture>

I turned 14 existing Gemini marks, 256 px each, into SVG with `trace_mark.py`. By eye, all 14 are almost indistinguishable from the originals, and only the two specified colours remain. The pixel error (RMSE) is 1.8 to 3.7%.

In Google Flow, Nano Banana 3 followed the prompt in [docs/pop-logo.md](docs/pop-logo.md) closely, down to the hanging yellow plug. This was on a paid plan that hadn't run out yet, so the free limits come from the official page, not from use.

Local generation took 103 seconds per image on a base M1 and missed several instructions. See [docs/local.md](docs/local.md).

I have not tried live Gemini API calls, which need a key and payment.

## Scripts

```bash
# Turn a two-colour line PNG into a transparent SVG with exact hex colours
uv run scripts/trace_mark.py mark.png mark.svg

# Generate with the Gemini API. --dry-run prints the request and sends nothing
export GEMINI_API_KEY=...
uv run scripts/generate.py "prompt" -o mark.png --ref a.png --ref b.png --transparent
uv run scripts/generate.py "prompt" -o mark.svg

# Check the transparency of a finished logo and write every size
scripts/finish_logo.sh downloaded.png out/logo
```

`generate.py` follows the official docs and has been tested against a local stub server, not yet against the real API.

## Details

- [docs/pop-logo.md](docs/pop-logo.md): making a pop illustrated logo in Flow, with finished prompts
- [docs/services.md](docs/services.md): what survives the cancellation, and how the apps and subscriptions compare
- [docs/api.md](docs/api.md): API prices, features and shutdown dates
- [docs/local.md](docs/local.md): what runs on an M1 with 16 GB

Prices and limits change quickly. Check the linked official page before you pay.

## License

Code is [MIT](LICENSE). Text and images are [CC BY 4.0](LICENSE-CONTENT).
