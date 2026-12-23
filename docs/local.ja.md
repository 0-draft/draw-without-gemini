# ローカル生成 (M1 / 16GB)

[English](local.md) | **日本語**

2026-12-24 調査。M1 (無印)、メモリ 16GB の Mac を前提にしている。公式 repo やモデルカードを要約ツール経由で読んだもので、[services.ja.md](services.ja.md) の確度 B にあたる。

## 速度

**無印 M1 / 16GB での klein 4B の速度は未計測。** 公開された計測も見つからず、自分で測ろうとしたが、モデル配布元 (Hugging Face) からの回線が遅く 4.6GB を落とせなかった。近い条件の計測は次のとおりで、M1 の値に換算はできない。

| 機種 | 条件 | 1 枚の時間 |
| --- | --- | --- |
| [M3 16GB](https://github.com/Matthew-Nelson/darkroom-mcp/pull/21) | klein 4B、1024px、ComfyUI | 70〜83 秒 |
| [M1 Max 64GB](https://github.com/mflux-community/mflux/issues/817) | klein 4B q4、1024px、mflux | 24〜31 秒 |
| [M1 Air 16GB](https://github.com/leejet/stable-diffusion.cpp/issues/1145) | Z-Image Q3、解像度不明、sd.cpp | 約 100 秒 |

試すときのコマンド (フラグは公式ドキュメントにあるもの、この組み合わせは未実行)。初回に約 4.6GB を落とす。

```bash
uv tool install --upgrade mflux
mflux-generate-flux2-edit --model flux2-klein-4b --image-paths ref1.png ref2.png \
  --prompt "..." --steps 4 --width 1024 --height 1024 --seed 42 -q 4 --compute-precision float16
```

## 使うもの

| ツール | 版 | 判定 |
| --- | --- | --- |
| [mflux](https://github.com/mflux-community/mflux) | 0.25.0 (2026-12-18)、MIT | CLI ならこれ |
| [Draw Things](https://drawthings.ai/downloads/) | 26.1123.0 (2026-11-24) | GUI ならこれ。同じモデルが動く |
| [Comfy Desktop](https://github.com/Comfy-Org/Comfy-Desktop/releases) | 1.3 系 | 多機能だが重い |
| [Ollama](https://github.com/ollama/ollama/releases/tag/v0.32.6) | - | 不可。0.32.6 で画像生成が外された |
| [DiffusionBee](https://github.com/divamgupta/diffusionbee-stable-diffusion-ui) | 2.5.3 (2024-08) | 不可。2024 年で更新が止まっている |
| [ImageCreator API](https://developer.apple.com/news/?id=dz9wvq0r) | - | 不可。macOS 27 から動かない |

## モデル

| モデル | ライセンス | q4 サイズ | 参照画像 | 判定 |
| --- | --- | --- | --- | --- |
| [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) | Apache-2.0 | 4.62GB | 複数枚可 | 第一候補 |
| Z-Image Turbo | Apache-2.0 | 5.90GB | 専用機能なし | 文字を入れたいとき。M3 16GB では klein の約 3 倍遅い ([計測](https://github.com/Matthew-Nelson/darkroom-mcp/pull/21)) |
| [FLUX.2 klein 9B](https://huggingface.co/black-forest-labs/FLUX.2-klein-9B/blob/main/LICENSE.md) | 非商用 | 9.54GB | 可 | 避ける。出力の商用可否の条文が食い違って見える |
| [Qwen-Image 2.1](https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE) | 非商用 | - | 可 | 16GB では無理 |

## 後処理

- **SVG 化**: [vtracer](https://github.com/visioncortex/vtracer) 1.0.0 (MIT / Apache-2.0)。[`scripts/trace_mark.py`](../scripts/trace_mark.py) が使っている。1.0 で Python API が変わったので、古い記事の `convert_image_to_svg_py` は動かない (実機で確認)。
- **背景除去**: [rembg](https://github.com/danielgatis/rembg)。既定モデルの `bria-rmbg` は商用だと有償契約が要るので、`-m birefnet-general` を明示する。
