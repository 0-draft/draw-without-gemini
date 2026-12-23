# Running locally (M1, 16 GB)

**English** | [日本語](local.ja.md)

Researched on 2026-12-24 for a Mac with a base M1 and 16 GB of memory. Facts come from official repos and model cards read through a summarizing tool, which is grade B in [services.md](services.md).

## Speed

**103 seconds per image** on a base M1 with 16 GB, model loading included. That is one run on 2026-12-24 with mflux 0.25.0 and FLUX.2 klein 4B q4, at 1024 px and 4 steps. The 4 steps took 84 seconds. Peak MLX memory was 3.7 GB and the peak footprint of the whole process was 7.2 GB.

<img src="../samples/local-klein-4b.jpg" width="240" alt="Locally generated pigeon with two objects in its beak and a black plug for a tail">

This is the pigeon prompt from [pop-logo.md](pop-logo.md), slightly shortened. The line is lively, but the model missed the instructions: the crayon became two objects, the plug is black instead of yellow and the cord has no loop. Nano Banana 3 got all three right. Use the local model for loose drafts, not for a logo with exact requirements.

```bash
uv tool install --upgrade mflux
mflux-generate-flux2 --model mflux-community/flux2-klein-4b-mflux-q4 --base-model flux2-klein-4b \
  --prompt "..." --steps 4 --width 1024 --height 1024 --seed 42 --compute-precision float16 --output out.png
```

The first run downloads about 4.6 GB. Hugging Face was very slow here, so I fetched [the same model's 4-bit version from ModelScope](https://modelscope.cn/models/mlx-community/FLUX.2-klein-4B-4bit) and passed the folder to `--model`. To use reference images, run `mflux-generate-flux2-edit` with `--image-paths` (not tried).

Measurements by others:

| Machine | Setup | Time per image |
| --- | --- | --- |
| [M3 16 GB](https://github.com/Matthew-Nelson/darkroom-mcp/pull/21) | klein 4B, 1024 px, ComfyUI | 70 to 83 s |
| [M1 Max 64 GB](https://github.com/mflux-community/mflux/issues/817) | klein 4B q4, 1024 px, mflux | 24 to 31 s |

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
