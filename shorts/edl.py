"""Short-urile din ianuarie 2027 (Cuba, „Primele 72 de ore”). Segment: (replică, primul cuvânt, ultimul [incl.], textul afișat, [planuri], opțiuni).
Plan: (clip, x 0..1, zoom de start, zoom de final, pondere, cuvântul de la care începe, secunda din clip). sfx: (efect, clip sau None, întârziere, dB)."""
F=("POVESTEA COMPLETĂ","E PE CANAL")
UZINA=dict(name="uzina",speed=1.08,music="vault_run",head=("UZINA FANTOMĂ","PLĂTITĂ DE ROMÂNIA"),end=F,seg=[
("c01_01",0,99,"Pe țărmul de est al Cubei e o uzină care n-a pornit niciodată.",[("m_uzina_ruina_v",.5,1.0,1.06,1.0,None,.3)],{}),
("c01_02",0,99,"Hale goale. Conducte. Coșuri. În ea sunt îngropați și bani românești.",[("s1_hala",.5,1.0,1.1,1.0),("s1_hala",.5,1.45,1.6,1.0,"În",1.8)],{}),
("c09_04",0,99,"Iar în 1975, semnează. Noi ajutăm Cuba să facă nichel. Cuba ne plătește cu nichel.",[("s1_lazi",.5,1.0,1.08,1.0),("m_uzina_creste_v",.5,1.0,1.05,1.0,"Noi",.4),("s1_minereu",.5,1.0,1.1,1.0,"Cuba#2")],{"tag":"1975 · CEAUȘESCU LA HAVANA"}),
("c11_01",0,99,"Decembrie 1989. Ceaușescu cade.",[("s1_steag",.5,1.0,1.1,1.0,None,2.0)],{}),
("c11_02",0,99,"Doi ani mai târziu dispare și Uniunea Sovietică. Iar la Las Camariocas se oprește tot.",[("m_uzina_creste_v",.35,1.3,1.4,1.0,None,3.6),("m_uzina_ruina_v",.5,1.2,1.3,1.0,"Iar",1.6)],{}),
("c11_08",0,99,"Și exact atunci, România face ceva greu de crezut.",[("s1_stampila",.5,1.0,1.08,1.0)],{}),
("c11_09",0,99,"În februarie 1995, semnează din nou. Mai trimite utilaje pentru uzina la care nu mai lucra nimeni.",[("s1_stampila",.5,1.4,1.55,1.0,None,1.6),("s1_lazi",.5,1.35,1.5,1.0,"Mai",1.6)],{"tag":"FEBRUARIE 1995"}),
("c12_03",0,99,"Trec aproape 20 de ani. Datoria crește, din dobândă. Ajunge la 1 miliard 741 de milioane.",[("s1_hala",.3,1.5,1.65,1.0,None,.6),("s1_monede",.5,1.0,1.1,1.0,"Ajunge")],{"big":("1.741.000.000","DE RUBLE","miliard")}),
("c12_04",0,99,"Numai că nu în dolari. Și nici în lei. În ruble transferabile. O monedă care nu mai există.",[("s1_hala",.7,1.35,1.5,1.0,None,2.2),("s1_monede",.5,1.45,1.7,1.0,"În",1.4)],{}),
("c18_09",0,99,"Rubla în care le-am vândut a murit. Uzina n-a trăit niciodată.",[("m_uzina_ruina_v",.5,1.0,1.06,1.0,None,1.2)],{"end":1}),
],sfx=[("wind_forest","m_uzina_ruina_v",0,-29),("rain_soft","s1_hala",0,-27),("steel_door","s1_lazi",.2,-30),("sack","s1_minereu",0,-24),("raid_shouts","s1_steag",0,-34),("breach","s1_stampila",.5,-27),("money","s1_monede",.1,-26)])
MINUTE=dict(name="sase_minute",speed=1.05,music="heist",lab="SCENARIU",head=("ȘASE MINUTE","ATÂT AI AVEA"),end=("SCRIE ÎN COMENTARII","CINE O ARE LA TINE"),endy=1510,seg=[
("a01",0,99,"1 și 52, noaptea. Telefoanele sună în tot orașul.",[("s2_bloc",.5,1.0,1.08,1.0),("s2_telefon",.5,1.0,1.1,1.0,"Telefoanele")],{"real":1}),
("a02",0,99,"Un om se uită la telefon. Crede că vine vântul.",[("s2_om",.5,1.0,1.08,1.0)],{"real":1}),
("a03",0,99,"Se culcă la loc.",[("s2_om",.5,1.4,1.5,1.0,None,1.8)],{"real":1}),
("a04",0,99,"Nu era vântul.",[("s2_geam",.5,1.0,1.12,1.0)],{"real":1}),
("a05",0,99,"Șase minute. Atât a avut Galațiul.",[("s2_ceas",.5,1.0,1.12,1.0)],{"real":1,"big":("6 MINUTE","GALAȚI, 29 MAI 2026","minute")}),
("a06",0,99,"S-a întâmplat pe bune, pe 29 mai. Doi oameni au ajuns la spital.",[("s2_ceas",.5,1.4,1.6,1.0,None,1.6),("s2_geam",.5,1.35,1.5,1.0,"Doi",1.4)],{"real":1}),
("a10",0,99,"Dacă, într-o noapte, ai avea și tu șase minute?",[("s2_bloc",.5,1.3,1.45,1.0,None,1.8)],{}),
("d09",0,99,"Scara se umple. Papuci. Pături. O pisică într-un rucsac.",[("s2_trepte",.5,1.0,1.08,1.0),("s2_scara",.5,1.0,1.1,1.0,"Papuci")],{}),
("a11",0,99,"Adăpostul e încuiat.",[("s2_lacat",.5,1.0,1.12,1.0)],{}),
("a12",0,99,"Cine are cheia?",[("s2_borcan",.5,1.0,1.1,1.0)],{}),
("k15",0,99,"Întreabă mâine. La tine în bloc, cine are cheia?",[("s2_dumitru",.5,1.0,1.08,1.0)],{"end":1}),
],sfx=[("phone_line","s2_telefon",0,-32),("rain_soft","s2_geam",0,-30),("tick","s2_ceas",.1,-28),("steps_leaves","s2_scara",0,-30),("steel_door","s2_lacat",.1,-24),("money","s2_borcan",0,-27)])
ARO=dict(name="aro",speed=1.08,music="vault_run",head=("400 DE ARO","PE DRUMURILE CUBEI"),end=F,seg=[
("c10_01",4,99,"Trimitem și mașini. ARO.",[("m_aro_drum_v",.5,1.0,1.06,1.0,None,.4)],{}),
("c10_02",0,99,"Un tehnician de la uzina din Câmpulung a povestit cum a ajuns în Cuba, să aibă grijă de aproape 400 dintre ele.",[("m_aro_chei_v",.5,1.0,1.05,1.0,None,.2),("m_aro_chei_v",.5,1.25,1.35,1.0,"să",3.0)],{"tag":"ANII ’80 · CUBA"}),
("c10_03",0,99,"În vreo 35 de zile, a făcut turul insulei. Din service în service.",[("m_aro_drum_v",.5,1.0,1.08,1.0,None,2.0)],{}),
("c10_04",0,99,"A găsit zahăr pe cartelă, în țara zahărului.",[("s3_lingura",.5,1.0,1.1,1.0)],{}),
("c10_05",0,99,"Apoi, într-o zi, o Volga neagră i-a zgâriat mașina.",[("s3_volga",.5,1.0,1.1,1.0)],{}),
("c10_06",0,99,"El a cerut dreptate. S-a ajuns la proces.",[("s3_proces",.5,1.0,1.1,1.0)],{}),
("c10_07",0,99,"În opt zile, era în avion spre casă.",[("s3_avion",.5,1.0,1.1,1.0)],{"end":1}),
],sfx=[("car_gravel","m_aro_drum_v",0,-20),("crow","m_aro_chei_v",.6,-34),("tick","s3_lingura",.2,-28),("breach","s3_volga",.4,-27),("court_room","s3_proces",0,-31),("train_ride","s3_avion",0,-30)])
TRABUC=dict(name="trabucuri",speed=1.06,music="memory_piano",head=("PEDEAPSA A SEMNAT-O","DUPĂ CE ȘI-A LUAT TRABUCURILE"),end=F,seg=[
("c06_01",0,99,"Kennedy alege altă armă. Taie orice comerț cu insula.",[("s4_birou",.5,1.0,1.08,1.0),("s4_lacat",.5,1.0,1.1,1.0,"Taie")],{"tag":"1962 · WASHINGTON"}),
("c06_02",0,99,"Purtătorul lui de cuvânt a povestit mai târziu ce s-a întâmplat cu o seară înainte.",[("s4_birou",.5,1.35,1.5,1.0,None,1.2)],{}),
("c06_03",0,99,"Președintele îl trimite după trabucuri cubaneze. Cât mai multe.",[("s4_om",.5,1.0,1.1,1.0)],{}),
("c06_04",0,99,"Dimineața are peste 1000. Abia atunci semnează.",[("s4_cutie",.5,1.0,1.1,1.0),("s4_penita",.5,1.0,1.12,1.0,"Abia")],{"big":("PESTE 1.000","DE TRABUCURI","1000")}),
("c06_05",0,99,"Embargoul acela ține și astăzi.",[("s4_lacat",.5,1.3,1.5,1.0,None,1.6)],{"end":1,"note":"După mărturia lui Pierre Salinger, purtătorul de cuvânt"}),
],sfx=[("van_pass","s4_om",0,-29),("rain_soft","s4_om",0,-33),("cabinet","s4_cutie",.1,-25),("paper","s4_penita",.1,-26),("wire_snap","s4_lacat",.1,-30)])
CREDE=dict(name="omul_care_nu_crede",speed=1.06,music="heist",lab="SCENARIU",head=("40 DE SECUNDE","CARE AU GOLIT UN BLOC"),end=("TU AI FI","DAT MAI DEPARTE?"),endy=1510,seg=[
("i02",0,99,"Pe telefoane apare un filmuleț. 40 de secunde. Coloane de mașini, pe un pod.",[("s5_cade",.5,1.0,1.06,1.0),("s5_telefon",.5,1.0,1.1,1.0,"40")],{}),
("i03",0,99,"Au trecut podul!",[("s5_telefon",.5,1.35,1.5,1.0,None,1.8)],{"dlg":1}),
("i04",0,99,"Îl trimite unul care se temea de război. Și unul care râdea de el.",[("s5_telefon",.4,1.2,1.3,1.0,None,.4)],{}),
("i05",0,99,"În câteva minute, toată scara fuge. Genți. Copii. Cineva cade.",[("s5_fuga",.5,1.0,1.1,1.0)],{}),
("i06",0,99,"Irina strigă. N-o aude nimeni.",[("s5_irina",.5,1.0,1.08,1.0)],{}),
("i07",0,99,"Stați! Cine a filmat asta?",[("s5_irina",.5,1.35,1.5,1.0,None,1.4)],{"dlg":1}),
("i08",0,99,"Dumitru nu crede nimic pe cuvânt. Așa că nu crede nici asta.",[("s5_lupa",.5,1.0,1.1,1.0)],{}),
("i09",0,99,"Ce scrie pe indicatorul ăla?",[("s5_lupa",.5,1.35,1.5,1.0,None,.6)],{"dlg":1}),
("i10",0,99,"Nu scria în română. Filmulețul era vechi. Din altă țară.",[("s5_telefon",.5,1.5,1.7,1.0,None,2.0)],{}),
("i13",0,99,"I-a oprit omul care nu crede orice.",[("s5_liniste",.5,1.0,1.08,1.0)],{"end":1}),
],sfx=[("phone_line","s5_telefon",0,-34),("raid_shouts","s5_fuga",0,-27),("steps_leaves","s5_fuga",0,-26),("tick","s5_lupa",.1,-31)])
SUB=dict(name="umbra",speed=1.05,music="vault_run",head=("O SINGURĂ MÂNĂ RIDICATĂ","A OPRIT TORPILA NUCLEARĂ"),end=F,seg=[
("c07_07",1,99,"Cel mai periculos moment nu se vede. E sub apă.",[("m_sub_v",.45,1.0,1.06,1.0,None,.2)],{"tag":"27 OCTOMBRIE 1962"}),
("c07_08",0,99,"Un submarin sovietic e hăituit de navele americane. Afară cad grenade de avertizare. Înăuntru sunt aproape 50 de grade.",[("m_sub_v",.45,1.2,1.3,1.0,None,2.6),("m_sub_semnal_v",.42,1.0,1.06,1.0,"Afară",.8),("s6_radio",.5,1.0,1.1,1.0,"Înăuntru")],{}),
("c07_09",0,99,"N-are legătură cu Moscova. Căpitanul crede că sus poate a început războiul.",[("s6_radio",.5,1.35,1.5,1.0,None,1.6),("m_sub_semnal_v",.42,1.2,1.3,1.0,"Căpitanul",2.6)],{}),
("c07_10",0,99,"Iar americanii nu știu ce are la bord. O torpilă nucleară.",[("s6_torpila",.5,1.0,1.12,1.0)],{}),
("c07_11",0,99,"Potrivit mai multor mărturii, un singur ofițer se opune. Vasili Arhipov.",[("s6_sala",.5,1.0,1.12,1.0)],{}),
("c07_12",0,99,"El și-a micșorat mereu rolul. Dar submarinul iese la suprafață fără să tragă.",[("s6_sala",.5,1.35,1.5,1.0,None,1.8),("m_sub_urca_v",.5,1.0,1.1,1.0,"Dar")],{"end":1}),
],sfx=[("furnace","m_sub_v",0,-30),("breach","m_sub_semnal_v",.4,-20),("phone_line","s6_radio",0,-30),("coupling","s6_torpila",.2,-26),("tick","s6_sala",.1,-30)])
