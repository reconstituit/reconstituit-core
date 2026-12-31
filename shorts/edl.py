"""Short-urile din ianuarie 2027 (Cuba, „Primele 72 de ore”). Segment: (replică, primul cuvânt, ultimul [incl.], textul afișat, [planuri], opțiuni).
Plan: (clip, x 0..1, zoom de start, zoom de final, pondere, cuvântul de la care începe, secunda din clip). sfx: (efect, clip sau None, întârziere, dB)."""
F=("APARE ÎN CURÂND","ABONEAZĂ-TE")   # Short-urile ies înaintea filmului (proprietarul, 30 dec 2026, 12:38): vocea spune că urmează și cheamă la abonare
P4=("FILMUL ÎNTREG","E PE CANAL")   # după ce filmul e public
PB4="Filmul întreg, Primele 72 de ore, e pe canal. Abonează-te, ca să nu-l ratezi pe următorul."
ANC="Filmul întreg, Totul despre Cuba, apare în curând pe canal. Abonează-te, ca să fii anunțat când iese."; AN4="Filmul întreg, Primele 72 de ore, apare în curând pe canal. Abonează-te, ca să fii anunțat când iese."
UZINA=dict(name="uzina",speed=1.08,music="vault_run",head=("UZINA FANTOMĂ","PLĂTITĂ DE ROMÂNIA"),end=F,seg=[
("c01_01",0,99,"Pe țărmul de est al Cubei e o uzină care n-a pornit niciodată.",[("m_uzina_ruina_v",.5,1.0,1.06,1.0,None,.3)],{}),
("c01_02",0,99,"Hale goale. Conducte. Coșuri. În ea sunt îngropați și bani românești.",[("s1_hala",.5,1.0,1.14,1.0)],{}),
("c09_04",0,99,"Iar în 1975, semnează. Noi ajutăm Cuba să facă nichel. Cuba ne plătește cu nichel.",[("s1_lazi",.5,1.0,1.08,1.0),("m_uzina_creste_v",.5,1.0,1.05,1.0,"Noi",.4),("s1_minereu",.5,1.0,1.1,1.0,"Cuba#2")],{"tag":"1975 · CEAUȘESCU LA HAVANA"}),
("c11_01",0,99,"Decembrie 1989. Ceaușescu cade.",[("s1_steag",.5,1.0,1.1,1.0,None,2.0)],{}),
("c11_02",0,99,"Doi ani mai târziu dispare și Uniunea Sovietică. Iar la Las Camariocas se oprește tot.",[("v1_schelet",.5,1.0,1.08,1.0),("v1_poarta",.5,1.0,1.08,1.0,"Iar")],{}),
("c11_08",0,99,"Și exact atunci, România face ceva greu de crezut.",[("s1_stampila",.5,1.0,1.08,1.0)],{}),
("c11_09",0,99,"În februarie 1995, semnează din nou. Mai trimite utilaje pentru uzina la care nu mai lucra nimeni.",[("v1_semneaza",.5,1.0,1.08,1.0),("v1_tambur",.5,1.0,1.08,1.0,"Mai")],{"tag":"FEBRUARIE 1995"}),
("c12_03",0,99,"Trec aproape 20 de ani. Datoria crește, din dobândă. Ajunge la 1 miliard 741 de milioane.",[("v1_calendar",.5,1.0,1.08,1.0),("s1_monede",.5,1.0,1.1,1.0,"Ajunge")],{"big":("1.741.000.000","DE RUBLE","miliard")}),
("c12_04",0,99,"Numai că nu în dolari. Și nici în lei. În ruble transferabile. O monedă care nu mai există.",[("v1_lei",.5,1.0,1.08,1.0),("v1_registru",.5,1.0,1.08,1.0,"În"),("v1_seif",.5,1.0,1.08,1.0,"O")],{}),
("c18_09",0,99,"Rubla în care le-am vândut a murit. Uzina n-a trăit niciodată.",[("m_uzina_ruina4_v",.5,1.0,1.04,1.0)],{}),
("anc",0,99,ANC,[("m_uzina_ruina3_v",.5,1.0,1.04,1.0),("m_uzina_ruina2_v",.5,1.0,1.04,1.0,"Abonează-te")],{"end":1}),
],sfx=[("wind_forest","m_uzina_ruina_v",0,-29),("rain_soft","s1_hala",0,-27),("steel_door","s1_lazi",.2,-30),("sack","s1_minereu",0,-24),("raid_shouts","s1_steag",0,-34),("breach","s1_stampila",.5,-27),("money","s1_monede",.1,-26)])
MINUTE=dict(name="sase_minute",speed=1.05,music="heist",lab="SCENARIU",head=("ȘASE MINUTE","ATÂT AI AVEA"),end=F,seg=[
("a01",0,99,"1 și 52, noaptea. Telefoanele sună în tot orașul.",[("s2_bloc",.5,1.0,1.08,1.0),("s2_telefon",.5,1.0,1.1,1.0,"Telefoanele")],{"real":1}),
("a02",0,99,"Un om se uită la telefon. Crede că vine vântul.",[("s2_om",.5,1.0,1.08,1.0)],{"real":1}),
("a03",0,99,"Se culcă la loc.",[(">",)],{"real":1}),
("a04",0,99,"Nu era vântul.",[("s2_geam",.5,1.0,1.12,1.0)],{"real":1}),
("a05",0,99,"Șase minute. Atât a avut Galațiul.",[("s2_ceas",.5,1.0,1.12,1.0)],{"real":1,"big":("6 MINUTE","GALAȚI, 29 MAI 2026","minute")}),
("a06",0,99,"S-a întâmplat pe bune, pe 29 mai. Doi oameni au ajuns la spital.",[("v2_strada",.5,1.0,1.08,1.0),("v2_spital",.5,1.0,1.08,1.0,"Doi")],{"real":1}),
("a10",0,99,"Dacă, într-o noapte, ai avea și tu șase minute?",[("v2_cer",.5,1.0,1.08,1.0)],{}),
("d09",0,99,"Scara se umple. Papuci. Pături. O pisică într-un rucsac.",[("s2_trepte",.5,1.0,1.08,1.0),("s2_scara",.5,1.0,1.1,1.0,"Papuci")],{}),
("a11",0,99,"Adăpostul e încuiat.",[("s2_lacat",.5,1.0,1.12,1.0)],{}),
("a12",0,99,"Cine are cheia?",[("s2_borcan",.5,1.0,1.1,1.0)],{}),
("k15",0,99,"Întreabă mâine. La tine în bloc, cine are cheia?",[("s2_dumitru",.5,1.0,1.08,1.0)],{}),
("an4",0,99,AN4,[("v2_scara",.5,1.0,1.08,1.0),("v2_usa",.5,1.0,1.08,1.0,"Abonează-te")],{"end":1}),
],sfx=[("phone_line","s2_telefon",0,-32),("rain_soft","s2_geam",0,-30),("tick","s2_ceas",.1,-28),("steps_leaves","s2_scara",0,-30),("steel_door","s2_lacat",.1,-24),("money","s2_borcan",0,-27)])
ARO=dict(name="aro",speed=1.08,music="vault_run",head=("400 DE ARO","PE DRUMURILE CUBEI"),end=F,seg=[
("c10_01",4,99,"Trimitem și mașini. ARO.",[("m_aro_drum_v",.5,1.0,1.06,1.0,None,.4)],{}),
("c10_02",0,99,"Un tehnician de la uzina din Câmpulung a povestit cum a ajuns în Cuba, să aibă grijă de aproape 400 dintre ele.",[("m_aro_chei_v",.5,1.0,1.05,1.0,None,.2),("v3_atelier",.5,1.0,1.08,1.0,"să")],{"tag":"ANII ’80 · CUBA"}),
("c10_03",0,99,"În vreo 35 de zile, a făcut turul insulei. Din service în service.",[("v3_drum",.5,1.0,1.08,1.0)],{}),
("c10_04",0,99,"A găsit zahăr pe cartelă, în țara zahărului.",[("s3_lingura",.5,1.0,1.1,1.0)],{}),
("c10_05",0,99,"Apoi, într-o zi, o Volga neagră i-a zgâriat mașina.",[("s3_volga",.5,1.0,1.1,1.0)],{}),
("c10_06",0,99,"El a cerut dreptate. S-a ajuns la proces.",[("s3_proces",.5,1.0,1.1,1.0)],{}),
("c10_07",0,99,"În opt zile, era în avion spre casă.",[("s3_avion",.5,1.0,1.1,1.0)],{}),
("anc",0,99,ANC,[("v3_apus",.5,1.0,1.08,1.0),("v3_port",.5,1.0,1.08,1.0,"Abonează-te")],{"end":1}),
],sfx=[("car_gravel","m_aro_drum_v",0,-20),("crow","m_aro_chei_v",.6,-34),("tick","s3_lingura",.2,-28),("breach","s3_volga",.4,-27),("court_room","s3_proces",0,-31),("train_ride","s3_avion",0,-30)])
TRABUC=dict(name="trabucuri",speed=1.06,music="memory_piano",head=("PEDEAPSA A SEMNAT-O","DUPĂ CE ȘI-A LUAT TRABUCURILE"),end=F,seg=[
("c06_01",0,99,"Kennedy alege altă armă. Taie orice comerț cu insula.",[("s4_birou",.5,1.0,1.08,1.0),("s4_lacat",.5,1.0,1.1,1.0,"Taie")],{"tag":"1962 · WASHINGTON"}),
("c06_02",0,99,"Purtătorul lui de cuvânt a povestit mai târziu ce s-a întâmplat cu o seară înainte.",[("v4_masina",.5,1.0,1.08,1.0)],{}),
("c06_03",0,99,"Președintele îl trimite după trabucuri cubaneze. Cât mai multe.",[("s4_om",.5,1.0,1.1,1.0)],{}),
("c06_04",0,99,"Dimineața are peste 1000. Abia atunci semnează.",[("s4_cutie",.5,1.0,1.1,1.0),("s4_penita",.5,1.0,1.12,1.0,"Abia")],{"big":("PESTE 1.000","DE TRABUCURI","1000")}),
("c06_05",0,99,"Embargoul acela avea să țină peste 60 de ani.",[("v4_port",.5,1.0,1.08,1.0)],{"note":"După mărturia lui Pierre Salinger, purtătorul de cuvânt"}),
("anc",0,99,ANC,[("v4_vapor",.5,1.0,1.08,1.0),("v4_vitrina",.5,1.0,1.08,1.0,"Abonează-te")],{"end":1}),
],sfx=[("van_pass","s4_om",0,-29),("rain_soft","s4_om",0,-33),("cabinet","s4_cutie",.1,-25),("paper","s4_penita",.1,-26),("wire_snap","s4_lacat",.1,-30)])
CREDE=dict(name="omul_care_nu_crede",speed=1.06,music="heist",lab="SCENARIU",head=("40 DE SECUNDE","CARE AU GOLIT UN BLOC"),end=F,seg=[
("i02",0,99,"Pe telefoane apare un filmuleț. 40 de secunde. Coloane de mașini, pe un pod.",[("s5_cade",.5,1.0,1.06,1.0),("s5_telefon",.5,1.0,1.1,1.0,"40")],{}),
("i03",0,99,"Au trecut podul!",[("v5_grup",.5,1.0,1.08,1.0)],{"dlg":1}),
("i04",0,99,"Îl trimite unul care se temea de război. Și unul care râdea de el.",[(">",),("v5_balcon",.5,1.0,1.08,1.0,"Și")],{}),
("i05",0,99,"În câteva minute, toată scara fuge. Genți. Copii. Cineva cade.",[("s5_fuga",.5,1.0,1.1,1.0)],{}),
("i06",0,99,"Irina strigă. N-o aude nimeni.",[("s5_irina",.5,1.0,1.08,1.0)],{}),
("i07",0,99,"Stați! Cine a filmat asta?",[(">",)],{"dlg":1}),
("i08",0,99,"Dumitru nu crede nimic pe cuvânt. Așa că nu crede nici asta.",[("s5_lupa",.5,1.0,1.1,1.0)],{}),
("i09",0,99,"Ce scrie pe indicatorul ăla?",[("v5_indicator",.5,1.0,1.08,1.0)],{"dlg":1}),
("i10",0,99,"Nu scria în română. Filmulețul era vechi. Din altă țară.",[("v5_harta",.5,1.0,1.08,1.0)],{}),
("i13",0,99,"I-a oprit omul care nu crede orice.",[("s5_liniste",.5,1.0,1.08,1.0)],{}),
("an4",0,99,AN4,[("v5_dimineata",.5,1.0,1.08,1.0),("v5_radio",.5,1.0,1.08,1.0,"Abonează-te")],{"end":1}),
],sfx=[("phone_line","s5_telefon",0,-34),("raid_shouts","s5_fuga",0,-27),("steps_leaves","s5_fuga",0,-26),("tick","s5_lupa",.1,-31)])
SUB=dict(name="umbra",speed=1.05,music="vault_run",head=("O SINGURĂ MÂNĂ RIDICATĂ","A OPRIT TORPILA NUCLEARĂ"),end=F,seg=[
("c07_07",1,99,"Cel mai periculos moment nu se vede. E sub apă.",[("m_sub_v",.45,1.0,1.06,1.0,None,.2)],{"tag":"27 OCTOMBRIE 1962"}),
("c07_08",0,99,"Un submarin sovietic e hăituit de navele americane. Afară cad grenade de avertizare. Înăuntru sunt aproape 50 de grade.",[("v6_punte",.5,1.0,1.08,1.0),("m_sub_semnal_v",.42,1.0,1.06,1.0,"Afară",.4),("s6_radio",.5,1.0,1.1,1.0,"Înăuntru")],{}),
("c07_09",0,99,"N-are legătură cu Moscova. Căpitanul crede că sus poate a început războiul.",[("v6_harta",.5,1.0,1.08,1.0),("v6_distrugator",.5,1.0,1.08,1.0,"Căpitanul")],{}),
("c07_10",0,99,"Iar americanii nu știu ce are la bord. O torpilă nucleară.",[("s6_torpila",.5,1.0,1.12,1.0)],{}),
("c07_11",0,99,"Potrivit mai multor mărturii, un singur ofițer se opune. Vasili Arhipov.",[("s6_sala",.5,1.0,1.12,1.0)],{}),
("c07_12",0,99,"El și-a micșorat mereu rolul. Dar submarinul iese la suprafață fără să tragă.",[("v6_veteran",.5,1.0,1.08,1.0),("m_sub_urca_v",.5,1.0,1.06,1.0,"Dar")],{}),
("anc",0,99,ANC,[("v6_zori",.5,1.0,1.08,1.0),("v6_mare",.5,1.0,1.08,1.0,"Abonează-te")],{"end":1}),
],sfx=[("furnace","m_sub_v",0,-30),("breach","m_sub_semnal_v",.4,-20),("phone_line","s6_radio",0,-30),("coupling","s6_torpila",.2,-26),("tick","s6_sala",.1,-30)])
AVION=dict(name="avion",speed=1.06,music="vault_run",head=("20 DE OAMENI","5 SCAUNE"),end=F,seg=[
("e5a02",0,99,"În avionul ăsta sunt 5 scaune. Urcă 20 de oameni.",[("m_an2_asambl_v",.5,1.0,1.05,1.0)],{"tag":"LÂNGĂ ARAD · 3 IULIE 1980"}),
("e5a04",0,99,"Motorul pornește și se oprește.",[("m_an2_porn_v",.5,1.0,1.05,1.0)],{}),
("e5a05",0,99,"Încă o dată. Se oprește iar.",[(">",)],{}),
("e5f01",0,99,"Radarul vede ce zboară sus. Așa că Aurel zboară jos. Foarte jos.",[("m_an2_peste_v",.5,1.0,1.04,1.0),("m_an2_umbra_v",.5,1.0,1.04,1.0,"Așa",.2)],{}),
("e5f02",0,99,"5 metri. 10. Cât un bloc cu 3 etaje.",[("m_an2_jos_v",.5,1.0,1.03,1.0,None,.6)],{"big":("5 METRI","DEASUPRA PĂMÂNTULUI","5")}),
("e5f03",0,99,"La înălțimea asta, un stâlp poate să te oprească.",[("m_an2_cabluri_v",.5,1.0,1.04,1.0,None,.4)],{}),
("an5",0,99,"Au reușit? Filmul întreg apare în curând pe canal. Abonează-te, ca să fii anunțat când iese.",[("m_an2_sus_v",.5,1.0,1.04,1.0),("m_an2_porumb_v",.5,1.0,1.03,1.0,"Abonează-te",.2)],{"end":1}),
],sfx=[("wind_forest","m_an2_asambl_v",0,-30),("train_ride","m_an2_jos_v",0,-32)])
SINA=dict(name="pe_sine",speed=1.06,music="heist",head=("CU DACIA","PE CALEA FERATĂ"),end=F,seg=[
("e6a01",0,99,"Noaptea de 15 iulie 1988. Un tren internațional pleacă spre Ungaria.",[("d_astept_v",.5,1.0,1.04,1.0),("d_tren_v",.5,1.0,1.04,1.0,"Un",1.2)],{}),
("e6a02",0,99,"După el, pe aceleași șine, vine altceva.",[("d_apare_v",.5,1.0,1.05,1.0,None,1.4)],{}),
("e6a03",0,99,"O Dacie!",[("d_langa_v",.5,1.0,1.03,1.0,None,.5)],{}),
("e6a04",0,99,"Fără locomotivă, fără bilet, cu o familie înăuntru.",[("d_sofer_v",.5,1.0,1.04,1.0,None,.4)],{"tag":"DUPĂ RAPORTUL SECURITĂȚII"}),
("e6a05",0,99,"În față sunt 5 kilometri de șină și o graniță păzită. Grănicerii au ordin să tragă.",[("d_granita_v",.5,1.0,1.04,1.0,None,.6),("d_foisor_v",.5,1.0,1.04,1.0,"Grănicerii",.8)],{"big":("5 KM","PÂNĂ LA GRANIȚĂ","5")}),
("an6",0,99,"Cum a trecut? Filmul întreg apare în curând pe canal. Abonează-te, ca să fii anunțat când iese.",[("d_roata_v",.5,1.0,1.04,1.0),("d_final_v",.5,1.0,1.04,1.0,"Abonează-te",.6)],{"end":1}),
],sfx=[("train_ride","d_tren_v",0,-20),("night_crickets","d_astept_v",0,-30),("night_crickets","d_apare_v",0,-30),("steel_door","d_langa_v",0,-34)])
AUTOSTOP=dict(name="autostop",speed=1.06,music="vault_run",head=("CEAUȘESCU","LA AUTOSTOP"),end=F,seg=[
("e7a01",0,99,"Un câmp de orz lângă Titu. 22 decembrie 1989.",[("au_mana",.5,1.0,1.04,1.0,None,.0),("p_ateriz_v",.5,1.0,1.03,1.0,"22",1.6)],{}),
("e7a02",0,99,"La marginea șoselei, doi bătrâni încearcă să oprească o mașină.",[("au_drum",.5,1.0,1.05,1.0)],{}),
("e7a03",0,99,"O mașină trece. Încă una trece.",[("p_trece_v",.5,1.0,1.03,1.0,None,1.0)],{}),
("e7a04",0,99,"Cu o oră în urmă, oamenii ăștia conduceau România.",[("au_birou",.5,1.0,1.06,1.0)],{"tag":"BUCUREȘTI"}),
("e7a05",0,99,"În ziua aceea, Nicolae Ceaușescu a făcut autostopul. L-au luat, pe rând, 4 mașini.",[("p_rosie_v",.5,1.0,1.03,1.0,None,.8),("p_patru_v",.5,1.0,1.04,1.0,"L-au",.6)],{}),
("e7a06",0,99,"Și fiecare șofer a căutat același lucru: un loc unde să-l lase.",[("p_dreapta_v",.5,1.0,1.03,1.0,None,.4)],{}),
("an7",0,99,"Ziua aceea, ceas cu ceas, apare în curând pe canal. Abonează-te, ca să fii anunțat când iese filmul.",[("p_drum_s_v",.5,1.0,1.03,1.0),("p_faruri_v",.5,1.0,1.03,1.0,"Abonează-te",.6)],{"end":1}),
],sfx=[("wind_forest","au_drum",0,-29),("van_pass","p_trece_v",.2,-24),("car_gravel","p_dreapta_v",.6,-26),("night_crickets","p_faruri_v",0,-31)])
# Datoria Cubei (cerut de proprietar, 31 dec 2026, 01:34). Cifra: 1.741.566.698 ruble transferabile (Ministerul Finanțelor, Profit.ro, Curtea de Conturi); valoarea în bani de azi nu se știe, deci nu se spune
DATORIE=dict(name="datorie",speed=1.07,music="memory_piano",head=("1.741.000.000","NE DATOREAZĂ CUBA"),end=F,seg=[
("dat01",0,99,"Cuba îi datorează României 1 miliard 741 de milioane. Și a cerut să ștergem tot.",[("dt_teanc",.5,1.0,1.05,1.0),("dt_guma",.5,1.0,1.06,1.0,"Și",.3)],{}),
("c12_04",0,99,"Numai că nu în dolari. Și nici în lei. În ruble transferabile. O monedă care nu mai există.",[("dt_ghiseu",.5,1.0,1.05,1.0),("dt_nisip",.5,1.0,1.05,1.0,"ruble",.2)],{"big":("RUBLE","TRANSFERABILE","ruble")}),
("c09_07",0,99,"În 82, România mai deschide un credit. 84 de milioane de ruble.",[("dt_port",.5,1.0,1.04,1.0,None,.3)],{"tag":"30 SEPTEMBRIE 1982"}),
("c09_08",0,99,"Utilaje. Piese. Specialiști. Totul pe datorie.",[("dt_roata",.5,1.0,1.06,1.0)],{}),
("c11_10",0,99,"Cuba promite nichel. Din a doua jumătate a lui 97.",[("dt_mina",.5,1.0,1.05,1.0)],{"tag":"LEGEA 103 DIN 1995"}),
("c11_12",0,99,"Dacă a venit vreodată vreun gram, n-am găsit nicio urmă.",[("dt_chei",.5,1.0,1.05,1.0)],{}),
("c12_05",0,99,"Cât înseamnă în bani adevărați? Nimeni nu știe.",[("dt_masina",.5,1.0,1.05,1.0)],{}),
("c12_07",0,99,"În 2018, România încearcă altfel. Să fie plătită în medicamente împotriva cancerului.",[("v1_semneaza",.5,1.0,1.06,1.0),("dt_fiole",.5,1.0,1.05,1.0,"Să")],{"tag":"DECEMBRIE 2018"}),
("dat02",0,99,"Răspunsul Havanei? Nu.",[("dt_usa",.5,1.0,1.04,1.0)],{}),
("anc",0,99,ANC,[("dt_dosar",.5,1.0,1.04,1.0),("dt_malecon",.5,1.0,1.04,1.0,"Abonează-te")],{"end":1}),
],sfx=[("money","dt_teanc",.1,-30),("sack","dt_nisip",0,-30),("steel_door","dt_roata",.2,-32),("steel_door","dt_usa",.9,-26),("rain_soft","dt_malecon",0,-30)])

# Povestea Daciei (ordinea scenelor: proprietarul, 31 dec 2026, 12:04)
DACIA=dict(name="dacia_povestea",speed=1.06,music="heist",head=("FUGA CU DACIA","PE CALEA FERATĂ"),end=("CURÂND PE YOUTUBE","ABONEAZĂ-TE"),seg=[
("e6f09",0,99,"O Dacie a ieșit din România pe calea ferată.",[("d_granita_v",.5,1.0,1.04,1.0,None,.7)],{}),
("ps01",0,99,"Un muncitor din Oradea a lucrat la ea 48 de zile.",[("d_roata_v",.5,1.0,1.04,1.0)],{}),
("e6c08",0,99,"Face rost de 4 jenți. Le taie și le modifică, până calcă exact pe șină.",[("patru",.5,1.0,1.0,1.0),("r6_soapte",.42,1.0,1.05,1.0,"Le"),("d_banda2",.60,1.0,1.04,1.0,"calcă")],{}),
("e6a01",0,99,"Noaptea de 15 iulie 1988. Un tren internațional pleacă spre Ungaria.",[("r6_ceas_gara",.39,1.0,1.05,1.0),("d_tren_v",.5,1.0,1.04,1.0,"Un",1.2)],{}),
("e6a02",0,99,"După el, pe aceleași șine, vine altceva.",[("d_apare_v",.5,1.0,1.05,1.0,None,1.4)],{}),
("e6a03",0,99,"O Dacie!",[("d_apare2",.54,1.0,1.03,1.0,None,3.4)],{}),
("e6a04",0,99,"Fără locomotivă, fără bilet, cu o familie înăuntru.",[("d_langa_v",.5,1.0,1.03,1.0,None,.5),("trei",.5,1.0,1.0,1.0,"cu",0.)],{"tag":"DUPĂ RAPORTUL SECURITĂȚII"}),
("e6f07",0,99,"Ordinul era întâi somația, apoi focul.",[("d_foisor_v",.5,1.0,1.04,1.0,None,.8)],{}),
("e6f08",0,99,"Directorul de la arhivă spune că au fost luați prin surprindere. Nu l-au putut opri.",[("d_lateral",(.45,.52),1.0,1.03,1.0,None,.2),("d_spate",.58,1.0,1.04,1.0,"Nu")],{}),
("e6g12",12,24,"Iar grănicerii primesc o temă: cum oprești o mașină care vine pe șine?",[("r6_bariera",(.76,.40),1.0,1.04,1.0)],{"tag":"DUPĂ FUGA LUI"}),
("e6g13",0,99,"Toate astea, pentru o singură Dacie.",[("d_intreg2",(.52,.54),1.0,1.04,1.0)],{}),
("e6b02",0,99,"Numele omului e acoperit cu negru. Așa că nu-l știm nici noi.",[("nume",.5,1.0,1.0,1.0)],{}),
("ps02",0,99,"Cum a trecut de grăniceri? Filmul întreg urmează să apară pe canalul de YouTube. Abonează-te, ca să fii anunțat când iese!",[("d_sofer",.45,1.0,1.04,1.0,None,.4),("d_final_v",.5,1.0,1.04,1.0,"Abonează-te",.6)],{"end":1}),
],sfx=[("pe_sina","d_granita_v",0,-24),("pe_sina","d_roata_v",0,-24),("polizor","r6_soapte",0,-27),("tick","r6_ceas_gara",.1,-30),("train_ride","d_tren_v",0,-19),("night_crickets","d_apare_v",0,-30),("pe_sina","d_langa_v",0,-24),("pe_sina","d_lateral",0,-23),("hammer_crate","r6_bariera",.6,-28),("paper","nume",.2,-30)])
# Ceaușescu la autostop, povestea (cerut de proprietar, 31 dec 2026, 12:08): începe cu nota publicată în 2026
CEAUSESCU=dict(name="ceausescu_povestea",endy=840,speed=1.06,music="vault_run",head=("CEAUȘESCU","LA AUTOSTOP"),end=("CURÂND PE YOUTUBE","ABONEAZĂ-TE"),seg=[
("pc01",0,99,"În 2026, arhiva a publicat nota unui milițian. Despre ziua în care Ceaușescu a făcut autostopul.",[("r7_cutie_arh",.64,1.0,1.04,1.0,None,.3),("h02_foaie",.5,1.0,1.0,1.0,"nota"),("au_mana",.5,1.0,1.04,1.0,"Despre")],{}),
("e7a02",0,99,"La marginea șoselei, doi bătrâni încearcă să oprească o mașină.",[("au_drum",.5,1.0,1.05,1.0)],{"tag":"22 DECEMBRIE 1989"}),
("e7a04",0,99,"Cu o oră în urmă, oamenii ăștia conduceau România.",[("au_birou",.5,1.0,1.06,1.0)],{"tag":"BUCUREȘTI"}),
("e7d06",0,99,"Elicopterul pleacă fără ei.",[("p_pleaca_v",.5,1.0,1.03,1.0,None,1.0)],{}),
("e7e04",0,99,"Apoi oprește o Dacie roșie.",[("p_rosie_v",.5,1.0,1.03,1.0,None,1.7)],{}),
("e7e10",0,99,"La Văcărești, trage pe dreapta. Spune că mașina s-a stricat, că nu mai are benzină.",[("p_dreapta_v",.5,1.0,1.03,1.0,None,.4),("e10_ac",.5,1.0,1.0,1.0,"Spune")],{}),
("e7f02",0,99,"A doua mașină. Al doilea șofer care nu l-a chemat.",[("f02_cheie",.5,1.0,1.0,1.0),("p_neagra2_v",.5,1.0,1.03,1.0,"Al",1.6)],{}),
("e7f04",0,99,"Muncitorii îl huiduie. Apoi iau pietre.",[("f04_pietre",.5,1.0,1.0,1.0)],{}),
("pc02",0,99,"A treia mașină e a Miliției.",[("p_alba_v",.5,1.0,1.03,1.0,None,.6)],{}),
("e7h01",0,11,"Se opresc pe un câmp. Acoperă mașina cu paie și cu stuf.",[("p_stuf_v",.5,1.0,1.03,1.0,None,.6)],{"tag":"DUPĂ NOTA MILIȚIANULUI"}),
("e7h05",0,8,"La 3 metri de mașină se oprește un vulpoi.",[("r7_vulpe",(.42,.50),1.0,1.05,1.0,None,.3)],{"tag":"DUPĂ NOTA MILIȚIANULUI"}),
("e7i01",0,5,"Ajung la miliție înainte de 6.",[("i01_curte",.5,1.0,1.0,1.0)],{}),
("e7i03",0,99,"Când înțelege unde a ajuns, Ceaușescu strigă că a fost trădat.",[("i03_umbra",.5,1.0,1.0,1.0)],{}),
("pc03",0,99,"Ce s-a întâmplat în mașina aia? Filmul întreg urmează să apară pe canalul de YouTube. Abonează-te, ca să fii anunțat când iese!",[("g04_bord",.5,1.0,1.0,1.0),("p_aro_d_v",.5,1.0,1.03,1.0,"Filmul",.4),("t_autostop",.5,1.0,1.0,1.0,"Abonează-te")],{"end":1}),
],sfx=[("paper","r7_cutie_arh",.3,-29),("paper","h02_foaie",.1,-30),("wind_forest","au_drum",0,-29),("car_gravel","p_dreapta_v",.6,-26),("van_pass","p_alba_v",.1,-25),("sack","p_stuf_v",.6,-29),("wind_forest","r7_vulpe",0,-29),("car_leave","p_aro_d_v",0,-28)])
# România în criza rachetelor (cerut de proprietar, 31 dec 2026, 13:16): începe cu minutul 7 din „Totul despre Cuba”, filmul e public
DEJ=dict(name="dej",speed=1.06,music="vault_run",head=("RĂZBOI NUCLEAR","ȘI ROMÂNIA NU ȘTIA"),end=("TOTUL DESPRE CUBA","FILMUL E PE CANAL"),src={"dej":"FOTO: ARHIVELE NAȚIONALE ALE ROMÂNIEI, 1962","rusk":"FOTO: YOICHI OKAMOTO, NATIONAL ARCHIVES (SUA)"},seg=[
("c08_01",0,99,"În avion e Gheorghe Gheorghiu-Dej, conducătorul României. Se întoarce din Asia. De rachete nu știe nimic.",[("c08_01",(.40,.62),1.0,1.03,1.0),("dej",.5,1.0,1.0,1.0,"conducătorul"),("m_racheta2",.54,1.0,1.04,1.0,"De")],{}),
("c08_02",0,99,"Pe 23 octombrie stă la masă cu Hrușciov, la Kremlin.",[("c08_02",(.54,.38),1.0,1.03,1.0)],{"tag":"1962"}),
("c08_03",0,99,"Cu o seară înainte, toată lumea aflase de la televizor.",[("n_tv62",.50,1.0,1.06,1.0)],{}),
("c08_04",0,99,"Iar la București se întâmplase deja ceva.",[("c08_04",.62,1.0,1.06,1.0)],{}),
("c08_05",0,99,"Militarii sovietici puseseră armata română în alertă. Conducerea țării a aflat după.",[("c08_05",(.34,.62),1.0,1.03,1.0),("n_consiliu",(.22,.36),1.0,1.04,1.0,"Conducerea")],{}),
("c08_06",0,99,"România putea intra într-un război nuclear fără să o întrebe nimeni.",[("n_bucuresti62",(.18,.52),1.0,1.03,1.0)],{}),
("c08_07",0,99,"Un an mai târziu, la New York, ministrul de externe Corneliu Mănescu cere o discuție între patru ochi.",[("c08_07",.80,1.0,1.05,1.0),("n_usa",.60,1.0,1.06,1.0,"ministrul")],{}),
("c08_09",0,99,"Mesajul, așa cum l-a povestit un diplomat american: România n-a știut de rachete. Și nu intră într-un război pornit de sovietici.",[("rusk",.5,1.0,1.0,1.0),("n_salon",(.24,.72),1.0,1.03,1.0,"România"),("n_diplomat",.58,1.0,1.06,1.0,"Și")],{}),
("c08_12",0,99,"Dar de aici, România începe să joace la două capete. Vorbește cu americanii. Și face afaceri cu Castro.",[("c08_12",.60,1.0,1.05,1.0),("n_receptie",.36,1.0,1.05,1.0,"Vorbește"),("n_afaceri",(.62,.50),1.0,1.04,1.0,"Și")],{}),
("pd01",0,99,"Ce a câștigat România din afacerile astea? Povestea întreagă e în filmul „Totul despre Cuba”, pe canalul de YouTube. Abonează-te, ca să nu pierzi următoarea reconstituire!",[("m_uzina_ruina2_v",.5,1.0,1.04,1.0),("m_aro_drum_v",.5,1.0,1.04,1.0,"Povestea"),("m_uzina_ruina3_v",.5,1.0,1.04,1.0,"Abonează-te")],{"end":1}),
],sfx=[("paper","n_consiliu",.3,-31),("phone_line","c08_04",0,-30),("diesel_idle","c08_05",0,-28),("rain_soft","n_diplomat",0,-28),("rain_soft","n_bucuresti62",0,-31),("cell_door","n_usa",.5,-30),("coupling","c08_12",.3,-28),("motor_vechi","m_aro_drum_v",0,-28)])

# TikTok, fără arme, armată sau război în voce, text și imagine (proprietarul, 31 dec 2026, 18:47)
DEJTT=dict(name="dejtt",speed=1.08,music="heist",head=("MOSCOVA I-A ASCUNS","CEVA URIAȘ"),end=("TOTUL DESPRE CUBA","FILMUL E PE YOUTUBE"),src={"dej":"FOTO: ARHIVELE NAȚIONALE ALE ROMÂNIEI, 1962","card":"FILMUL COMPLET, PE YOUTUBE"},seg=[
("td01",0,99,"În avionul ăsta e un om căruia Moscova i-a ascuns ceva. Ceva uriaș.",[("s3_avion",.5,1.0,1.10,1.0),("c08_01",(.40,.55),1.0,1.04,1.0,"om")],{}),
("c08_01",3,12,"Gheorghe Gheorghiu-Dej, conducătorul României. Se întoarce din Asia.",[("dej",.5,1.0,1.05,1.0),("c08_04",.62,1.0,1.06,1.0,"Se")],{}),
("c08_02",0,99,"Pe 23 octombrie stă la masă cu Hrușciov, la Kremlin.",[("c08_02",(.54,.38),1.0,1.03,1.0)],{"tag":"1962"}),
("td02",0,99,"Cel mai mare aliat al lui nu-i spusese nimic.",[("dt_usa",.5,1.0,1.08,1.0)],{}),
("c08_03",0,99,"Cu o seară înainte, toată lumea aflase de la televizor.",[("n_tv62",.50,1.0,1.06,1.0)],{}),
("c08_07",0,99,"Un an mai târziu, la New York, ministrul de externe Corneliu Mănescu cere o discuție între patru ochi.",[("c08_07",.80,1.0,1.05,1.0),("n_usa",.60,1.0,1.06,1.0,"ministrul")],{}),
("td03",0,99,"Mesajul, povestit de un diplomat american: România nu știuse nimic. Și nu se lasă târâtă după Moscova.",[("n_salon",(.24,.72),1.0,1.03,1.0),("n_istorici",.62,1.0,1.05,1.0,"România"),("n_diplomat",.58,1.0,1.06,1.0,"Și")],{}),
("c08_12",0,99,"Dar de aici, România începe să joace la două capete. Vorbește cu americanii. Și face afaceri cu Castro.",[("c08_12",.60,1.0,1.05,1.0),("n_receptie",.36,1.0,1.05,1.0,"Vorbește"),("n_afaceri",(.62,.50),1.0,1.04,1.0,"Și")],{}),
("c09_04",1,99,"În 1975 semnează. Noi ajutăm Cuba să facă nichel. Cuba ne plătește cu nichel.",[("n_semnare75",.50,1.0,1.05,1.0),("n_ambalare",.42,1.0,1.04,1.0,"Noi"),("s1_minereu",.5,1.0,1.05,1.0,"Cuba#2")],{}),
("td04",0,99,"Din nichel, n-am găsit nicio urmă. A rămas datoria: 1 miliard 741 de milioane de ruble transferabile.",[("dt_nisip",.5,1.0,1.05,1.0),("dt_teanc",.5,1.0,1.05,1.0,"A"),("v1_seif",.5,1.0,1.06,1.0,"de#2")],{"big":("1.741.000.000","RUBLE TRANSFERABILE","1")}),
("td05",0,99,"Ce i-a ascuns Moscova? Și unde sunt banii României? Filmul întreg e pe YouTube. Caută: Reconstituit, Totul despre Cuba!",[("m_uzina_ruina_v",.5,1.0,1.04,1.0),("card",.5,1.0,1.0,1.0,"Filmul")],{"end":1}),
],sfx=[("steel_door","dt_usa",.9,-28),("rain_soft","n_diplomat",0,-28),("cell_door","n_usa",.5,-30),("coupling","c08_12",.3,-28),("sack","dt_nisip",0,-30),("steel_door","v1_seif",.2,-28),("money","dt_teanc",.1,-30)])
