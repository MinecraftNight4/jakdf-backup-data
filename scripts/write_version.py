#!/usr/bin/env python3
"""Escribe version.json con el sha256 de los datos publicos.

La Activity compara estos checksums y no vuelve a bajar un archivo si no cambio.
No incluye una fecha: si los hashes son iguales, el archivo no cambia.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = [
    "date.json",
    "last.json",
    "news/index.json",
    "news/bulletin.html",
    "manifest/light_catalog.json",
    "manifest/light_manifest.json",
    "manifest/manifest_characters.json",
    "manifest/manifest_weapons.json",
    "manifest/manifest_uniparts.json",
    "manifest/service_maxstats.json",
    "wikipedia/manifest_build_suggest.json",
    "app_credit.txt",
    "app_changelog.txt",
]


def main():
    files = {}
    for rel in FILES:
        path = ROOT / rel
        if not path.is_file():
            continue
        files[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    text = json.dumps({"files": files}, indent=2) + "\n"
    (ROOT / "version.json").write_text(text, encoding="utf-8")
    print(f"version.json: {len(files)} files")


if __name__ == "__main__":
    main()
