# LAST RAVE Teil 5 „Der Test“ – Produktionslog

## 03.12.2026 (Routine)
- Bilder: 17 auf Kaggle (0 $). Sichtprüfung: 12 durchgefallen – Straßen/Regen/Skyline statt Bunker (Ursache: LR-Stilsatz in folge.py enthielt „rainy night city“), d03 Kai kahl, d06 Logo-Zeichen auf Kopfhörer, d16 „POLICE“-Schrift + Polizisten + Mira lächelt, d02/d13/d14 Bilderrahmen.
- Werkzeug-Fix folge.py: STIL_INNEN/stil_fuer() – Innenszenen (Skript- oder Shot-Feld "innen", Bunker/indoors im Prompt) bekommen einen Bunker-Stilsatz ohne Himmel/Regen/Straße/Rahmen. skript.json "innen": true, d01/d07 (Treppe von außen) "innen": false; 12 Szenen präzisiert (Sicherung skript.json.vor-innen-2026-12-03).
- Nachstapel 12 Bilder auf Kaggle (0 $, 53 min): alle im Bunker. d02/d13/d14 Rahmen lokal beschnitten (Seitenverhältnis gehalten, LANCZOS), d06 Fantasieschrift „fne“ auf der Hörmuschel lokal retuschiert (Inpainting). Alte Fassungen in bilder_v1/ (1. Stapel) bzw. bilder_v2/ (vor Beschnitt/Retusche). Kein --voll, 0 $.
- Stimme: ElevenLabs eleven_v4, 16 Zeilen, 48,1 s.
- Offen: spec, bauen, render, kontrolle, Ablage (Termin 08.12.).

## 04.12.2026 (Routine)
- Länge: erster Bau 60,2 s (< 61 s) -> d11 Pause 0,7 s (Atem anhalten), d17 Halt 4,8 s (Cliffhanger); Bau 62,0 s. Sicherung skript.json.vor-laenge-2026-12-04.
- Sound: Chaos FM Lead-Stack (sounds.py chaosfm_lead_stack, 220 BPM, 5,56 s), Sound-Moment gemessen -6,8 LUFS -> -5,6 dB.
- Foley story-klang Arm B: 6 Ereignisse (ElevenLabs SFX v3).
- Render: 1080x1920, 62,03 s, -14,0 LUFS, True Peak -1,5 dBTP.
- Endkontrolle Exit 1 -> begründet frei: kanten_gegenprobe (STORY_TEIL=5) Exit 0, 37 Fremdsilben = Fragmente eigener Zeilen bzw. Stille, 0 Zeilen mit fremden Wörtern; Soll-Abweichungen nur Schreibweisen (Zahlen, hierbleiben, Lead/Lied); „nicht“ (56,97 s): Sprengung in d16.wav vorhanden (HF 4–11 kHz -37 dB nach -64 dB Verschluss).
- Kontaktbogen geprüft: Endkarte „Teil 6 →“, Sender rot, keine Fremdschrift.
