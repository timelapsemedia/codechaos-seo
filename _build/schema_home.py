# Erzeugt den JSON-LD-@graph der Startseite (index.html) neu; die FAQPage (aus den sichtbaren FAQ) seit 11.11.2026 auf /faq/.
# Aufruf aus dem Repo-Root: python3 _build/schema_home.py
import re, json, html, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p=os.path.join(ROOT,'index.html'); s=open(p,encoding='utf-8').read()
# dateModified = echtes letztes Inhaltsdatum der Startseite (geo.py / seiten_datum.json, gesetzt von build_pages.py)
DATUM=json.load(open(os.path.join(ROOT,'_build','seiten_datum.json'),encoding='utf-8'))['/']['datum']
B='https://codechaos-official.de'
# --- FAQ from visible HTML: seit 11.11.2026 (Grok #67) auf /faq/, FAQPage wird dort geschrieben ---
faq=[]
pf=os.path.join(ROOT,'faq','index.html'); sf=open(pf,encoding='utf-8').read()
ohne_geo=re.sub(r'<!--geo:(\w+)-->.*?<!--/geo:\1-->','',sf,flags=re.S)  # Inhaltsverzeichnis (<details>) nicht als FAQ lesen
for q,a in re.findall(r'<details[^>]*>\s*<summary[^>]*>\s*(.*?)\s*<span[^>]*>\+</span>\s*</summary>\s*<div[^>]*>\s*<p>(.*?)</p>',ohne_geo,re.S):
    clean=lambda t: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',t))).strip()
    assert '<summary' not in q and len(q)<200,q[:120]
    faq.append({"@type":"Question","name":clean(q),"acceptedAnswer":{"@type":"Answer","text":clean(a)}})
assert len(faq)==15,len(faq)
same=["https://codechaos.bandcamp.com","https://soundcloud.com/codechaos","https://www.instagram.com/codechaos_official","https://www.tiktok.com/@codechaos_abstractsound","https://x.com/codechaos_music","https://www.threads.net/@codechaos_official","https://www.youtube.com/@codechaos_abstractsounddesign","https://www.discogs.com/artist/18204093-Code-Chaos","https://musicbrainz.org/artist/14d40d24-a91e-4600-a1b3-d14682d32e42","https://www.wikidata.org/wiki/Q141646843","https://de.wikipedia.org/wiki/Code_Chaos"]
asd={"@type":"Organization","@id":B+"/#label-asd","name":"Abstract Sound Design","url":"https://www.abstract-sound-design.de/","sameAs":["https://abstract-sound-design.bandcamp.com/","https://www.discogs.com/label/4052777-Abstract-Sound-Design","https://www.wikidata.org/wiki/Q141646831"],"foundingDate":"2021","founder":{"@id":B+"/#tim-borchert"}}
rt_tracks=["Cold Boot","Bitrot","Runtime Terror","Overdrive","Fork Bomb","Hyperthread","Ego Death","Core Dump","Night"]
graph=[
 {"@type":"WebSite","@id":B+"/#website","name":"Code Chaos","url":B+"/","inLanguage":["de","en"],"publisher":{"@id":B+"/#artist"},"hasPart":[{"@type":"WebPage","url":B+u,"name":n} for u,n in [("/psycore/","Was ist Psycore?"),("/hitech-psytrance/","Was ist Hitech Psytrance?"),("/darkpsy/","Was ist Darkpsy?"),("/plugins/crucible/","Crucible: 3-Band-Sättigung (VST3)"),("/plugins/","Audio-Plugins von Code Chaos Audio"),("/mastering/","Psytrance Mastering"),("/en/mastering/","Psytrance Mastering (English)"),("/en/","Code Chaos (English)"),("/uhrwerk-aus-blut/","Uhrwerk aus Blut · Single"),("/wiedergaenger-vol-1/","Wiedergänger Vol. I · Was nicht ruhen will"),("/releases/","Release-Archiv"),("/genre-lexikon/","Genre-Lexikon: Psycore, Hitech, Darkpsy"),("/faq/","Häufige Fragen"),("/bio/","Biografie")]]},
 {"@type":"WebPage","@id":B+"/#webpage","url":B+"/","name":"Code Chaos · Plugins · Psycore & Hitech Mastering ab 79 €",
  "description":"Offizielle Website von Code Chaos aus Hamburg: Plugins von Code Chaos Audio auf Gumroad und Mastering für Psytrance, Hitech und Psycore (Stereo 79 €, Stem 129 €, EP 349 €, Album 629 €). Neu: Wiedergänger Vol. I (seit 04.12.2026, kostenloser Download) und die Single „Uhrwerk aus Blut“ (30.10.2026), dazu Diskografie und Genre Guide.",
  "isPartOf":{"@id":B+"/#website"},"about":{"@id":B+"/#artist"},"mainEntity":{"@id":B+"/#artist"},
  "primaryImageOfPage":{"@type":"ImageObject","url":B+"/images/uhrwerk-aus-blut/og-uhrwerk-aus-blut.jpg","width":1200,"height":630},
  "speakable":{"@type":"SpeakableSpecification","cssSelector":["#single-info","#mastering","#ueber"]},"significantLink":[B+"/plugins/",B+"/mastering/",B+"/wiedergaenger-vol-1/",B+"/uhrwerk-aus-blut/",B+"/psycore/",B+"/hitech-psytrance/",B+"/darkpsy/",B+"/releases/",B+"/genre-lexikon/",B+"/faq/",B+"/en/"],
  "inLanguage":"de","datePublished":"2024-01-01","dateModified":DATUM,"author":{"@id":B+"/#tim-borchert"}},
 {"@type":"MusicGroup","@id":B+"/#artist","name":"Code Chaos","alternateName":["Code-Chaos","CodeChaos"],
  "description":"Code Chaos ist ein Hitech Psytrance, Psycore und Darkpsy Producer aus Hamburg und das Studioprojekt von Tim Borchert. Eigene Bezeichnung des Sounds: New Psychedelic Death Art. Seit 2016 aktiv, über 24 Releases auf Labels wie Abstract Sound Design (2021 mitgegründet), TATEWARI Records (Mexiko) und Soma Ritual Records (Indien). Heute ein reines Studioprojekt ohne Bookings, früher Live-Sets u. a. bei Abstract Ritual Hamburg (2023) und Lost Signal Festival (2026).",
  "genre":["Hitech Psytrance","Psycore","Darkpsy","Dark Psytrance","Psytrance"],
  "foundingDate":"2016","foundingLocation":{"@type":"Place","name":"Hamburg","address":{"@type":"PostalAddress","addressLocality":"Hamburg","addressCountry":"DE"}},"slogan":"New Psychedelic Death Art",
  "url":B+"/","logo":B+"/images/brand/codechaos-logo-bone-480.webp","image":B+"/images/brand/portrait-press-1200.jpg",
  "sameAs":same,"member":{"@id":B+"/#tim-borchert"},
  "album":[{"@id":B+"/#runtime-terror"},{"@id":B+"/#uhrwerk-aus-blut-single"},{"@id":B+"/wiedergaenger-vol-1/#album"}],
  "track":{"@id":B+"/#uhrwerk-aus-blut"}},
 {"@type":"Person","@id":B+"/#tim-borchert","name":"Tim Borchert","alternateName":"Code Chaos","url":B+"/","image":B+"/images/brand/tim-borchert-800.jpg",
  "jobTitle":"Producer (Hitech Psytrance, Psycore, Darkpsy) und Mastering Engineer","nationality":{"@type":"Country","name":"Deutschland"},"homeLocation":{"@type":"Place","name":"Hamburg","address":{"@type":"PostalAddress","addressLocality":"Hamburg","addressCountry":"DE"}},
  "knowsAbout":["Psycore","Hitech Psytrance","Darkpsy","Dark Psytrance","Audio Mastering","Sounddesign","Audio-Plugin-Entwicklung","Maschinelles Lernen (Grundlagen)"],
  "hasCredential":{"@type":"EducationalOccupationalCredential","@id":B+"/bio/#ki-campus-kfa1",
   "name":"KI für Alle 1: Einführung in die Künstliche Intelligenz (Leistungsnachweis)",
   "alternateName":"AI for Everyone 1: Introduction to Artificial Intelligence (statement of achievement)",
   "credentialCategory":"Leistungsnachweis Onlinekurs / statement of achievement (online course)",
   "educationalLevel":"Einstieg / beginner","inLanguage":"de","dateCreated":"2026-11-28","timeRequired":"PT45H",
   "url":"https://ki-campus.org/lernangebote/kurse/ki-fuer-alle-1","image":B+"/images/weiterbildung/ki-campus-kfa1-1600.webp",
   "recognizedBy":[{"@type":"Organization","name":"KI-Campus (Stifterverband)","url":"https://ki-campus.org/"},
                   {"@type":"CollegeOrUniversity","name":"Heinrich-Heine-Universität Düsseldorf","url":"https://www.hhu.de/"}],
   "competencyRequired":["Grundlagen der Künstlichen Intelligenz und des maschinellen Lernens","Datenaufbereitung, -analyse und -visualisierung",
                         "Grundlagen der Programmierung mit Python","Ethische und rechtliche Aspekte der Künstlichen Intelligenz"]},
  "memberOf":{"@id":B+"/#artist"},"affiliation":{"@id":B+"/#label-asd"},"worksFor":{"@id":"https://polished.media/#org"},"sameAs":same},
 asd,
 {"@type":"MusicRecording","@id":B+"/#uhrwerk-aus-blut","name":"Uhrwerk aus Blut","byArtist":{"@id":B+"/#artist"},"datePublished":"2026-10-30",
  "genre":["Darkpsy","Hitech Psytrance","Gothic"],"inLanguage":"de","image":B+"/images/uhrwerk-aus-blut/cover-1600.jpg","url":B+"/uhrwerk-aus-blut/",
  "description":"Ein Herz, das zu schnell schlägt. Ein Uhrwerk, das blutet. Single von Code Chaos in fünf Szenen (Prolog, Die Uhr, Der Spiegel, Das Blut, Rückkehr), erschienen am 30.10.2026 auf Abstract Sound Design. Bild mit KI erstellt.",
  "recordingOf":{"@type":"MusicComposition","name":"Uhrwerk aus Blut","composer":{"@id":B+"/#tim-borchert"}},
  "inAlbum":{"@id":B+"/#uhrwerk-aus-blut-single"},
  "potentialAction":{"@type":"ListenAction","name":"Jetzt streamen","target":"https://distrokid.com/hyperfollow/codechaos/uhrwerk-aus-blut-2"}},
 {"@type":"MusicAlbum","@id":B+"/#uhrwerk-aus-blut-single","name":"Uhrwerk aus Blut","albumReleaseType":"https://schema.org/SingleRelease","albumProductionType":"https://schema.org/StudioAlbum",
  "datePublished":"2026-10-30","byArtist":{"@id":B+"/#artist"},"recordLabel":{"@id":B+"/#label-asd"},"image":B+"/images/uhrwerk-aus-blut/cover-1600.jpg","url":B+"/uhrwerk-aus-blut/","numTracks":1,"track":{"@id":B+"/#uhrwerk-aus-blut"}},
 {"@type":"MusicAlbum","@id":B+"/wiedergaenger-vol-1/#album","name":"Wiedergänger Vol. I · Was nicht ruhen will","alternateName":"Wiedergänger Vol. I","albumProductionType":"https://schema.org/RemixAlbum",
  "datePublished":"2026-12-04","byArtist":{"@id":B+"/#artist"},"url":B+"/wiedergaenger-vol-1/","sameAs":["https://codechaos.bandcamp.com/album/wiederg-nger-vol-i-was-nicht-ruhen-will-ep"],"numTracks":5,"description":"Remix-Release von Code Chaos mit fünf Tracks, erschienen am 04.12.2026 auf Bandcamp, kostenloser Download.",
  "track":{"@type":"ItemList","numberOfItems":5,"itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"MusicRecording","name":t}} for i,t in enumerate(["Error 666","Antichrist","The Human Paradox","Abstrakte Musik","Rotten Soil"])]}},
 {"@type":"MusicAlbum","@id":B+"/#runtime-terror","name":"Runtime Terror","albumReleaseType":"https://schema.org/AlbumRelease","albumProductionType":"https://schema.org/StudioAlbum",
  "byArtist":{"@id":B+"/#artist"},"recordLabel":{"@id":B+"/#label-asd"},"genre":["Hitech Psytrance","Psycore","Darkpsy"],"datePublished":"2026-08-21","numTracks":9,
  "url":"https://codechaos.bandcamp.com/album/runtime-terror-lp","image":B+"/images/runtime-terror-cover.webp",
  "track":{"@type":"ItemList","numberOfItems":9,"itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"MusicRecording","name":t}} for i,t in enumerate(rt_tracks)]}},
 {"@type":"Organization","@id":"https://polished.media/#org","name":"Polished Media","url":"https://polished.media","email":"polished.media@gmx.de","founder":{"@id":B+"/#tim-borchert"}},
 {"@type":"Service","@id":B+"/#mastering","name":"Code Chaos Mastering: Mastering für Psycore, Hitech Psytrance und Darkpsy","serviceType":"Audio Mastering","brand":{"@type":"Brand","name":"Code Chaos Mastering"},
  "description":"Genre-spezifisches Audio Mastering für Psycore, Hitech Psytrance und Darkpsy von einem aktiven Producer. Single (Stereo) 79 €, Stem Pro 129 €, EP bis 5 Tracks 349 €, Album bis 10 Tracks 629 €, Audio-Audit und unbegrenzte Korrekturen.",
  "provider":{"@id":B+"/#tim-borchert"},"areaServed":"Worldwide","availableLanguage":["de","en"],"url":B+"/mastering/",
  "offers":[{"@type":"Offer","name":n,"price":pr,"priceCurrency":"EUR","priceSpecification":{"@type":"PriceSpecification","price":pr,"priceCurrency":"EUR"}} for n,pr in [("Single: Stereo Mastering (1 Track)","79"),("Stem Pro: Stem Mastering (1 Track, bis 6 Stems)","129"),("EP Mastering (bis 5 Tracks)","349"),("Album Mastering (bis 10 Tracks)","629"),("Cover Art","99"),("Lyric Video","179"),("Promo Video (60 Sekunden)","299")]]},
 {"@type":["Product","SoftwareApplication"],"@id":B+"/plugins/crucible/#product","name":"Crucible","url":B+"/plugins/crucible/","brand":{"@type":"Brand","name":"Code Chaos Audio"},
  "applicationCategory":"MultimediaApplication","applicationSubCategory":"Audio Plugin","operatingSystem":"Windows 10+","softwareVersion":"1.1.0",
  "description":"3-Band Harmonic Saturation Plugin (VST3 + Standalone, Windows) von Code Chaos Audio: Low, Mid und High getrennt sättigen (Hard Clip, Wavefolder, Tube, Diode, Tape), Drive, Mix und Gain pro Band, bis zu 8x Oversampling.",
  "image":B+"/images/crucible-og.jpg",
  "offers":{"@type":"Offer","url":"https://shop.codechaos-official.de/l/crucible","price":"19.00","priceCurrency":"EUR","availability":"https://schema.org/InStock"}},
]
block='<script type="application/ld+json">\n'+json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False,indent=1)+'\n</script>'
blocks=list(re.finditer(r'<script type="application/ld\+json">.*?</script>\n?',s,re.S))
print('removing',len(blocks))
first=blocks[0].start()
for m in reversed(blocks): s=s[:m.start()]+s[m.end():]
s=s[:first]+block+'\n'+s[first:]
open(p,'w',encoding='utf-8',newline='\n').write(s)
json.loads(block.split('\n',1)[1].rsplit('\n',1)[0])
# FAQPage auf /faq/ (WebPage + Breadcrumb stehen dort; FAQPage wird ersetzt bzw. angehängt)
m=re.search(r'(<script type="application/ld\+json">\s*)(.*?)(\s*</script>)',sf,re.S)
ldf=json.loads(m.group(2))
ldf['@graph']=[n for n in ldf['@graph'] if n.get('@type')!='FAQPage']+[{"@type":"FAQPage","@id":B+"/faq/#faq","inLanguage":"de","isPartOf":{"@id":B+"/faq/#webpage"},"mainEntity":faq}]
sf=sf[:m.start(2)]+json.dumps(ldf,ensure_ascii=False,indent=1)+sf[m.end(2):]
open(pf,'w',encoding='utf-8',newline='\n').write(sf)
print('faq',len(faq))
