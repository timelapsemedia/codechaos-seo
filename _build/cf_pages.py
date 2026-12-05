"""Cloudflare-Pages-Build: statische Kopie der Website ohne interne Dateien (ersetzt das Jekyll von GitHub Pages).

Seit 05.12.2026 (Umzug GitHub Pages -> Cloudflare Pages, Repos privat). Die Seiten haben kein Front Matter und kein
_config.yml; GitHub-Jekyll hat sie nur 1:1 kopiert und dabei Pfade mit `_` oder `.` am Anfang eines Teils weggelassen.
Genau das macht dieses Skript, dazu zwei Schutzregeln:
  - interne Arbeitsdateien (CLAUDE.md, AGENTS.md, README.md, *.py …) werden NIE ausgeliefert (unter Jekyll war
    CLAUDE.md öffentlich abrufbar),
  - Dateien > 25 MiB lässt Cloudflare Pages nicht zu (developers.cloudflare.com/pages/platform/limits/): sie werden
    ausgelassen und gemeldet; ihr Platz ist der Medien-Host.

Cloudflare-Einstellung: Build-Befehl `python3 <pfad>/cf_pages.py`, Ausgabeordner `_cf_site`.
Lokal prüfen: python cf_pages.py --quelle <repo> --ziel <ordner>
"""
import argparse
import shutil
import sys
from pathlib import Path

GRENZE = 25 * 1024 * 1024
NIE = {"claude.md", "agents.md", "readme.md", "gemini.md", "cname", "gemfile", "gemfile.lock", "package.json",
       "package-lock.json", "node_modules", "vendor"}
NIE_ENDUNG = (".py", ".pyc", ".sh", ".ps1", ".cmd", ".bat", ".env", ".log", ".jsonl", ".bak", "~")


def intern(teile) -> bool:
    if any(t.startswith(("_", ".", "#")) for t in teile):
        return True
    name = teile[-1].lower()
    return name in NIE or any(t.lower() in NIE for t in teile[:-1]) or name.endswith(NIE_ENDUNG)


def bauen(quelle: Path, ziel: Path) -> int:
    if ziel.exists():
        shutil.rmtree(ziel)
    ziel.mkdir(parents=True)
    n = 0
    zu_gross = []
    for p in sorted(quelle.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(quelle)
        if rel.parts[0] == ziel.name or intern(rel.parts):
            continue
        if p.stat().st_size > GRENZE:
            zu_gross.append((rel.as_posix(), p.stat().st_size))
            continue
        z = ziel / rel
        z.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, z)
        n += 1
    print(f"{n} Dateien nach {ziel}")
    for rel, gr in zu_gross:
        print(f"AUSGELASSEN > 25 MiB: {rel} ({gr / 1048576:.1f} MiB) -> Medien-Host")
    if n == 0 or not (ziel / "index.html").exists():
        print("FEHLER: keine index.html in der Ausgabe", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--quelle", default=str(Path(__file__).resolve().parent.parent))
    a.add_argument("--ziel", default=None)
    x = a.parse_args()
    q = Path(x.quelle).resolve()
    sys.exit(bauen(q, Path(x.ziel).resolve() if x.ziel else q / "_cf_site"))
