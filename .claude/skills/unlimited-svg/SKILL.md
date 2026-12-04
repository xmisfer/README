---
name: unlimited-svg
description: Convert a raster image (PNG, JPG, logo, icon, diagram, chart, CAD drawing, photo) into a structured, editable SVG with Baidu's open Unlimited-SVG model. Use for "convert this image to SVG", "vectorize", "trace this logo", "حوّل الصورة SVG", or redrawing an image as vector paths. Needs an NVIDIA GPU; runs locally, not through an API.
---

# Unlimited-SVG: image → editable SVG

Unlimited-SVG (Baidu, MIT license) is a multimodal model built on DeepSeek-OCR
that redraws an image as SVG code. It is a model you run, not a hosted API.
Upstream source, unmodified: `vendor/unlimited-svg/` (read its `README.md`).

- Model: `baidu/Unlimited-SVG` on Hugging Face (also on ModelScope).
- Input is padded to a gray 2048 × 2048 canvas (no tiling); transparency is
  flattened onto white first.
- Output: `output.svg` (and the raw model text in `output.txt`) in the current
  directory. Up to 30,000 new tokens per image.

## Before running: check the hardware

```bash
nvidia-smi
```

It needs x86-64 Linux, an NVIDIA driver and a free BF16-capable GPU. If there is
no GPU (a Claude Code cloud session has none), do not try to run it on CPU.
Tell the user the options instead:

1. Run it on their own GPU machine or a rented GPU, with the steps below.
2. Use the public demo on Hugging Face Spaces (`akhaliq/Unlimited-SVG-ZeroGPU`)
   in a browser. Only with images they are fine uploading to a third party.

Never upload a user's or client's image to an outside service without asking.

## Option A: Transformers (simplest)

```bash
uv venv .venv-svg-hf --python 3.12
uv pip install --python .venv-svg-hf/bin/python \
  torch==2.6.0 torchvision==0.21.0 transformers==4.46.3 tokenizers==0.20.3 \
  safetensors==0.8.0 pillow==13.0.0 einops==0.8.2 addict==2.4.0 \
  easydict==1.14 accelerate==1.16.0 requests==2.34.2 \
  huggingface_hub==0.36.0
CUDA_VISIBLE_DEVICES=0 .venv-svg-hf/bin/python \
  .claude/skills/unlimited-svg/scripts/infer_hf.py /path/to/image.png
```

The first run downloads the weights into the Hugging Face cache. The model is
loaded with `trust_remote_code=True`, so it runs code shipped in the model repo.

## Option B: vLLM server (faster, for many images)

Follow the "vLLM" section of `vendor/unlimited-svg/README.md` exactly: install,
patch the DeepSeek-OCR processor to 2048 × 2048 without cropping, start
`vllm serve` on `127.0.0.1:10000`, then in a second terminal:

```bash
.venv-svg-vllm/bin/python .claude/skills/unlimited-svg/scripts/infer_vllm.py /path/to/image.png
```

Output: `output-vllm.svg` and `output-vllm.txt`.

## Temperature

Both scripts are greedy (deterministic) by default.

- Logos, CAD, diagrams, charts, text: keep it low (0–0.3) for exact geometry.
- Photos and natural scenes: 0.5–0.8 avoids repetition loops. In `infer_hf.py`
  set `do_sample=True` and a `temperature` in `generate`; in `infer_vllm.py`
  change `temperature` in the request.

## After it runs

- If it raises `Incomplete SVG`, the model ran out of tokens or looped; read
  the `.txt` file, then retry with a higher temperature for photos.
- Open the SVG and compare it with the source image before handing it over;
  say plainly where the trace differs (text, thin strokes, colors).
- Keep client images and outputs out of git: this repository is public.
