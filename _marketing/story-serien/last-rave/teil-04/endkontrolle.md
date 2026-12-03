# Endkontrolle LAST RAVE Teil 4 (Fassung A) – begründete Freigabe, 03.12.2026

videokontrolle.py (über tools/folge.py kontrolle), 54 Schnitte, Soll-Text. Exit 1, alle Befunde geprüft:

| Befund | Prüfung | Entscheidung |
|---|---|---|
| 46 Fremdsilben an Kanten (u. a. „musik musik“, „Untertitelung“, „haar“, „schlaegst du“) | `STORY_TEIL=4 kanten_gegenprobe.py last-rave A`: alle Fragmente der laufenden Zeile oder Sprachspur still (−75 … −240 dBFS) -> Whisper-Halluzination auf Puls/Regen/Sound-Moment. | frei |
| Zeile b12 „Keizer schneidet“ statt „Kai zerschneidet“ (Gegenprobe) | Lautfolge identisch /kaɪ tsɛɐ̯ʃnaɪdət/, Whisper setzt die Wortgrenze falsch. Kein Schnitt in der Zeile, Satz vollständig. | frei |
| „hundertzwanzig“/„hundert“ fehlen | Whisper schreibt Ziffern („120“, „100“). | frei |

Lautheit −14,0 LUFS integriert, LRA 6,1 LU, True Peak −1,5 dBTP, 1080×1920, 30 fps, 70,0 s.
