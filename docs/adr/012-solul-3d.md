# ADR 012: solul 3D e același în toate cadrele

Data: 31 dec 2026. Cerut de proprietar (11:40, ep. 007; 11:54, ep. 006).

**Ce s-a întâmplat.** Randarea se împarte pe 50 de joburi, fiecare cu 3 cadre. Terenul și iarba se generau după poziția camerei în cadrele jobului, deci fiecare job avea altă iarbă. La fiecare 3 cadre solul sărea. În plus, 22 de mostre făceau iarba subțire să „fiarbă”.
Separat, la ep. 006 a rămas în montaj un clip vechi în care Dacia era pe șină când trecea trenul.

**Reguli**
1. Lumea 3D (teren, vegetație, decor) se construiește din tot planul, niciodată din cadrele jobului. Orice număr aleator are seed fix, independent de job.
2. Iarba și stuful: minimum 40 de mostre, prag 0,02, filtru 1,9.
3. Fiecare clip 3D se măsoară cu `montaj/salt.py` (salturi la granița joburilor); `tremur.py` nu prinde defectul acesta. Apoi se privește în mișcare.
4. Când se schimbă codul unei scene, toate clipurile ei din montaj se randează din nou.
5. Două obiecte nu ocupă același loc: când trece trenul, pe linia lui nu e nimic.
