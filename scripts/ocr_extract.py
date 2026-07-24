#!/usr/bin/env python3
"""Extract voucher numbers from image text using filename hints and OCR.

The script prints a JSON object for PAD to consume.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def extract_from_filename(path: Path, pattern: str) -> str | None:
    match = re.search(pattern, path.stem)
    return match.group(1) if match else None


def normalize_number(value: str, zero_padding: int) -> str:
    return str(int(value)).zfill(zero_padding)


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract voucher number from an image path.")
    parser.add_argument("image_path", type=Path)
    parser.add_argument("--regex", default=r"(?<!\d)(\d{1,6})(?!\d)")
    parser.add_argument("--zero-padding", type=int, default=6)
    args = parser.parse_args()

    result = {
        "image_path": str(args.image_path),
        "voucher_number": None,
        "source": None,
        "confidence": None,
        "detected_text": "",
        "error": None,
    }

    if not args.image_path.exists():
        result["error"] = "Image path does not exist"
        print(json.dumps(result, ensure_ascii=False))
        return 2

    filename_number = extract_from_filename(args.image_path, args.regex)
    if filename_number:
        result["voucher_number"] = normalize_number(filename_number, args.zero_padding)
        result["source"] = "filename"
        result["confidence"] = 1.0
        print(json.dumps(result, ensure_ascii=False))
        return 0

    result["error"] = "OCR engine is not configured in this portable export; install Tesseract/EasyOCR/PaddleOCR and extend this script."
    print(json.dumps(result, ensure_ascii=False))
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
