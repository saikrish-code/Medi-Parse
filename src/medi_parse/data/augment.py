"""Simulate a bad scan: rotation, lower resolution, blur and sensor noise."""

import random

import numpy as np
from PIL import Image, ImageFilter


def sample_params(rng: random.Random) -> dict[str, float]:
    return {
        "scale": round(rng.uniform(0.5, 0.75), 3),  # 150 DPI becomes about 75-112 DPI
        "angle": round(rng.uniform(-3.0, 3.0), 3),
        "blur_radius": round(rng.uniform(0.3, 0.9), 3),
        "noise_sigma": round(rng.uniform(5.0, 18.0), 3),
    }


def augment(image: Image.Image, params: dict[str, float], seed: int) -> Image.Image:
    image = image.convert("L")
    image = image.rotate(params["angle"], resample=Image.BICUBIC, expand=True, fillcolor=255)
    size = (round(image.width * params["scale"]), round(image.height * params["scale"]))
    image = image.resize(size, Image.BILINEAR)
    image = image.filter(ImageFilter.GaussianBlur(params["blur_radius"]))
    pixels = np.asarray(image, dtype=np.float32)
    pixels = pixels + np.random.default_rng(seed).normal(0, params["noise_sigma"], pixels.shape)
    return Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8)).convert("RGB")
