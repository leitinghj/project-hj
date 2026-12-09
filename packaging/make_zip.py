# -*- coding: utf-8 -*-
"""把 Electron 的 win-unpacked 目录打包为 ZIP 便携版"""
from __future__ import annotations

import os
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent
SRC = BASE / "dist" / "win-unpacked"
OUT = BASE / "dist" / "CrossCheck-Portable-0.1.0-win-x64.zip"


def main():
    if not SRC.exists():
        raise SystemExit(f"打包源目录不存在：{SRC}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    total = 0
    with zipfile.ZipFile(OUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for root, dirs, files in os.walk(SRC):
            for name in files:
                p = Path(root) / name
                z.write(p, p.relative_to(SRC))
                count += 1
                total += p.stat().st_size
    print("ZIP:", OUT)
    print("files:", count, "source bytes:", total, "zip bytes:", OUT.stat().st_size)
    with zipfile.ZipFile(OUT) as z:
        names = set(z.namelist())
        for required in ["CrossCheck.exe", "resources/app.asar", "resources/app/engine", "resources/app/apps/api", "resources/app/apps/web"]:
            print(required, any(n == required or n.startswith(required + "/") for n in names))


if __name__ == "__main__":
    main()