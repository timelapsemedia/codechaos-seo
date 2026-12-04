# FROSTFALL Teil 6 „Trocken und gefroren“ – Produktionslog

## 01.–04.12.2026 (Routine)
- Skript: Claude nach Staffelplan (Zwischenspiel trocken gegen gefroren als Handlung), Hook A (Ereignis), ~68 s, pruefe-skript 0 Befunde. Vorschau 01.12., ohne Einwand -> frei.
- Sound: Rimehall „Northern Void“ (frost 75, mix 60) über drei Klänge je trocken/gefroren, RMS-angeglichen: Frostfret „Frostbitten Tremolo DI“ Dm-Akkord, Hoarfell „Raw Blast Kit“ Snare, Chaos FM „Phrygian Bell Stab“ D4 (sounds.py rimehall_trocken_gefroren). Sound-Moment gemessen -16,3 LUFS -> -0,3 dB.
- Bilder: 1. Kaggle-Stapel 16 Bilder (0 $). Sichtprüfung: 11 durchgefallen – Bandmaschine ohne Referenz als Plattenspieler/Radio/Lautsprecher (d03, d04, d14, d15, d17, d19), d08 Haus statt Kirche, d09 Stick durch die Trommel + Lautsprecher, d11 zweiter Schal + Wald, d18 glühende Augen, d06 5 statt 6 Saiten.
- Korrektur: maschinenlastige Shots auf figur „maschine“ (Referenz FF1 f01) umgestellt (d15, d17, d19), übrige Prompts mit genauer Maschinenbeschreibung (zwei Kupferspulen nebeneinander, gelbe VU-Meter, „no turntable/record player/radio/loudspeaker“). Sicherung skript.json.vor-nachstapel-2026-12-04; alte Bilder in bilder_v1/.
- 2. Kaggle-Stapel 11 Bilder (0 $, 52 min): 8 bestanden. d14 (wieder Plattenspieler + zweiter Schal) und d18 (wieder glühende Augen) nach 2 Versuchen mit --voll auf Modal (je 0,12 $, zusammen 0,24 $, Gratisguthaben) – beide bestanden (d14 ohne Maschine im Bild, Instrumente in einer Reihe). Fassungen vor --voll/Retusche in bilder_v2/.
- Lokale Retusche (OpenCV-Inpainting, nur Pixel dunkler als die Fläche): d03/d04 Fantasieschrift auf den gelben Typenschildern entfernt, d15 Skala/Zeiger auf dem Trommelfell entfernt (leichtes Korn zurückgelegt).
- d08 zeigt ein Holzhaus statt der Kirche (zweimal); Erzählung trägt trotzdem (Liv trägt die Snare durch den Schnee), freigegeben.
- Overlay d17: „1979“ handschriftlich auf dem leeren Spulenetikett (x 455, y 835, Größe 110).
- Higgsfield-Clip folge_06 (frostfall_f06_clip) abgelehnt: fotoreale Kupferdraht-Spule statt Tonband, bricht den Ölmalerei-Stil; Sound-Moment d15 bleibt Ken-Burns. Veo-Eingang: kein Clip für Teil 6.
- Stimme: ElevenLabs eleven_v4, 15 Zeilen, 52,3 s.
- Foley story-klang: Arm A -> ohne ElevenLabs-Klang.
- Bau 66,8 s; Kontaktbogen/Endbild: Endkarte „Teil 7 →“ deckte das Cliffhanger-Wort „Livs Namen.“ zu (Endkarte fest 1,6 s nach Shotbeginn). Werkzeug-Fix folge_build.py: Endkarte frühestens 0,35 s nach Ende der letzten Zeile, letzter Shot hält danach ≥ 1,4 s. Neubau 68,2 s.
- Render: 1080x1920, 68,23 s, -14,1 LUFS, True Peak -1,5 dBTP.
- Endkontrolle Exit 1 -> begründet frei: Plosive „macht.“/„Band.“ in d03.wav/d14.wav vorhanden (HF -69 -> -34 dB bzw. -73 -> -33 dB); kanten_gegenprobe meldet d05 „geht“ statt „gibt“ und d08 „näher“ statt „Snare“ – Whisper large-v3 auf den Einzeldateien hört beide exakt richtig (mit und ohne Prompt) -> Fehlhören unter Musik; „Seiten“/„Saiten“ und Jahreszahl nur Schreibweise.
