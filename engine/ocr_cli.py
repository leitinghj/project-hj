# -*- coding: utf-8 -*-
"""OCR 适配器示例：python -m engine.ocr_cli --image engine/samples/wlc_main.jpg"""
from __future__ import annotations

import argparse
import json
import os

from .ocr_adapter import extract_image


def main():
    parser = argparse.ArgumentParser(description="CrossCheck OCR 适配器")
    parser.add_argument("--image", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "samples", "wlc_main.jpg"))
    parser.add_argument("--mode", default=os.getenv("OCR_MODE", "mock"))
    args = parser.parse_args()
    result = extract_image(args.image, args.mode)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()