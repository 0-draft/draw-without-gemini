# Running locally (M1, 16 GB)

**English** | [日本語](local.ja.md)

Researched on 2026-12-24 for a Mac with a base M1 and 16 GB of memory. Facts come from official repos and model cards read through a summarizing tool, which is grade B in [services.md](services.md).

## Speed

**The speed of klein 4B on a base M1 with 16 GB is unmeasured.** I found no published figure, and my own attempt stopped at the download: the connection to Hugging Face was too slow to fetch 4.6 GB. These are the closest measurements. They don't convert to an M1 figure.

| Machine | Setup | Time per image |
| --- | --- | --- |
| [M3 16 GB](https://github.com/Matthew-Nelson/darkroom-mcp/pull/21) | klein 4B, 1024 px, ComfyUI | 70 to 83 s |
| [M1 Max 64 GB](https://github.com/mflux-community/mflux/issues/817) | klein 4B q4, 1024 px, mflux | 24 to 31 s |
| [M1 Air 16 GB](https://github.com/leejet/stable-diffusion.cpp/issues/1145) | Z-Image Q3, resolution not stated, sd.cpp | About 100 s |

To try it, run the following. Each flag is in the official docs, but I haven't run this combination. The first run downloads about 4.6 GB.

```bash
uv tool install --upgrade mflux
mflux-generate-flux2-edit --model flux2-klein-4b --image-paths ref1.png ref2.png \
  --prompt "..." --steps 4 --width 1024 --height 1024 --seed 42 -q 4 --compute-precision float16
```

## Tools

| Tool | Version | Verdict |
| --- | --- | --- |
| [mflux](https://github.com/mflux-community/mflux) | 0.25.0 (2026-12-18), MIT | Use this from the command line |
| [Draw Things](https://drawthings.ai/downloads/) | 26.1123.0 (2026-11-24) | Use this if you want a GUI. Runs the same model |
| [Comfy Desktop](https://github.com/Comfy-Org/Comfy-Desktop/releases) | 1.3 series | Capable but heavy |
| [Ollama](https://github.com/ollama/ollama/releases/tag/v0.32.6) | - | No. Image generation was removed in 0.32.6 |
| [DiffusionBee](https://github.com/divamgupta/diffusionbee-stable-diffusion-ui) | 2.5.3 (2024-08) | No. Not updated since 2024 |
| [ImageCreator API](https://developer.apple.com/news/?id=dz9wvq0r) | - | No. Stops working in macOS 27 |

## Models

| Model | Licence | q4 size | Reference images | Verdict |
| --- | --- | --- | --- | --- |
| [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) | Apache-2.0 | 4.62 GB | Several | First choice |
| Z-Image Turbo | Apache-2.0 | 5.90 GB | No dedicated feature | For images with text. About 3 times slower than klein on an M3 with 16 GB ([measurement](https://github.com/Matthew-Nelson/darkroom-mcp/pull/21)) |
| [FLUX.2 klein 9B](https://huggingface.co/black-forest-labs/FLUX.2-klein-9B/blob/main/LICENSE.md) | Non-commercial | 9.54 GB | Yes | Avoid. Its clauses on commercial use of outputs seem to conflict |
| [Qwen-Image 2.1](https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE) | Non-commercial | - | Yes | Too big for 16 GB |

## Post-processing

- **To SVG**: [vtracer](https://github.com/visioncortex/vtracer) 1.0.0 (MIT / Apache-2.0), which [`scripts/trace_mark.py`](../scripts/trace_mark.py) uses. The Python API changed in 1.0, so `convert_image_to_svg_py` from older articles no longer exists (checked by running it).
- **Background removal**: [rembg](https://github.com/danielgatis/rembg). Its default model, `bria-rmbg`, needs a paid agreement for commercial use, so pass `-m birefnet-general`.
