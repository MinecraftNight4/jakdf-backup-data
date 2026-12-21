#!/usr/bin/env python3
"""Genera manifest/light_manifest.json: la lista minima de personajes, armas y uniparts que lee la Activity."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "manifest" / "light_manifest.json"


def load(name):
    with open(ROOT / "manifest" / name, encoding="utf-8") as fh:
        return json.load(fh)


def rows(value):
    return list(value.values()) if isinstance(value, dict) else list(value or [])


def get(row, key, default):
    value = row.get(key)
    return default if value is None else value


def valid(entries):
    return [e for e in entries if isinstance(e["uuid"], int)]


def main():
    characters = valid([{
        "uuid": c.get("entry_uuid"),
        "name": get(c, "char_name_base", ""),
        "prefix": get(c, "char_name_pref", ""),
        "rarity": c.get("entry_tier"),
        "damage_type": get(c, "comb_damg_type", []),
        "element": get(c, "comb_damg_elem", []),
        "character_rule": get(c, "character_rule", []),
    } for c in rows(load("manifest_characters.json").get("characters"))])

    weapons = valid([{
        "uuid": w.get("entry_uuid"),
        "name": get(w, "gear_name_full", ""),
        "base": get(w, "gear_name_base", ""),
        "type": get(w, "gear_name_type", ""),
        "tier": w.get("entry_tier"),
    } for w in rows(load("manifest_weapons.json").get("weapons"))])

    parts = load("manifest_uniparts.json")
    uniparts = valid([{
        "uuid": p.get("entry_uuid"),
        "name": get(p, "part_name_full", ""),
        "base": get(p, "part_name_base", ""),
        "type": get(p, "part_name_pref", ""),
        "tier": p.get("entry_tier"),
    } for p in (parts if isinstance(parts, list) else parts.get("unipart_material") or [])])

    if not characters or not weapons:
        raise SystemExit("Manifiesto vacio: no se escribe light_manifest.json")
    text = json.dumps({"characters": characters, "weapons": weapons, "uniparts": uniparts},
                      separators=(",", ":"), ensure_ascii=False)
    OUT.write_text(text, encoding="utf-8")
    print(f"light_manifest.json: {len(characters)} personajes, {len(weapons)} armas, {len(uniparts)} uniparts")


if __name__ == "__main__":
    main()
