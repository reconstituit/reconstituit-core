# ADR 010: lista proprietarului la ep. 005 (30 dec 2026, 14:58)
Obligatoriu la orice episod și Short, împreună cu ADR 009.

| Ce a observat | Regula |
|---|---|
| 0:03 elicea se oprește | Un motor pornit rămâne pornit cât ține planul; pornirea ratată apare doar când o spune naratorul |
| 0:07 asamblarea 3D se taie înainte de final | O animație cu final (asamblare, construcție, hartă care se completează) se termină în cadru, apoi rezultatul stă vizibil cel puțin 0,6 s |
| scene repetate | Zero id-uri repetate în plan (ADR 009); nici alt moment din același clip |
| 0:37 avionul pare că trece prin copac | **Obiectele respectă fizica.** Aeronavele zboară cu distanță clară față de copaci, fire, clădiri, și pe ecran: roțile nu se suprapun peste coroane, nici măcar în perspectivă |
| 0:47 avionul zboară prin culturi | În zbor, roțile sunt vizibil deasupra lanului, cu umbra pe sol; contactul cu lanul doar la aterizarea povestită |
| 1:54 vocea se suprapune | `montaj/suprapuneri.py` înainte de fiecare mix; pauză minimă 0,25 s |
| 5:24 „liniște”, dar apare avionul 3D | Imaginea arată ce spune naratorul în acel moment; „liniște” = ceva nemișcat și tăcut |

Control înainte de randare: `tl.py` (repetări, planuri), `suprapuneri.py`, clipuri mai scurte decât planul lor, cadre de probă pentru fiecare unghi 3D nou.

**Verificare adăugată (30 dec 2026):** același vehicul arată la fel în tot filmul (model, culoare, tren de aterizare), chiar și în cadre generate separat; sunetul motorului se oprește odată cu elicea; graficele intră întregi în cadru. Se verifică pe foaia cu toate planurile, înainte de randarea 4K.

**Pronunția (30 dec 2026, 23:34, proprietarul):** „deal” se auzea „dial”. Cuvintele cu diftong scurt la început (deal, seară, leac, meargă) și cele declinate se verifică pe formanți înainte de montaj; se generează 3–4 citiri și se alege cea corectă cu aceeași durată, ca să nu se mute nimic. Doar sunetul se schimbă în 4K: workflow `sunet.yml`.
