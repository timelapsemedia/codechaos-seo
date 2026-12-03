# Endkontrolle FROSTFALL Teil 5 (Fassung A) – begründete Freigabe, 03.12.2026

videokontrolle.py (über tools/folge.py kontrolle), Soll-Text. Exit 1, alle Befunde geprüft:

| Befund | Prüfung | Entscheidung |
|---|---|---|
| 32 Fremdsilben an Kanten (u. a. „Untertitelung des ZDF“, „pfarrer“, „musik“) | `STORY_TEIL=5 kanten_gegenprobe.py frostfall A`: alle Fragmente der laufenden Zeile oder Sprachspur still -> Whisper-Halluzination auf Bett/Wind/Foley. | frei |
| Zeile c06 „Lift“ statt „Liv“ (Gegenprobe) | „Liv drückt“: auslautendes /f/ + /d/ verschmelzen, bekannt aus Teil 4 (b02). Kein Schnitt in der Zeile. | frei |
| „Hutkrempel“ statt „Hutkrempe“, „Im Band“ | Gegenprobe der reinen Sprachspur ohne Befund für c08/c13 -> Erkennerfehler im Mix. | frei |
| „neunzehnhundertneunundsiebzig“ fehlt | Whisper schreibt „1979“. | frei |

Lautheit −14,0 LUFS integriert, LRA 6,6 LU, True Peak −1,6 dBTP, 1080×1920, 30 fps, 70,6 s.
