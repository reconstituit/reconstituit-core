# ADR 011: niciun obiect nu tremură (30 dec 2026, 19:24, proprietarul)
Obligatoriu la orice film și Short, împreună cu ADR 009 și 010.

**Ce s-a întâmplat (ep. 005, primul cadru):** fuzelajul avionului AN-2 sărea ±5,6 cm, de 7 ori pe secundă (15 pixeli la fiecare cadru), cât timp motorul mergea. Codul adăuga o „vibrație de motor” la tot avionul. Nu s-a văzut la verificare, pentru că planurile fuseseră privite ca imagini oprite.

**Reguli**
1. **Un vehicul care stă pe loc stă nemișcat.** Se mișcă doar piesa care chiar se mișcă: elicea, roata, rotorul. Fără vibrație adăugată din cod la corp, cameră sau decor.
2. **În mers, corpul urmează o mișcare lină** (sub 1 Hz, amplitudine de câțiva centimetri): fără oscilații rapide la rulaj, zbor, drum sau pe șină.
3. Dacă scena cere o zguduitură (impact, frână), e una singură, scurtă, legată de cuvintele naratorului și se stinge.
4. **Piesele corecte nu se ating** când se repară alta: aici elicea a rămas exact cum era.

**Verificare obligatorie, înainte de montaj și de 4K**
- `python3 montaj/tremur.py <clipuri>` pe toate clipurile 3D și generate: 0 semnalări. Pragul e 1 px la 1080p.
- Fiecare clip se verifică **în mișcare** (cadre consecutive), nu doar pe cadre oprite sau pe foaia de contact.
