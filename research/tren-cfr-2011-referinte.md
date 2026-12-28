# Trenul din „Vagonul 13”: referințe reale (28 dec 2026). Cerința proprietarului (19:49): tren ceferist tipic românesc
**Locomotive (două, se schimbă la Rădulești; Adevărul 18.07.2011):**
- Brașov → Rădulești (linie electrificată): electrică clasa 40, 060-EA, Electroputere Craiova, Co'Co' (6 osii). Pe magistrala Buftea–Pajura–Predeal există fotografii cu 40-xxxx CFR Marfă din 2011 (railpictures.net 362394, 363046, 410341)
- Rădulești → Giurgiu (57 km, linie simplă, NEelectrificată): diesel 060-DA, clasa 60, Electroputere, Co'Co', 100 km/h. **La Stănești și pe linia curentă spre Giurgiu nu se desenează fire și stâlpi de catenară**
- Culori: cele nemodernizate sunt gri (Wikipedia, List of Electroputere locomotives). Verdele e doar la 14 bucăți, depoul Dej: nu se folosește. Seria exactă a locomotivelor din 2011: necunoscută → numerele nu se citesc
**Vagonul 13: Habbins, CFR Marfă, seria 2770** (28 dec, 20:50; ipoteza Gbs a căzut). Fotografia AP a trenului real la Giurgiu, 17 iul 2011 (gdb.voanews.com/6878d544-…): vagoane lungi cu pereți culisanți, gri, nervuri verticale, acoperiș rotunjit, stâlp alb la mijloc, litere albastre „C F R  M A R F A” câte una pe panou, un petic albastru-galben-roșu; în tren și o cisternă neagră. Se potrivește cu seria 2770 (comparat cu 2372, 2461 și 2753: alte culori, alt număr de panouri). Tipul exact al vagonului 13 nu e spus de nicio sursă: e tipul vagoanelor din fotografie
- 23,264 m peste tampoane; 17,724 m între boghiuri; boghiuri Y25, ampatament 1,8 m; roți 0,92 m; cutie utilă 22 m; tara 27 t (transport-in-comun.ro, seria H)
- Model 3D: `blender/train/` (`wagon.py`, `kit.py`, cadru de probă `test_vagon13.py`; rulează cu `bpy` pe CPU, fără cost)
**Lungimi:** nu se spune o distanță în metri (tren mixt, compoziție necunoscută)
**DE LĂMURIT înainte de model:** 27 de vagoane, 8 cu marfă, din care 16 rămase la Giurgiu (Adevărul) / 16 vagoane, 7 cu marfă (România Liberă)
**Decor:** traverse de beton și lemn, piatră spartă pătată de ulei, buruieni, clădiri de gară CFR, rugină, graffiti fără text citibil, inscripții șterse. Fără sigla oficială și fără numere reale
**Nu:** vagoane cu boghiuri americane, cuplă automată americană, uși de box-car, locomotive cu bot, gări occidentale. În Europa: tampoane + cuplă cu șurub
**Fotografia de referință e doar de privit** (AP), nu se folosește ca imagine în model
**Locomotivele, cote și livrea (28 dec, 21:45):**
- 060-EA: desenul de fabrică (Wikimedia, prin Google Imagini): osii 2,25 / 2,10 / 6,10 / 2,10 / 2,25 m; roată 1,25 m; 19,80 × 3,00 × 4,50 m (Wikipedia, DB Cargo Romania). Livrea: crem, dungă albastru-închis, șasiu albastru-deschis, traversă roșie (fotografia 060-EA-225)
- 060-DA: 17,00 m, boghiu 4,10 m (loco-info.com), lățime 3,00 m (Wikipedia, ST43), roată 1,10 m (bda-train-blog). Livrea CFR Marfă: gri, dungă albă, traversă roșie, tampoane cu ramă albă. **Capcană:** desenul cu 14,90 m și două osii pe boghiu, găsit ca „060-DA”, e altă locomotivă
- Livreaua și exemplarele din noaptea aceea nu sunt cunoscute: alegerea e a noastră, pe seriile corecte. Fără numere, fără sigla oficială (doar tricolorul)
- Model: `blender/train/loco.py` (`da`, `ea`), decor comun `scena.py` (cu sau fără catenară), probe `test_loco.py`
**Trenul întreg (28 dec, 22:30):** `blender/train/travelling.py`, 16 vagoane, din care 7 cu pereți culisanți (România Liberă: 16 vagoane, 7 cu marfă). Vagonul 1 = acoperit clasic pe 2 osii, ușa deschisă, lumină (tipul vagonului jandarmilor nu e spus de nicio sursă: alegerea noastră); vagonul 13 urmat de cisternă neagră și de un vagon roșu-maro, ca în fotografia de la Giurgiu; restul ordinii e a noastră. Cisterna și descoperitul: cote uzuale, aproximative. De la vagonul 1 la 13 ies ~228 m în model: nu se rostește
