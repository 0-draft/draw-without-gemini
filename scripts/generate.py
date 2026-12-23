# /// script
# requires-python = ">=3.10"
# ///
"""Generate one image with the Gemini API (pay as you go, no Google AI plan needed).

    export GEMINI_API_KEY=...
    uv run scripts/generate.py "prompt" -o out.png
    uv run scripts/generate.py "prompt" -o mark.png --ref a.png --ref b.png --transparent
    uv run scripts/generate.py "prompt" -o mark.svg            # layered SVG + mark.preview.png
    uv run scripts/generate.py "prompt" -o out.png --dry-run   # show the request, send nothing

Docs: https://aistudio.google.com/docs/image-generation
"""

import argparse
import base64
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "gemini-nano-banana-3"
USD = {"1K": 0.0336, "2K": 0.0504, "4K": 0.113}  # output only, read 2026-12-24


def build(a):
    content = [{"type": "text", "text": a.prompt}]
    for ref in a.ref:
        mime = mimetypes.guess_type(ref.name)[0] or "image/png"
        content.append({"type": "image", "mime_type": mime, "data": base64.b64encode(ref.read_bytes()).decode()})
    fmt = {"type": "image", "aspect_ratio": a.aspect, "image_size": a.size}
    body = {"model": MODEL, "input": content, "response_format": fmt}
    if a.out.suffix == ".svg":
        body["response_modalities"] = ["text", "image"]
        body["generation_config"] = {"image_config": {"task": "svg_layering"}, "thinking_level": "medium"}
    elif a.transparent:
        fmt["background"] = "transparent"
    return body


def images(reply):
    for step in reply.get("steps", []):
        if step.get("type") == "model_output":
            for item in step.get("content", []):
                if item.get("type") == "image" and item.get("data"):
                    yield item.get("mime_type") or "", base64.b64decode(item["data"])


def save(reply, out):
    """Write the last image of the wanted kind; for SVG also keep the PNG preview."""
    found = list(images(reply))
    vector = [d for m, d in found if "svg" in m]
    raster = [(m, d) for m, d in found if "svg" not in m]
    written = []
    if out.suffix == ".svg":
        if vector:
            out.write_bytes(vector[-1])
            written.append(out)
        if raster:
            preview = out.with_suffix(".preview" + (mimetypes.guess_extension(raster[-1][0]) or ".png"))
            preview.write_bytes(raster[-1][1])
            written.append(preview)
    elif raster:
        # the API may answer with JPEG; name the file after what it really is
        out = out.with_suffix(mimetypes.guess_extension(raster[-1][0]) or out.suffix)
        out.write_bytes(raster[-1][1])
        written.append(out)
    return written


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("prompt")
    p.add_argument("-o", "--out", type=Path, required=True)
    p.add_argument("--ref", type=Path, action="append", default=[], help="reference image, repeatable (max 14)")
    p.add_argument("--transparent", action="store_true", help="real alpha channel (PNG)")
    p.add_argument("--aspect", default="1:1")
    p.add_argument("--size", choices=USD, default="1K")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    if len(a.ref) > 14:
        p.error("at most 14 reference images")

    body = build(a)
    extra = "input and SVG text tokens" if a.out.suffix == ".svg" else "input tokens"
    print(f"{MODEL} {a.size}: about ${USD[a.size]} plus {extra}", file=sys.stderr)
    if a.dry_run:
        for item in body["input"]:
            if "data" in item:
                item["data"] = f"<{len(item['data'])} base64 chars>"
        print(json.dumps(body, indent=2, ensure_ascii=False))
        return

    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("GEMINI_API_KEY is not set (create one at https://aistudio.google.com/api-keys)")
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"x-goog-api-key": key, "Content-Type": "application/json", "Api-Revision": "2026-05-20"},
    )
    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            reply = json.load(response)
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:2000]}")

    written = save(reply, a.out)
    for path in written:
        print(path)
    if a.out.suffix == ".svg" and a.out not in written:
        sys.exit("the reply had no SVG in it")
    if not written:
        sys.exit(f"the reply had no image in it: {json.dumps(reply)[:1000]}")


if __name__ == "__main__":
    main()
