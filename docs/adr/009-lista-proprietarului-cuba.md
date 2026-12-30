# ADR 009: Greșelile găsite de proprietar la filmul despre Cuba (30 dec 2026, 12:26)
„Ce ți-am spus aici notezi și în ADR-uri, ca să nu se mai repete vreodată în videourile viitoare.” Toate punctele sunt obligatorii la fiecare film și Short, înainte de a-l arăta.

| # | Ce s-a întâmplat | Regula | Verificarea |
|---|---|---|---|
| 1, 14 | Două replici se auzeau una peste alta (0:33, 11:53). Durata venea din transcriere, iar anul scris cu cifre („1961.”) părea scurt | Durata unei replici = sfârșitul real al vocii, măsurat în sunet | `montaj/voce.py` măsoară mp3-ul; `montaj/suprapuneri.py <voci>` trebuie să dea 0 probleme |
| 2 | „chiubei” în loc de „Cubei” | „Cubei” se ocolește („pentru Cuba”) sau se verifică pe spectru. Transcrierea NU prinde greșeala | spectrograma fiecărui cuvânt străin sau declinat |
| 3 | „mein” (USS Maine) nu se înțelegea | Orice nume străin se explică atunci când apare prima dată, în voce și scris pe ecran | la citirea scenariului: „ar înțelege cineva care doar ascultă?” |
| 4, 5, 6, 10, 11 | Același clip, aceeași imagine sau aceeași scenă 3D apărea de mai multe ori, uneori doar mărită (160 din 393 de planuri) | **Niciun clip, nicio imagine și nicio scenă 3D nu apare de două ori într-un film.** Nici mărită, nici din altă secundă, nici oglindită. O scenă 3D reluată cere alt unghi al camerei, vizibil diferit | `montaj/tl.py` semnalează orice id repetat; se randează doar cu 0 probleme. Imaginile noi se compară și cu ochiul: loc, unghi și compoziție diferite |
| 7 | CIA citit „ce-i-a” | Siglele englezești se spun englezește: CIA „si-ai-ei”, ABC „ei-bi-si”, FBI „ef-bi-ai”. În text se scriu fonetic („Si Ai Ei”) | spectrograma începutului: „s”, nu „ce” |
| 8, 9 | Două siluete față în față păreau că se sărută | Oamenii care discută stau la cel puțin un metru între capete, cu masă, scaune sau birou între ei; niciodată profil lângă profil, aproape | la verificarea fiecărei imagini cu două persoane, inclusiv ce fac în clip |
| 12 | Ștergătoarele mașinilor mergeau pe vreme bună | Nimic nu se mișcă fără motiv: ștergătoare doar pe ploaie, faruri doar pe întuneric | verificare în mișcare, nu doar pe un cadru |
| 13 | Datoria Cubei era spusă lângă anul 2014, fără dată și sursă | O cifră se spune cu data ei; cifra la zi se caută în ziua producției și se pune pe ecran cu data și sursa | fișa de fapte |
| 15 | „rumul” în loc de „romul” | Textul se citește cu dicționarul: rom, romul | corectură DOOM înainte de voce |

La orice modificare a unui film gata: se face lista planurilor veche și cea nouă, replică cu replică, și se verifică apoi sunetul și imaginea la fiecare schimbare, ca să nu se decaleze nimic.
