# CLAUDE.md — Reconstituit

Sursa de adevăr a canalului. După fiecare decizie nouă: actualizează fișierul, commit, push.

## 1. Canalul
| | |
|---|---|
| Nume, adresă | **Reconstituit**, [@reconstituit](https://www.youtube.com/@reconstituit), Channel ID `UCCJkQUbgRSyXcVriYmdXmqQ` |
| Limba | română (conținut și lucru cu proprietarul) |
| Promisiunea | ce s-a întâmplat, cum și de ce: momente din România reconstituite în 3D, din documente și surse verificate |
| Organizare | `reconstituit-core` = unelte comune, research, brand; câte un repo per episod (`reconstituit-ep001` …) |
| Primul episod | **Furtul de arme de la Ciorogârla, 2009** (confirmat de proprietar, 27 dec 2026, 23:49); fapte: `research/ciorogarla-fapte-2026-12-27.md` |

## 2. Stadiu
- [x] 27 dec 2026: canal existent redenumit, golit, țara România, limba implicită română
- [x] 28 dec 2026, 12:15: descriere, avatar, banner, semn în colțul videoclipurilor (la final de video), cuvinte-cheie, toate publicate (fișiere în `brand/`)
- [x] voce românească: **Andrei - Audiobook Narrator** (ElevenLabs, `voices/narrator.json`), aleasă de proprietar 27 dec; planul ElevenLabs e plătit de proprietar
- [x] stilul grafic: **realist, minimum 70% din video** (proprietarul, 28 dec, 00:37)
- [x] subiectul ep. 001: Ciorogârla 2009; fapte (sursa de adevăr): `reconstituit-ep001/research/ep001-fapte.md`. Urmează titlul și schițele de thumbnail

## 3. Reguli
1. Fiecare afirmație are sursă; surse primare întâi (documente, rapoarte tehnice, dosare). Fără vinovăție afirmată fără condamnare; fără speculații prezentate ca fapte.
2. Victime reale: respect, fără imagini șocante, fără nume de persoane private fără motiv.
3. **Scenele refăcute poartă eticheta „Reconstituire”, inclusiv cele cu dialog** (proprietarul, 28 dec 2026, 18:52, după ce o scosese la 18:48). **Niciun text despre AI** („generat cu AI”, „voce AI” etc.), nici pe ecran, nici în descrieri. Rămân: declarația din Studio la upload („AI use” = Yes, adevărată) și sursa scrisă pe materialul real de arhivă (regula 11). Dialogul inventat conține doar ce susțin sursele, iar scenele refăcute nu imită filmări reale (fără timestamp de cameră, siglă TV sau „imagini de la fața locului”).
4. Doar modele, sunete, fonturi, imagini și hărți cu licență pentru uz comercial; sursa și licența se notează. Fără voci sau fețe clonate de persoane reale.
5. Nimic care costă bani sau cotă fără acordul proprietarului. Randarea se face pe CPU, în GitHub Actions.
6. Task-urile lungi (inclusiv randările de probă de câteva minute) rulează în fundal: se pornesc, se răspunde imediat, chatul nu rămâne blocat.
7. Fiecare cadru se verifică mărit înainte de a fi arătat: proporții, mâini, umbre, nimic în aer, niciun ecran gol, text în cadru.
8. Subiectul se alege după cererea măsurată acum (vizualizări recente, viteză, căutări), iar titlul și thumbnail-ul se stabilesc înainte de script.
9. Upload unlisted sau public, niciodată privat; 4K doar cu acord. Ecran de final cu abonare + video.
11. Material real în video (proprietarul, 27 dec 2026, 23:58: „îmi asum riscul, folosim imagini și filmări publice”): permise. Ordinea: originalul instituției (DIICOT, Poliție, MApN) → fotografii de presă → TV doar dacă nu există altundeva. Fragmente de 3–5 s, comentate, cu sursa pe ecran; fețele blurate. Google Earth cu atribuire, nu în thumbnail. Fiecare material se trece în `episodes/surse-imagini.md` (link, autor, durată folosită). Militarii achitați: niciodată cu față sau nume.
10. Fără date personale și fără secrete în fișiere, loguri sau istoric.
12. **Claude nu deschide videourile noastre în player** (proprietarul, 28 dec 2026, 16:15: o vizionare de câteva secunde strică retenția): nici pe YouTube (inclusiv Shorts), nici pe TikTok sau Instagram. Verificarea după publicare se face din Studio și din lista de postări; datele publice YouTube se citesc fără redare (cerere simplă a paginii, fără cont).

**Deciziile detaliate: `docs/adr/` (001 stil realist, 002 ritm și poveste, 003 oameni/obiecte/mașini, 004 arhiva la rezoluția ei, 005 autonomie, 006 standardul de la ep. 002: 10 puncte obligatorii, 007 mai multă muzică de acțiune, de la ep. 003, 008 orice obiect real în 3D se face după planuri). Se citesc înaintea oricărui episod.**

## 4. Unelte
| Unde | Ce |
|---|---|
| `.github/workflows/blender.yml` | Blender 4.2 pe CPU: cadre de probă sau clip pe 20 de joburi. Cere branch-ul `renders` |
| `graphics/motion/engine.py` | motor 2D (Cairo + ffmpeg) pentru hărți, cifre, cronologii |
| `.github/workflows/tts-eleven.yml` + `scripts/tts_eleven.py` | vocea ElevenLabs pe replici: refolosește ce există, reface doar ce s-a schimbat, plafon de credite pe rulare; rezultat pe `renders:voice/<nume>/`. Secretul `ELEVENLABS_API_KEY` se pune pe fiecare repo care generează (pus în core) |
| `scripts/depth_maps.py` | hărți de adâncime (Depth Anything V2 Small) pentru fotografii în parallax |
| `sound/` | muzică și efecte sintetizate, mix la -14 LUFS, lanț de voce |
| `scripts/asr_check.py`, `cut_mix_lines.py` | verificarea vocii prin transcriere; de adaptat pentru română |
| `scripts/make_captions.py` | subtitrări; de adaptat pentru română |

Uneltele vin din canalele anterioare și încă nu au fost rulate aici.

## 5. Jurnal
| Data | Ce |
|---|---|
| 2026-12-27 | Direcția: canal românesc despre România, grafică de documentar. Numele ales: Reconstituit. Repo pornit |
| 2026-12-27 | Organizația GitHub `reconstituit` creată de proprietar; repo-uri publice: `reconstituit-core` și `reconstituit-ep001`–`ep020` (goale) |
| 2026-12-27 | Cutremurul din 1977 respins (proprietarul): prea multe videouri. Regulă: cererea nu ajunge, se numără și câte videouri mari există deja pe subiect. Propus: Salina Praid |
| 2026-12-27 | Proprietarul: „românii sunt pasionați de cancan”. Măsurat: formatul „De unde are X banii” merge și la canale mici (La Vinclu). Direcție propusă, neconfirmată: averi și căderi, reconstituite din documente |
| 2026-12-27 | Proprietarul propune cazul Caracal. Unghi propus: „cele 19 ore”; de măsurat cererea pe YouTube înainte de confirmare |
| 2026-12-27 | Caracal măsurat: nerecomandat ca ep. 001 (canalele mici fac 8–7.400, „19 ore” deja folosit). Recomandare: averea lui Becali; așteaptă decizia proprietarului |
| 2026-12-27 | Voce: proprietarul preferă ElevenLabs. Starter: 1 $ prima lună, apoi 6 $/lună, 30.000 de caractere (~2–3 episoade), licență comercială; audio din demo/planul gratuit nu se publică. Anii, sumele și prescurtările se scriu în cuvinte |
| 2026-12-27 | **Vocea aleasă: Andrei - Audiobook Narrator** (v4, preaviz 2 ani). Termeni UE citiți: comercial doar pe plan plătit, reînnoire automată, retragere în 14 zile. Regulile lor interzic: imitarea vocii unei persoane reale fără acord, hărțuirea, campania politică fără acord scris, ascunderea faptului că vocea e AI când ar induce în eroare → **în descriere scriem că narațiunea e cu voce AI** |
| 2026-12-27 | Probă de stil: aceeași scenă (casă, stradă, mașină, om) în „macheta anchetei” și realist, 1600x900, ~3–4 min/cadru pe 2 nuclee CPU. Așteaptă alegerea proprietarului |
| 2026-12-27 | Research furturi (`research/furturi-romania-2026-12-27.md`): propus Ciorogârla 2009, neconfirmat. nesom publică acum în română despre România = concurent direct; se verifică lista lui înainte de orice subiect |
| 2026-12-27 | Ciorogârla: proprietarul a cerut documentele („da”). Găsită decizia ICCJ 4013/2013 (text integral); fișa: `research/ciorogarla-fapte-2026-12-27.md`. Unghi propus: nevinovații condamnați întâi, ADN-ul necunoscut. Neconfirmat ca ep. 001 |
| 2026-12-27 | **Ep. 001 confirmat: Ciorogârla** (proprietarul, 23:49). Întreabă dacă putem folosi imagini și videouri reale |
| 2026-12-27 | **Imagini și filmări reale: aprobate** (proprietarul, 23:58, își asumă riscul de drepturi). Vezi regula 11 |
| 2026-12-28 | Documentare ep. 001: decizia ICCJ citită în original (părțile despre arme), planul locului cu distanțe, operațiunea sub acoperire, ADN. Fișa e în `reconstituit-ep001` |
| 2026-12-28 | **Instrucțiunile proprietarului pentru producție (00:37)** trecute în `docs/adr/001–005`. Ep. 001 pornit cap-coadă, cu toate aprobările |
| 2026-12-28 | Proprietarul: ChatGPT (aplicația de pe Mac, abonamentul lui) se poate folosi pentru imagini, dar **cu măsură: are cotă pe oră și pe săptămână**. Voci diferite pe ElevenLabs pentru dialoguri: aprobate. Pe ecran apare „Dialog reconstituit”, iar în descriere spunem că nu sunt citate |
| 2026-12-28 | **Ep. 001 montat:** 8:38, 147 de planuri de cel mult 5 s, ~81% realist. Release `ep001-render-2` în `reconstituit-ep001`. Nepublicat: titlul, miniatura și publicarea le decide proprietarul |
| 2026-12-28 | Proprietarul (11:11): „îmi place cum a ieșit, generează 4K-ul”. **4K: Release `ep001-4k-1`** (1,75 GB, 3840x2160, 517,6 s, −14 LUFS), același montaj ca `ep001-render-2`. Randare: workflow `randare` cu `scale=2` (~30 min, gratuit) |
| 2026-12-28 | **Titlul ep. 001 (proprietarul, 12:00): „Ciorogârla: Cum au jefuit un depozit militar păzit”.** Banner ales (12:11): varianta 1, `brand/banner_final.jpg` (`brand/make.py`). Descrierea canalului: `brand/descriere-canal.md`, fără mențiunea AI (rămâne în descrierea fiecărui video). Avatar ales (12:12): varianta 1, literă mai mare și contur mai gros, `brand/avatar_final.png`. Așteaptă: miniatura ep. 001 (1–6) |
| 2026-12-28 | **Ep. 001 urcat (12:18–12:28), unlisted:** `5kGdhE8_C9Q` (https://youtu.be/5kGdhE8_C9Q), 4K. Titlu, descriere cu 9 capitole și surse, 18 etichete, subtitrare RO, playlist nelistat „Jafuri din România, reconstituite” (se face public odată cu videoul), ecran de final 8:32–8:37, test A/B pe miniaturile 2 și 3 (pornește când videoul e public), fără traduceri. Canal verificat prin telefon. **Proprietarul (12:24): fără mențiuni despre AI în descrieri** → scoase; declarația din Studio („AI use”) a rămas pe Yes, fiindcă scenele realiste generate trebuie declarate |
| 2026-12-28 | **Regulă (proprietarul, 12:31): niciun text în video despre voce sau scene generate cu AI** (ecranul de final curățat, definitiv, și la episoadele viitoare). Rămân etichetele „Reconstituire” și „Dialog reconstituit”, plus declarația din Studio. 4K nou: Release `ep001-4k-2`; videoul `5kGdhE8_C9Q` se înlocuiește (upload nou, setările se refac), apoi se șterge cu acordul proprietarului |
| 2026-12-28 | **Corecturi ep. 001 (proprietarul, 12:50):** 3:14 militarii reapăreau după negru (trecerea prin negru cădea cu 0,4 s înaintea tăieturii) → `fade()` ia momentul din tăietura reală; 3:26 avocat în fața presei, apoi laboratorul exact pe „ADN” (graficul `dna` scos); 6:36 cutia ținută cu ambele mâini; cercetătoarea refăcută (bețișor cu vată la ambele capete). Imagini Z-Image. **Reguli:** imaginea arată persoana despre care se vorbește, când se vorbește; ambele mâini vizibile când se ține un obiect; fiecare trecere între capitole se verifică pe cadre consecutive. 4K: `ep001-4k-2` |
| 2026-12-28 | **Ep. 001 PUBLIC (proprietarul, 13:10):** rămâne videoul deja urcat, `5kGdhE8_C9Q` (varianta `ep001-4k-1`, fără corecturile de la 12:31 și 12:50, care rămân în cod); randarea `ep001-4k-2` anulată. Playlistul e public, testul A/B rulează, 2160p disponibil. **De la ep. 002:** `scripts/audit_text_imagine.py` (cadru + cuvintele rostite) se rulează și se citește înainte de a arăta montajul; numărul de oameni din imagine = numărul rostit |
| 2026-12-28 | **Montaje verticale ep. 001** (cerute de proprietar, 13:12): Short „jaful” 0:38 și TikTok „cumpărătorul” 1:16, 1080x1920, din vocea și imaginile existente, fără credite. Cod `reconstituit-ep001/shorts/`, texte `episodes/publish/001-shorts.md`. Reguli: textul-cârlig din primul cadru, subtitrare cuvânt cu cuvânt, cifrele nu acoperă fețe, același om pentru același personaj în tot clipul, transcriere de control. Nepublicate |
| 2026-12-28 | **Short PUBLIC (~14:04):** clipul „cumpărătorul” cu finalul „Povestea completă e pe canal” (1:16), `k7JIreFGNZA` (https://youtube.com/shorts/k7JIreFGNZA), „S-a dat drept traficant ca să recupereze armele furate din armată #shorts”; video asociat = ep. 001, playlistul „Jafuri din România, reconstituite”, 10 etichete, AI use = Yes. Short-ul „jaful” (0:38) rămâne nefolosit; TikTok nepublicat |
| 2026-12-28 | **Cont TikTok:** [@reconstituit](https://www.tiktok.com/@reconstituit), creat de proprietar; avatarul canalului (`brand/avatar_final.png`) și descrierea „Întâmplări reale din România, refăcute din documente. Episoade pe YouTube.” puse la 14:17. Public, regiunea România, comentarii deschise. Primul video nepublicat |
| 2026-12-28 | **Primul TikTok PUBLIC (14:23):** „cumpărătorul” (1:16), https://www.tiktok.com/@reconstituit/video/7724329389726387478; copertă proprie (`reconstituit-ep001/shorts/cover_tiktok.py`), hashtaguri #ciorogarla #romania #documentar #truecrimeromania #politie (#cazurireale nu e recunoscut), eticheta „AI-generated content” pornită. TikTok ține postarea pe „Only me” câteva minute, cât o verifică, apoi trece singură pe „Everyone” |
| 2026-12-28 | **Cont Instagram:** [@reconstituit.ro](https://www.instagram.com/reconstituit.ro/), creat de proprietar; avatarul canalului și descrierea „Întâmplări reale din România, refăcute pas cu pas din documente. / Jafuri, anchete, accidente. / Episoadele complete, pe YouTube: Reconstituit” puse la 14:31, cont public. Linkul spre canalul de YouTube e pus (proprietarul, din telefon, 14:49). **Proprietarul (14:30): Claude nu mai pornește eticheta AI pe TikTok și Instagram.** Claude pregătește postările, dar nu publică el scene realiste generate fără etichetă: ultimul pas (eticheta și Publish) e al proprietarului |
| 2026-12-28 | **Primul Reel PUBLIC (~14:53, publicat de proprietar):** „cumpărătorul” (1:16), https://www.instagram.com/reconstituit.ro/reel/Dhfi3vQucjP/; același fișier și aceeași copertă ca pe TikTok, textul în `reconstituit-ep001/episodes/publish/001-shorts.md`. Pe pagina web a Reelului nu se vede nicio etichetă AI. De urmărit: avertismentul Instagram că postarea nu e recomandată |
| 2026-12-28 | **Ep. 002 ales (proprietarul, 17:43): trenul cu tezaurul României, atacat în drum spre Moscova (1917)**, cu accent pe jaf; țintă: publicul videoului nesom despre hoții de trenuri. Fapte și structura v1: `research/ep002-trenul-tezaurului.md`. Atenție: aurul (~91 t) era în primul tren, nu în cel atacat → titlul propus spune „tezaurul”. **Corectură 18:05: motivul „jafului” nu e dovedit în jurnalul lui Lapedatu; titlul „Jaful ratat” nu se folosește fără confirmare. În discuție: tezaurul cu jaful din 1918 sau focoasele din vagonul 13 (2011)** |
| 2026-12-28 | **Standard nou de la ep. 002 (proprietarul, 18:47): cele 10 puncte din `docs/adr/006-standard-ep002.md` sunt obligatorii** (grafica și scenariul depășesc cu mult ep. 001). Subiect în discuție: „Jaful din vagonul 13” (focoasele, 2011), fapte: `research/focoase-vagon13-fapte.md`; durata propusă 9–10 min. **Producția nu e pornită: „deocamdată doar vorbim” (18:44)** |
| 2026-12-28 | **Etichete pe ecran (proprietarul, 18:48, apoi 18:52):** „Reconstituire” rămâne; textele despre AI nu apar deloc. Vezi regula 3 |
| 2026-12-28 | **Ep. 002, povestea v4** (proprietarul, 19:51: „cu povestea, o rafinezi până iese perfectă”): `plans/ep002-poveste.md`. Răsturnarea: televizorul (Rădulești) e după Chitila; același travelling apare de două ori, cu ușa închisă, apoi deschisă. Trenul: ceferist, după `research/tren-cfr-2011-referinte.md`. Producția tot nepornită |
| 2026-12-28 | **Modelul 3D al vagonului 13, pornit (proprietarul, 20:41):** Habbins CFR Marfă, după fotografia trenului real; `blender/train/`, cadre de probă pe `renders:train/`. **Aprobat (21:30: „arată bine, treci la locomotive”)** |
| 2026-12-28 | **Locomotivele 3D:** electrica 060-EA (Brașov–Rădulești, cu catenară) și diesel 060-DA (Rădulești–Giurgiu, fără), `blender/train/loco.py`. Aprobate (21:59: „treci la trenul întreg”) |
| 2026-12-28 | **Trenul întreg + travelling (22 s):** `blender/train/travelling.py`, clipul se randează cu `.github/workflows/train.yml` (20 de joburi, gratuit) → `renders:train/<nume>.mp4`. Lecție: în bmesh, `bmesh.ops` pe un obiect mare e pătratic (325 s → 4 s după ce piesele se scriu direct); decorul se încarcă doar în jurul camerei, în dale cu seed fix |
| 2026-12-28 | **Proprietarul (23:02): prioritate un video despre atacul SUA asupra Cubei; trenul continuă în paralel.** Cerere: `research/cuba-cerere-2026-12-28.md`. Așteaptă confirmarea unghiului și a titlului. Travellingul v1 (ușa închisă) verificat; pornită varianta cu ușa deschisă |
| 2026-12-28 | **Proprietarul (23:06): Cuba = documentar, nu știre.** Fapte `research/cuba-fapte.md`, scenariu v1 `plans/cuba-scenariu.md`. **Proprietarul (23:07): „Jaful din vagonul 13” continuă în paralel, final în 4K, oricâte zile durează** |
| 2026-12-28 | **Proprietarul (23:15): documentarul despre Cuba NU vorbește despre relațiile cu România**, doar de ce au atacat americanii și firul atacului. Scenariu v2 `plans/cuba-scenariu.md` |
| 2026-12-29 | **Proprietarul (00:27): trenul are acord complet** (ElevenLabs, Hugging Face, Mac), ca să iasă bine. Costul se spune în continuare, iar regula „niciun clip de probă” rămâne. Vocea ep. 002 pornită (`voices/ep002/lines.json`). Pentru Cuba, vocea nu e aprobată încă |
| 2026-12-29 | **Proprietarul (00:28–00:31), ep. 002: fără 4K** (înlocuiește acordul din 28 dec, 23:07), **livrare ca la ep. 001**: 1080p întâi; decorul 3D direct la 1080p. **Fără teste:** fiecare lucru se face o dată, bine; ADR-urile se respectă; imagini și pe ChatGPT. **Trenul trebuie să se audă; personaje cu voci diferite după scenă.** Voce: 89 de replici + 3 dialoguri (`voices/ep002/`) |
| 2026-12-29 | **Proprietarul (00:44–00:45): Cuba are acord complet** (ElevenLabs, Hugging Face, Mac), aceleași reguli ca ep. 001 și ADR-urile; documentare din toată presa internațională, cu ultimele noutăți |
| 2026-12-29 | Tren: travelling final 1080p în două variante, noapte cu ușa închisă (Brașov) și zi cu ușa deschisă (Rădulești); ușa jandarmilor întredeschisă, cu lumină, ca vagonul să nu pară gol. 10 replici în plus (99 în total) |
| 2026-12-29 | Cuba: scenariu v3 pe presa internațională; vocea cap. 1–7 generată (`renders:voice/cuba`, 65 de replici, 5:35). Cap. 8 se scrie după Consiliul de Securitate (29 dec, 17:00). Durata trebuie să treacă de 8 minute. Trenul: 99 + 3 replici gata, cele două travelling-uri 1080p în randare. **Urmează la ambele:** transcriere de control, plan de cadre (ADR 001–006), imagini, clipuri, montaj |
| 2026-12-29 | **Proprietarul (12:15): ep. 002 se livrează în 4K. (12:07): ep. 002 îi place și rămâne așa; de la următorul, mai multă muzică de acțiune, ca la Siphon Files, dar din când în când, ca să nu obosească (12:10); piesele: `heist`, `vault_run`, `memory_piano` (12:19)** → `docs/adr/007-muzica-de-actiune.md`, aplicat deja la Cuba |
| 2026-12-29 | **Cuba, direcție nouă (proprietarul, 13:26–13:46):** istoria completă, inclusiv relația cu România, ~15 minute, **90% 3D foarte bine lucrat, totul animat; statice rămân doar imaginile reale**. Povestea: `plans/cuba-poveste-v4.md`, fapte: `research/cuba-romania-fapte.md`. Înlocuiește decizia din 28 dec, 23:15. Trenul: 4K gata, Release `ep002-4k-1` |
| 2026-12-29 | **Ep. 002 PUBLIC (proprietarul, 14:22):** „Cum au jefuit un tren păzit de jandarmi”, `YzIQJ-E-KVM` (https://youtu.be/YzIQJ-E-KVM), 4K, miniatura „E RUPT!” fără test A/B, ecran de final către ep. 001. Titlul nu spune ce s-a furat (cererea lui, 13:55). **Cuba:** acoperă totul, chiar și 30 de minute (14:14); structura `plans/cuba-structura-v6.md` |
| 2026-12-29 | **Cuba (proprietarul, 20:48–21:03): titlul „Totul despre Cuba \| Documentar”, clipuri și 3D împreună**, scenariul v8 (`plans/cuba-scenariu-v8.md`, ~18 min). **Regulă: orice obiect real în 3D se face după planuri** → `docs/adr/008-3d-dupa-planuri.md`, cote în `research/cuba-planuri-3d.md`. ElevenLabs: 27.122 de credite rămase (captura lui, 20:47) |
| 2026-12-29 | **Seara:** Short „Fochistul” public pe YouTube (21:24, `G2svIIjrXY4`, la cererea proprietarului). Cuba: USS Maine în randare, poziția R-12 (`m_racheta`, `m_poiana`) în coadă. **Ceaușescu: fără chip generat; arhivă reală + reconstituiri din spate, mâini, siluete** (regula 3, scenele nu imită filmări reale). Short nou „Trenul” în lucru |
| 2026-12-29 | **Short „Trenul” PUBLIC (22:55, la cererea proprietarului):** „L-au jefuit cu 10 jandarmi la bord #shorts”, `_lvXUhVHUro` (https://youtube.com/shorts/_lvXUhVHUro), 42 s, video asociat ep. 002, AI use = Yes. Cuba 3D: modele noi după planuri: B-59, U-2 |
| 2026-12-29 | **GitHub Team activ pe organizație (proprietarul, 22:58):** 60 de joburi deodată în loc de 20, 4 $/lună. `scene3d.yml` randează pe 54 de joburi, iar rulări diferite pot merge în paralel |
| 2026-12-30 | **Direcție lărgită (proprietarul, 00:11):** canalul nu rămâne doar pe furturi și jafuri; intră și alte reconstituiri, inclusiv istorie. Firul comun: întâmplări reale, legate de România, refăcute pas cu pas. Măsurat la nesom (30 dec, 00:09): 27 de Shorts ≈ 1,65M din ~1,98M vizualizări; temele mari sunt evadările din comunism și Dacia (656k, 301k, 174k) |
| 2026-12-30 | **Proprietarul (00:44–00:56): se lucrează toată noaptea la Cuba, ep. 004 și Short-uri, fără aprobări intermediare; ChatGPT de pe Mac se folosește.** Publicarea rămâne la el. Plan Short-uri: `plans/shorturi-ian-2027.md` |
| 2026-12-30 | **Ep. 004 pornit (proprietarul, 00:29): „Primele 72 de ore: dacă România ar fi atacată”**, în paralel cu Cuba; `reconstituit-ep004` (fapte, povestea v1) |
| 2026-12-30 | **Cuba: vocea completă aprobată (proprietarul, 00:28)**, pe scenariul v8: 172 de replici noi, ~12.450 de caractere, `voices/cuba18/`; 19 replici refolosite din `reconstituit-ep003` (`plan.json`, câmpul `ref`) |
| 2026-12-30 | **Orice domeniu (proprietarul, 00:15):** canalul poate reconstitui orice, inclusiv geografie, știință, tehnică, din România și din lume. Descrierea nouă, propusă: `brand/descriere-canal-v2.md`, aprobată la 00:16 și pusă pe YouTube, Instagram și TikTok. Reel „Trenul” public pe Instagram (al treilea) |
| 2026-12-30 | **Noaptea 29–30 dec (fără publicare):** Cuba completă `cuba-render-1` (17:42); ep. 004 `ep004-render-1` (9:00); **ep. 005, evadarea cu AN-2** `ep005-render-1/3` (8:03); Short-uri verticale: `shorts/` (MINUTE, CREDE, TRABUC, ARO, UZINA; SUB după 3D). Pachetele: `episodes/publish/` în fiecare repo |
| 2026-12-30 | **Ep. 006 pornit: Dacia pe șine** (1988, raportul Securității publicat de CNSAS): fapte, scenariu v2, Dacia 1310 în 3D după cote, 19 planuri. Imaginile și vocea așteaptă cota HF și creditele ElevenLabs |
| 2026-12-30 | **Unelte comune noi:** `montaj/` (plan de cadre în text, montaj, mix), `montaj/subtitrare.py`, `montaj/miniatura.py`. Mirror-ul apt se blochează uneori în Actions: toate instalările au timeout și reîncercare; `lipire.yml` (ep. 003) lipește părțile fără apt |

## 6. Lecții de producție (ep. 001)
- **Z-Image:** cuvântul „hands” în stilul comun aduce mâini rătăcite în cadre fără oameni → două stiluri separate (obiecte / oameni). Pune lacăte, uniforme cu text și puncte portocalii rătăcite. ChatGPT păstrează mai bine același loc de la un cadru la altul.
- **Clipuri:** `r3gm/wan2-2-fp8da-aoti-preview`, 5 s, 6 pași, ~33 s de așteptare pe clip, 832x480 la 32 fps; 20 din 20 folosibile. Cheia: descrierea spune ce se mișcă, ce stă pe loc și că nu apar obiecte noi; camera fixă.
- **Real-ESRGAN pe CPU:** bf16 doar pe procesoare cu `avx512_bf16`; altfel e de ~10 ori mai lent.
- **Blender:** 35.000 de copaci ca obiecte separate se blochează → instanțiere pe fețe (`instance_type="FACES"`).
- **Randare:** 20 de joburi, ~4 minute; plafon 14 Mbps, altfel fișierul trece de limita de 2 GB a unui Release.
- **faster-whisper:** cere `av<17`.
- O lună lângă un bec stins îl face să pară aprins: se verifică dacă imaginea spune același lucru ca textul.
- **Rezoluții ep. 001:** clipuri 832x480, Z-Image 2048x1152, ChatGPT 1664x936, machetă 1440x810 (585 de cadre, 64 min în Actions); doar grafica e nativă la 4K. La ep. 002: macheta direct la 4K (estimat 4–6 ore, peste noapte), clipurile la 720p dacă proprietarul acceptă costul.
- **LTX-2.5 (`Lightricks/LTX-2.5`, ep. 002): generatorul de clipuri de acum înainte.** 1472x832, 24 fps, ~20 s de așteptare pentru 4 s, maximum 5 s pe clip, 20 din 24 folosibile din prima. **Nu scrie „tripod”: îl desenează în cadru**; scrie „static shot, fixed framing”. Textul de pe foi se cere „blank”.
- **ChatGPT dă imagini vizibil mai bune decât Z-Image** la oameni, obiecte repetate și lumină; se definește obiectul o dată (CRATE, FUZE, WAGON) și rămâne identic. Loturi de 15–17, ~20 de minute.
- **Trenul 3D:** `blender/train/planuri.py` (cadre fixe 2560x1440 și clipuri scurte), workflow `planuri`; căderile se calculează cu fizica Bullet.
