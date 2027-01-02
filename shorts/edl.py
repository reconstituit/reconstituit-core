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
DEJTT=dict(name="dejtt",speed=1.08,music="heist",head=("MOSCOVA I-A ASCUNS","CEVA URIAȘ"),end=("FILMUL E PE YOUTUBE","CAUTĂ: RECONSTITUIT"),src={"dej":"FOTO: ARHIVELE NAȚIONALE ALE ROMÂNIEI, 1962","card":"FILMUL COMPLET, PE YOUTUBE"},seg=[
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
("td06",0,99,"Ce i-a ascuns Moscova? Și unde sunt banii României? Filmul întreg e pe YouTube. Caută canalul Reconstituit!",[("m_uzina_ruina_v",.5,1.0,1.04,1.0),("card",.5,1.0,1.0,1.0,"Filmul")],{"end":1}),
],sfx=[("steel_door","dt_usa",.9,-28),("rain_soft","n_diplomat",0,-28),("cell_door","n_usa",.5,-30),("coupling","c08_12",.3,-28),("sack","dt_nisip",0,-30),("steel_door","v1_seif",.2,-28),("money","dt_teanc",.1,-30)])

# Șase variante cerute de proprietar (31 dec 2026, 22:52), în stilul DACIA; fără arme, merg și pe TikTok. Finalul e valabil și înainte, și după publicarea filmului.
CTA="Filmul întreg, pe canalul de YouTube Reconstituit. Abonează-te, ca să nu-l pierzi!"; FIN=("FILMUL PE YOUTUBE","CAUTĂ: RECONSTITUIT")
AN2A=dict(name="an2_povestea",speed=1.06,music="heist",head=("20 DE OAMENI","ÎNTR-UN AVION DE STROPIT"),end=FIN,seg=[
("av01",0,99,"Un pilot de stropit a scos 20 de oameni din România comunistă. Cu un avion făcut pentru 14.",[("a02_urca",(.42,.52),1.0,1.04,1.0),("m_an2_asambl_v",.5,1.0,1.05,1.0,"Cu")],{}),
("e5b05",0,99,"În România lui Ceaușescu, granița se trece cu aprobare. Sau nu se trece.",[("b05_granita",(.30,.60),1.0,1.04,1.0),("r5_ghiseu",.58,1.0,1.04,1.0,"Sau")],{}),
("e5b09",0,99,"În februarie, planul e gata. Îl știu șase familii. Timp de cinci luni, nimeni nu scoate un cuvânt.",[("b09_calendar",(.34,.46),1.0,1.04,1.0),("r5_tacere",.32,1.0,1.04,1.0,"Timp")],{}),
("e5e01",0,99,"6:55. Motorul s-a înecat de trei ori. A patra oară, prinde.",[("r5_ceas655",.58,1.0,1.04,1.0),("m_an2_porn_v",.5,1.0,1.04,1.0,"Motorul")],{"tag":"3 IULIE 1980 · LÂNGĂ ARAD"}),
("e5f01",0,99,"Radarul vede ce zboară sus. Așa că Aurel zboară jos. Foarte jos.",[("m_an2_peste_v",.5,1.0,1.04,1.0),("m_an2_umbra_v",.5,1.0,1.04,1.0,"Așa",.2)],{}),
("e5f02",0,99,"5 metri. 10. Cât un bloc cu 3 etaje.",[("m_an2_jos_v",.5,1.0,1.03,1.0,None,.6)],{"big":("5 METRI","DEASUPRA PĂMÂNTULUI","5")}),
("e5f06",2,11,"Jos, pe câmp, oamenii ridică mâna și îl salută.",[("f06_camp",(.60,.52),1.0,1.04,1.0)],{"tag":"UNGARIA"}),
("e5h01",0,99,"Trec și a doua graniță. Acum trebuie doar să coboare.",[("h02_dealuri",(.42,.62),1.0,1.04,1.0)],{"tag":"AUSTRIA"}),
("e5h05",0,99,"Acul benzinei se lasă spre zero.",[("h05_zero",(.60,.80),1.0,1.05,1.0)],{}),
("e5h09",0,99,"Roțile ating. Avionul alunecă, intră în porumb și aproape se răstoarnă.",[("m_an2_porumb_v",.5,1.0,1.03,1.0,None,.2)],{}),
("e5h12",0,99,"„Suntem în Austria?”",[("r5_barbat",.36,1.0,1.05,1.0)],{}),
("e5h13",0,99,"Erau.",[("r5_palarie",.52,1.0,1.03,1.0)],{}),
("aq1b",0,99,"Și totuși, cineva îi dăduse de gol. Cine?",[("d02_umbra",.56,1.0,1.05,1.0)],{}),
("cta",0,99,CTA,[("m_an2_razant_v",.5,1.0,1.04,1.0,None,.3),("m_an2_sus_v",.5,1.0,1.04,1.0,"Abonează-te")],{"end":1}),
],sfx=[("wind_forest","a02_urca",0,-30),("train_ride","m_an2_jos_v",0,-32),("paper","r5_ghiseu",.1,-30),("steps_leaves","m_an2_porumb_v",.6,-28)])
AN2B=dict(name="an2_vecinii",speed=1.05,music="vault_run",head=("AU SUNAT ACASĂ","PE CINE NU TREBUIA"),end=FIN,seg=[
("av02",0,99,"Au ajuns liberi și au sunat acasă, să dea vestea. Au sunat exact pe cine nu trebuia.",[("h18_cabina",(.62,.68),1.0,1.05,1.0),("r5_monede",.42,1.0,1.04,1.0,"Au#2")],{}),
("e5d01",0,99,"E două noaptea. La Reșița, un vecin ridică telefonul.",[("d01_disc",(.62,.70),1.0,1.04,1.0)],{"tag":"3 IULIE 1980"}),
("e5d02",0,99,"Spune Miliției că familia de alături pregătește o fugă.",[("d02_umbra",.56,1.0,1.05,1.0)],{}),
("e5d04",0,99,"Ofițerul sună la Securitate. I se răspunde că se iau măsuri.",[("r5_ofiter",.44,1.0,1.04,1.0),("d05_furca",(.80,.70),1.0,1.04,1.0,"I")],{}),
("e5d05",0,99,"Nu se ia niciuna.",[("r5_lampa",.24,1.0,1.04,1.0)],{}),
("e5a02",0,99,"În avionul ăsta sunt 5 scaune. Urcă 20 de oameni.",[("a02_urca",(.42,.52),1.0,1.04,1.0)],{"tag":"LÂNGĂ ARAD"}),
("e5d08",5,99,"Când a venit șeful la birou, avionul era deja plecat.",[("d08_dosar",(.56,.48),1.0,1.04,1.0),("m_an2_razant_v",.5,1.0,1.04,1.0,"avionul",.3)],{"tag":"DUPĂ DOSARUL SECURITĂȚII"}),
("e5f04",0,4,"Granița rămâne în urmă.",[("m_an2_sus_v",.5,1.0,1.04,1.0)],{}),
("e5h14",0,99,"20 de oameni coboară în porumb. Istoviți, dar bine.",[("h14_coboara",(.62,.72),1.0,1.04,1.0)],{"tag":"AUSTRIA"}),
("e5h18",0,99,"Una dintre familii dă un telefon în România, unor vecini, prieteni buni. Să le spună că au ajuns cu bine.",[("r5_telefon_hol",.74,1.0,1.04,1.0),("r5_geam_mat",.48,1.0,1.04,1.0,"prieteni")],{}),
("e5h19",0,99,"Erau chiar vecinii care sunaseră la Miliție.",[("r5_receptor_jos",(.42,.52),1.0,1.05,1.0)],{}),
("aq2",0,99,"Cum au zburat pe sub radar?",[("m_an2_peste_v",.5,1.0,1.04,1.0)],{}),
("cta",0,99,CTA,[("m_an2_jos_v",.5,1.0,1.03,1.0,None,.6),("m_an2_cabluri_v",.5,1.0,1.04,1.0,"Abonează-te",.4)],{"end":1}),
],sfx=[("phone_line","h18_cabina",.2,-31),("phone_line","d02_umbra",0,-32),("tick","d05_furca",.2,-30),("cell_door","r5_receptor_jos",.6,-29)])
AN2C=dict(name="an2_securitatea",speed=1.05,music="memory_piano",head=("URMĂRIT DE SECURITATE","PÂNĂ ÎN AUSTRALIA"),end=FIN,seg=[
("av03",0,99,"A fugit din România cu un avion de stropit. Securitatea l-a urmărit până în Australia.",[("m_an2_jos_v",.5,1.0,1.03,1.0,None,.6),("r5_umbra_aus",(.60,.54),1.0,1.05,1.0,"Securitatea")],{}),
("e5i01",0,99,"La București, povestea lor primește alt nume: acțiunea „Piratul”.",[("i01_stampila",.60,1.0,1.04,1.0)],{"tag":"1980"}),
("e5i02",0,99,"Securitatea îi vrea înapoi. Ambasadorul cere extrădarea.",[("i02_mapa",(.40,.55),1.0,1.04,1.0),("r5_ambasada",.76,1.0,1.04,1.0,"Ambasadorul")],{}),
("e5i04",0,99,"Austria îl judecă pe pilot, fiindcă a luat avionul fără voie: trei luni cu suspendare.",[("i04_tribunal",.52,1.0,1.05,1.0),("m_an2_porumb_v",.5,1.0,1.03,1.0,"trei",.2)],{}),
("e5i05",0,99,"Dar cancelarul Bruno Kreisky refuză să-i dea înapoi.",[("i05_inapoi",(.58,.66),1.0,1.04,1.0)],{}),
("e5i06",0,99,"În România sunt condamnați în lipsă. În jur de 20 de ani fiecare.",[("i06_scaune",(.40,.56),1.0,1.04,1.0)],{"big":("20 DE ANI","CONDAMNAȚI ÎN LIPSĂ","20")}),
("e5i07",0,13,"Rudelor rămase le scotocesc casele, le opresc scrisorile, le iau fotografiile de familie.",[("r5_perchezitie",(.30,.42),1.0,1.04,1.0),("i07_poze",.56,1.0,1.04,1.0,"le#3")],{}),
("e5j01",0,99,"În octombrie pleacă toți în Australia.",[("j01_australia",(.70,.80),1.0,1.04,1.0)],{"tag":"OCTOMBRIE 1980"}),
("e5j03",0,99,"Pe 6 noiembrie 1986, avionul lui se prăbușește lângă Ballarat. Avea 33 de ani.",[("r5_fum",.50,1.0,1.04,1.0),("j03_iarba",(.80,.76),1.0,1.04,1.0,"Avea")],{}),
("e5j04",0,99,"Instructorul lui n-a crezut că a fost un accident. Noi n-am găsit nicio dovadă că a fost altceva.",[("r5_casca",.56,1.0,1.04,1.0),("r5_lupa",.40,1.0,1.04,1.0,"Noi")],{}),
("aq3",0,99,"Cum a reușit să fugă?",[("a06_masini",(.30,.45),1.0,1.04,1.0)],{}),
("cta",0,99,CTA,[("a02_urca",(.42,.52),1.0,1.04,1.0),("m_an2_sus_v",.5,1.0,1.04,1.0,"Abonează-te")],{"end":1}),
],sfx=[("cell_door","i01_stampila",.5,-28),("paper","i02_mapa",.2,-30),("sack","r5_perchezitie",.2,-31),("paper","i07_poze",.2,-30),("wind_forest","j03_iarba",0,-30)])
CEAUA=dict(name="ceausescu_soferii",endy=840,speed=1.05,music="heist",head=("URCĂ CEAUȘESCU","CUM SCAPI DE EL?"),end=FIN,seg=[
("cv01",0,99,"Ce faci dacă oprești mașina și urcă Ceaușescu?",[("p_rosie_v",.5,1.0,1.03,1.0,None,1.7),("e06_portiera",.5,1.0,1.0,1.0,"urcă")],{"tag":"22 DECEMBRIE 1989"}),
("e7d01",0,99,"La manșă e Vasile Maluțan, pilotul lui. Și pilotul vrea să scape de el.",[("r7_nuca",.46,1.0,1.04,1.0),("d03_cabina",.5,1.0,1.0,1.0,"Și")],{}),
("e7d02",0,99,"Îi spune că i-a văzut radarul, că pot fi doborâți în orice clipă.",[("r7_bord",.40,1.0,1.05,1.0)],{}),
("e7d04",0,99,"Ceaușescu alege pământul.",[("p_ateriz_v",.5,1.0,1.03,1.0,None,.6)],{}),
("e7e07",0,99,"Medicul îl are în spate pe omul din toate tablourile.",[("e07_perete",.5,1.0,1.0,1.0)],{"tag":"PRIMA MAȘINĂ"}),
("e7e09",0,99,"Medicul are altă problemă. Cum scapă de el?",[("r7_maini_volan",.58,1.0,1.04,1.0)],{}),
("e7e10",0,99,"La Văcărești, trage pe dreapta. Spune că mașina s-a stricat, că nu mai are benzină.",[("p_dreapta_v",.5,1.0,1.03,1.0,None,.4),("e10_ac",.5,1.0,1.0,1.0,"Spune")],{}),
("e7e12",0,99,"În România lui Ceaușescu, era cea mai bună scuză din lume.",[("e12_canistra",.5,1.0,1.0,1.0)],{}),
("e7f07",0,99,"Petrișor îi duce unde știe el: la un centru pentru plante și semințe, la marginea orașului.",[("p_neagra2_v",.5,1.0,1.03,1.0,None,1.6),("f09_borcane",.5,1.0,1.0,1.0,"la")],{"tag":"A DOUA MAȘINĂ"}),
("e7f09",0,99,"Omul care hotăra totul în țară așteaptă pe un scaun să vină cineva.",[("f09_scaun",.5,1.0,1.0,1.0)],{}),
("e7k02",0,99,"Niciunul nu l-a înfruntat. Niciunul nu l-a salvat.",[("k02_oglinda",.5,1.0,1.0,1.0)],{}),
("e7k03",0,99,"Au tras pe dreapta și l-au lăsat să coboare.",[("p_final",(.60,.62),1.0,1.03,1.0,None,.6)],{}),
("cq1",0,99,"Tu ce ai fi făcut?",[("a05_mana",.5,1.0,1.0,1.0)],{}),
("cta",0,99,CTA,[("e01_semn",.5,1.0,1.0,1.0),("t_autostop",.5,1.0,1.0,1.0,"Abonează-te")],{"end":1}),
],sfx=[("car_gravel","p_dreapta_v",.6,-26),("van_pass","p_neagra2_v",.4,-27),("wind_forest","a05_mana",0,-29),("car_leave","p_final",.3,-28)])
CEAUB=dict(name="ceausescu_elicopterul",endy=840,speed=1.05,music="vault_run",head=("DE PE ACOPERIȘ","LA AUTOSTOP"),end=FIN,seg=[
("cv02",0,99,"În ziua în care a fugit, Ceaușescu era să cadă cu elicopterul.",[("p_acop",(.50,.55),1.0,1.03,1.0),("p_cade_v",.5,1.0,1.03,1.0,"era")],{"tag":"22 DECEMBRIE 1989"}),
("e7b05",0,99,"9 oameni în 7 locuri, cu rezervorul plin.",[("p_urca",(.44,.60),1.0,1.03,1.0)],{"big":("9 OAMENI","ÎN 7 LOCURI","9")}),
("e7b07",0,99,"10, poate 12 metri în gol. Apoi prinde viteză.",[("p_umbra",.64,1.0,1.03,1.0,None,.2)],{}),
("e7b09",0,99,"E 12 și 9 minute. După 24 de ani la putere, pleacă de pe un acoperiș.",[("b09_gol",.5,1.0,1.0,1.0),("r7_nuca",.46,1.0,1.04,1.0,"După")],{}),
("e7c03",0,99,"Caută un loc unde să mai fie ascultat.",[("c02_receptor",.5,1.0,1.0,1.0)],{"tag":"SNAGOV"}),
("e7c05",0,99,"În elicopter urcă, în schimb, un pachet alb, mare. Ce era în el nu s-a aflat niciodată.",[("c05_pachet",.5,1.0,1.0,1.0),("r7_pachet",(.42,.50),1.0,1.04,1.0,"Ce")],{}),
("e7d05",0,99,"Puțin după ora 1, coboară într-un lan de orz lângă Sălcuța, la 200 de metri de șosea.",[("r7_bord",.40,1.0,1.05,1.0),("p_ateriz_v",.5,1.0,1.03,1.0,"coboară",.6)],{}),
("e7d06",0,99,"Elicopterul pleacă fără ei.",[("p_pleaca_v",.5,1.0,1.03,1.0,None,1.0)],{}),
("e7d07",0,99,"Pe câmp rămân patru oameni. Până la șosea, conducătorul României merge pe jos.",[("d07_pantofi",.5,1.0,1.0,1.0)],{}),
("e7e01",0,99,"O gardă iese în drum și face semn cu mâna.",[("e01_semn",.5,1.0,1.0,1.0)],{}),
("e7e02",0,99,"Se apropie un Mercedes alb. Pleacă fără ei. Vine o Dacie cu patru oameni. Nu are loc.",[("e02_mercedes",.5,1.0,1.0,1.0),("p_trece2",(.55,.50),1.0,1.03,1.0,"Vine",.9)],{}),
("cq2",0,99,"Cine l-a luat de pe șosea?",[("p_rosie_v",.5,1.0,1.03,1.0,None,1.7)],{}),
("cta",0,99,CTA,[("e05_volan",.5,1.0,1.0,1.0),("t_autostop",.5,1.0,1.0,1.0,"Abonează-te")],{"end":1}),
],sfx=[("wind_forest","d07_pantofi",0,-29),("sack","r7_pachet",.2,-30),("van_pass","e02_mercedes",.1,-27),("car_leave","p_trece2",.2,-29)])
CEAUC=dict(name="ceausescu_stuful",endy=840,speed=1.05,music="memory_piano",head=("ASCUNS ÎN STUF","LÂNGĂ UN VULPOI"),end=FIN,seg=[
("cv03",0,99,"Ceaușescu s-a ascuns într-o Dacie acoperită cu stuf. Și lângă ea a venit un vulpoi.",[("p_stuf_v",.5,1.0,1.03,1.0,None,1.2),("h05_vulpe",.5,1.0,1.0,1.0,"Și")],{}),
("e7h01",12,99,"La geamuri pun fețe de pernă.",[("h01_perna",.5,1.0,1.0,1.0)],{"tag":"DUPĂ NOTA MILIȚIANULUI"}),
("e7h03",0,99,"Cât stau acolo? După o mărturie, o oră și jumătate. După notă, patru ore.",[("h03_paie",.5,1.0,1.0,1.0)],{"tag":"22 DECEMBRIE 1989"}),
("e7h04",0,99,"Frica nu se uită la ceas.",[("h04_abur",.5,1.0,1.0,1.0)],{}),
("e7h05",0,99,"La 3 metri de mașină se oprește un vulpoi. Stă câteva minute, se uită la ei, apoi pleacă.",[("r7_vulpe",(.53,.55),1.0,1.05,1.0,None,.3),("r7_stuf",.44,1.0,1.04,1.0,"apoi")],{}),
("e7h06",0,99,"Ceaușescu trebuie să iasă puțin. Cere voie. Milițianul îl însoțește câțiva metri.",[("h06_portiera",.5,1.0,1.0,1.0),("h06_camp",.5,1.0,1.0,1.0,"Milițianul")],{}),
("e7h07",0,99,"Se lasă seara. În stuf se aprind două faruri.",[("p_faruri_v",.5,1.0,1.03,1.0,None,.2)],{}),
("e7i01",0,6,"Ajung la miliție înainte de 6.",[("i01_curte",.5,1.0,1.0,1.0)],{"tag":"TÂRGOVIȘTE"}),
("e7i03",0,99,"Când înțelege unde a ajuns, Ceaușescu strigă că a fost trădat.",[("i03_umbra",.5,1.0,1.0,1.0)],{}),
("e7j04",0,99,"Într-o noapte, îi oferă milițianului 5 milioane de lei, ca să-i scoată de acolo.",[("j04_mana",.5,1.0,1.0,1.0)],{"big":("5.000.000","DE LEI","5")}),
("cq3",0,99,"Cum a ajuns acolo?",[("p_acop",(.50,.55),1.0,1.03,1.0)],{}),
("cta",0,99,CTA,[("d07_pantofi",.5,1.0,1.0,1.0),("t_autostop",.5,1.0,1.0,1.0,"Abonează-te")],{"end":1}),
],sfx=[("sack","p_stuf_v",.6,-29),("wind_forest","r7_vulpe",0,-29),("steps_leaves","h06_camp",.1,-29),("night_crickets","p_faruri_v",0,-32),("steel_door","i03_umbra",.2,-28)])

# Cerut de proprietar (1 ian 2027, 12:12): rezumatul filmului despre Cuba, fără nicio armă (TikTok); filmul e deja public
PLATIT=dict(name="n_au_platit",speed=1.07,music="vault_run",head=("N-AU PLĂTIT!","ROMÂNIA ȘI CUBA"),end=("FILMUL E PE YOUTUBE","CAUTĂ: RECONSTITUIT"),src={"castro59b":"FOTO: WARREN K. LEFFLER, LIBRARY OF CONGRESS, 1959","card":"FILMUL COMPLET, PE YOUTUBE"},seg=[
("np01",0,99,"N-au plătit! România a băgat bani într-o uzină din Cuba. N-a pornit niciodată.",[("striga",.5,1.0,1.0,1.0),("m_uzina_ruina_v",.5,1.0,1.05,1.0,"N-a",.3)],{}),
("np02",0,99,"În 1972, Ceaușescu îl plimbă pe Fidel Castro prin fabrici. Vrea nichel.",[("c09_02",(.66,.74),1.0,1.04,1.0),("n_nichel",.50,1.0,1.05,1.0,"Vrea")],{"tag":"1972"}),
("c09_04",1,99,"În 1975 semnează. Noi ajutăm Cuba să facă nichel. Cuba ne plătește cu nichel.",[("n_semnare75",.50,1.0,1.05,1.0),("n_ambalare",.42,1.0,1.04,1.0,"Noi"),("c09_04",.45,1.0,1.04,1.0,"Cuba#2")],{}),
("td04",0,99,"Din nichel, n-am găsit nicio urmă. A rămas datoria: 1 miliard 741 de milioane de ruble transferabile.",[("dt_nisip",.5,1.0,1.05,1.0),("dt_teanc",.5,1.0,1.05,1.0,"A"),("v1_seif",.5,1.0,1.06,1.0,"de#2")],{"big":("1.741.000.000","RUBLE TRANSFERABILE","1")}),
("np03",0,99,"Dar de ce au atacat americanii Cuba?",[("e_window",.55,1.0,1.06,1.0)],{}),
("c04_15",0,99,"Fidel Castro ia puterea. Apoi ia și firmele americane. Hoteluri, rafinării, nichel. Aproape 2 miliarde de dolari.",[("castro59b",.5,1.0,1.0,1.0),("c04_15",(.30,.45),1.0,1.04,1.0,"Apoi"),("n_bancnote",.55,1.0,1.05,1.0,"Aproape")],{"tag":"1959"}),
("np04",0,99,"America îi taie comerțul. Pentru mai bine de 60 de ani.",[("f_chain",.38,1.0,1.05,1.0)],{}),
("np05",0,99,"În ianuarie 2026, insula rămâne și fără petrolul din Venezuela. Iar în decembrie, americanii atacă portul Havana.",[("b_tanker",(.70,.80),1.0,1.04,1.0),("d_storm",(.62,.70),1.0,1.05,1.0,"Iar")],{"tag":"2026"}),
("c17_11",0,99,"Trump spune că a oprit un pericol. Cuba, că pericolul a fost inventat.",[("n_tv26",(.18,.32),1.0,1.04,1.0),("d_guard",(.28,.40),1.0,1.04,1.0,"Cuba")],{}),
("np06",0,99,"Cine are dreptate? Și unde sunt banii noștri? Filmul întreg e deja pe YouTube, pe canalul Reconstituit. Abonează-te, ca să nu pierzi următoarea poveste!",[("c18_10",.48,1.0,1.04,1.0),("m_uzina_ruina3_v",.5,1.0,1.04,1.0,"Și"),("card",.5,1.0,1.0,1.0,"Filmul"),("m_uzina_ruina4_v",.5,1.0,1.04,1.0,"Abonează-te")],{"end":1}),
],sfx=[("steel_door","v1_seif",.2,-28),("sack","dt_nisip",0,-30),("money","dt_teanc",.1,-30),("cell_door","f_chain",.3,-29),("rain_soft","d_storm",0,-27)])
# 1 ian 2027, 13:08 (proprietarul): avionul zboară din primul cadru, apoi povestea; filmul urmează, abonează-te ca să afli când apare
AN2D=dict(name="an2_urmeaza",speed=1.07,music="heist",raw=("an2_primul",),end=("URMEAZĂ PE YOUTUBE","CAUTĂ: RECONSTITUIT"),seg=[
("vn01",0,99,"A fugit din România cu un avion de stropit. La bord erau 20 de oameni. Apoi au sunat acasă, pe cine nu trebuia.",[("an2_primul",.5,1.0,1.0,1.0,None,.3),("h18_cabina",(.62,.68),1.0,1.05,1.0,"Apoi")],{}),
("e5d01",0,99,"E două noaptea. La Reșița, un vecin ridică telefonul.",[("d01_disc",(.62,.70),1.0,1.04,1.0)],{"tag":"3 IULIE 1980"}),
("e5d02",0,99,"Spune Miliției că familia de alături pregătește o fugă.",[("d02_umbra",.56,1.0,1.05,1.0)],{}),
("e5a02",0,99,"În avionul ăsta sunt 5 scaune. Urcă 20 de oameni.",[("a02_urca",(.42,.52),1.0,1.04,1.0)],{"tag":"LÂNGĂ ARAD"}),
("e5e01",0,99,"6:55. Motorul s-a înecat de trei ori. A patra oară, prinde.",[("m_an2_porn_v",.5,1.0,1.04,1.0)],{}),
("e5f01",0,99,"Radarul vede ce zboară sus. Așa că Aurel zboară jos. Foarte jos.",[("m_an2_peste_v",.5,1.0,1.04,1.0),("m_an2_umbra_v",.5,1.0,1.04,1.0,"Așa",.2)],{}),
("e5f02",0,99,"5 metri. 10. Cât un bloc cu 3 etaje.",[("m_an2_cabluri_v",.5,1.0,1.03,1.0,None,.3)],{"big":("5 METRI","DEASUPRA PĂMÂNTULUI","5")}),
("e5h01",0,99,"Trec și a doua graniță. Acum trebuie doar să coboare.",[("h02_dealuri",(.42,.62),1.0,1.04,1.0)],{"tag":"AUSTRIA"}),
("e5h05",0,99,"Acul benzinei se lasă spre zero.",[("h05_zero",(.60,.80),1.0,1.05,1.0)],{}),
("e5h09",0,99,"Roțile ating. Avionul alunecă, intră în porumb și aproape se răstoarnă.",[("m_an2_porumb_v",.5,1.0,1.03,1.0,None,.2)],{}),
("e5h18",0,99,"Una dintre familii dă un telefon în România, unor vecini, prieteni buni. Să le spună că au ajuns cu bine.",[("r5_telefon_hol",(.62,.66),1.0,1.04,1.0),("r5_geam_mat",.48,1.0,1.04,1.0,"unor")],{}),
("e5h19",0,99,"Erau chiar vecinii care sunaseră la Miliție.",[("r5_receptor_jos",(.42,.52),1.0,1.05,1.0)],{}),
("vn02",0,99,"Filmul întreg urmează să apară pe YouTube, pe canalul Reconstituit. Abonează-te, ca să afli când se postează!",[("m_an2_razant_v",.5,1.0,1.04,1.0,None,.6),("m_an2_sus_v",.5,1.0,1.04,1.0,"Abonează-te")],{"end":1}),
],sfx=[("motor_vechi","an2_primul",0,-27),("phone_line","h18_cabina",.2,-31),("phone_line","d02_umbra",0,-32),("train_ride","m_an2_cabluri_v",0,-32),("steps_leaves","m_an2_porumb_v",.6,-28),("cell_door","r5_receptor_jos",.6,-29)])
# 1 ian 2027, 15:40 (proprietarul): Dacia, clipul care anunță că filmul e deja pe YouTube; altă poveste decât DACIA: cum a făcut-o
DACIA2=dict(name="dacia_e_pe_youtube",speed=1.06,music="heist",head=("DACIA","PE CALEA FERATĂ"),end=("FILMUL E PE YOUTUBE","CAUTĂ: RECONSTITUIT"),src={"card":"FILMUL COMPLET, PE YOUTUBE"},seg=[
("dn01",0,99,"A pus Dacia pe calea ferată și a fugit din România. Cu familia înăuntru.",[("d_fata",(.47,.49),1.0,1.0,1.0,None,.1),("trei",.5,1.0,1.0,1.0,"Cu",0.)],{}),
("dn02",0,99,"Ca să stea pe șină, Daciei îi lipsesc 12 centimetri.",[("d_ecart",(.31,.34),1.0,1.0,1.0,None,.3)],{"big":("12 CM","ÎI LIPSESC","12")}),
("e6c08",0,99,"Face rost de 4 jenți. Le taie și le modifică, până calcă exact pe șină.",[("patru",.5,1.0,1.0,1.0),("r6_soapte",.42,1.0,1.05,1.0,"Le"),("d_banda2",.60,1.0,1.04,1.0,"calcă")],{}),
("e6d01",0,99,"Lucrează 48 de zile.",[("f_lumina",.5,1.0,1.0,1.0)],{"tag":"ORADEA, 1988"}),
("e6d02",0,99,"Din stradă, putea fi orice om care își repară Dacia. Pe atunci, toți și-o reparau.",[("f_strada",.5,1.0,1.0,1.0),("r6_capote",(.36,.42),1.0,1.04,1.0,"Pe")],{}),
("e6e03",0,99,"Ajung la trecere. El stinge farurile.",[("d_drum",(.44,.48),1.0,1.0,1.0,None,1.35),("d_astept2",.50,1.0,1.0,1.0,"stinge")],{"tag":"15 IULIE, NOAPTEA"}),
("e6e04",0,99,"Patru roți de schimbat. Pe întuneric. Fără să scape o cheie.",[("f_cheie",.5,1.0,1.0,1.0),("f_cric",.5,1.0,1.0,1.0,"Fără")],{}),
("e6e07",0,99,"Trenul 313. Trece la câțiva metri de ei.",[("d_astept_v",.5,1.0,1.03,1.0,None,.6)],{}),
("e6e10",0,99,"Din clipa asta nu mai poate întoarce. Nu mai poate vira.",[("d_pe_linie2",(.68,.66),1.0,1.04,1.0),("d_sina_fuge",.52,1.0,1.0,1.0,"mai#2")],{}),
("dn03",0,99,"Mai sunt 5 kilometri până la graniță. Ce s-a întâmplat acolo? Filmul întreg e deja pe YouTube, pe canalul Reconstituit. Abonează-te, ca să nu pierzi următoarea poveste!",[("d_langa_v",.5,1.0,1.03,1.0,None,.3),("d_foisor_v",.5,1.0,1.04,1.0,"Ce",.8),("card",.5,1.0,1.05,1.0,"Filmul",0.),("d_final_v",.5,1.0,1.04,1.0,"Abonează-te",.6)],{"end":1}),
],sfx=[("pe_sina","d_fata",0,-24),("polizor","r6_soapte",0,-27),("hammer_crate","f_lumina",.3,-31),("night_crickets","d_drum",0,-29),("cric","f_cric",0,-28),("train_ride","d_astept_v",.4,-19),("pe_sina","d_sina_fuge",0,-23),("pe_sina","d_langa_v",0,-24)])
# 1 ian 2027, 16:48 (proprietarul): secvențe din filmul despre Cuba, diferite de ce s-a postat; primul cadru = Gheorghiu-Dej, cu numele mare; fără arme; pentru YouTube
DEJNUME=dict(name="dej_povestea_cubei",head=("GHEORGHE","GHEORGHIU-DEJ"),hy=985,hd=4.3,hc=(1,1,1),hz=180,speed=1.08,music="memory_piano",end=("FILMUL E PE CANAL","ABONEAZĂ-TE!"),src={"dej2":"FOTO: ARHIVELE NAȚIONALE ALE ROMÂNIEI, 1962","obama16b":"FOTO: CASA ALBĂ, 22 MARTIE 2016","card":"FILMUL COMPLET, PE CANAL"},seg=[
("gd01",0,99,"Gheorghe Gheorghiu-Dej. Conducea România și nu știa ce se pregătește în Cuba. Dar tu, cât știi despre insula asta?",[("dej2",.5,1.0,1.0,1.0),("c03_02",(.78,.60),1.0,1.04,1.0,"Dar")],{}),
("c04_01",0,99,"Crăciunul lui 1946. La Hotel Nacional sosesc niște domni foarte bine îmbrăcați.",[("c04_01",(.25,.62),1.0,1.04,1.0),("n_palarii",.34,1.0,1.05,1.0,"niște")],{"tag":"HAVANA"}),
("c04_02",0,99,"Sunt șefii mafiei americane. Au venit să împartă banii.",[("c04_02",(.35,.72),1.0,1.04,1.0)],{}),
("gd04",0,99,"America plătește chirie în Cuba, pentru un colț de insulă. 4.085 de dolari. Pe an.",[("n_cec",.50,1.0,1.05,1.0),("d_chair",(.30,.62),1.0,1.03,1.0,"4.085")],{"big":("4.085 $","PE AN","4.085")}),
("c02_14",8,99,"După Revoluție, Cuba a încasat unul singur. Din greșeală, spunea Fidel Castro.",[("c02_14",(.50,.36),1.0,1.04,1.0)],{}),
("c02_15",0,99,"Pe celelalte le ținea într-un sertar.",[("c02_15",(.48,.60),1.0,1.05,1.0,None,.1)],{}),
("c09_01",0,99,"Mai 1972. Pe aeroportul din București coboară Fidel Castro.",[("c09_01",(.42,.74),1.0,1.04,1.0)],{"tag":"BUCUREȘTI"}),
("c09_03",0,99,"Anul următor, Ceaușescu se duce el la Havana. Primește o medalie.",[("n_escorta",(.35,.62),1.0,1.04,1.0),("c09_03",.50,1.0,1.06,1.0,"Primește")],{"tag":"HAVANA, 1973"}),
("c11_06",0,99,"În vara lui 94, oamenii pun pe apă orice plutește. Uși. Butoaie. Anvelope.",[("n_pluta",.58,1.0,1.04,1.0),("c11_06",(.35,.52),1.0,1.04,1.0,"Uși")],{"tag":"1994"}),
("c13_06",0,99,"Vine chiar el la Havana. Primul președinte american după aproape 90 de ani.",[("obama16b",.5,1.0,1.0,1.0)],{"note":"Barack Obama, Havana, 2016"}),
("gd03",0,99,"Și ce legătură are România cu toate astea? Filmul întreg e deja pe YouTube, pe canalul Reconstituit. Abonează-te, ca să nu pierzi următoarea poveste!",[("n_vapor_ro",(.40,.66),1.0,1.04,1.0),("card",.5,1.0,1.0,1.0,"Filmul"),("n_malecon_auto",(.25,.42),1.0,1.04,1.0,"Abonează-te")],{"end":1}),
],sfx=[("van_pass","c04_01",0,-30),("rain_soft","n_palarii",0,-29),("tick","c04_02",.2,-28),("paper","n_cec",.3,-29),("paper","c02_14",.2,-28),("cabinet","c02_15",.1,-26),("rain_soft","c09_01",0,-31),("car_gravel","n_malecon_auto",0,-31)])
# 1 ian 2027, 18:10 (proprietarul): Ciorogârla ca enigmă, fără arme în imagine, voce sau text; YouTube, TikTok, Facebook, Instagram. Diferit de „Fochistul”
SIGILIU=dict(name="sigiliul",speed=1.06,music="vault_run",hy=900,head=("AU INTRAT","FĂRĂ SĂ RUPĂ SIGILIUL"),end=("FILMUL E PE YOUTUBE","CAUTĂ: RECONSTITUIT"),src={"card":"FILMUL COMPLET, PE YOUTUBE"},seg=[
("cg11",0,99,"Au furat dintr-o clădire păzită. Iar sigiliul, pe ușă, era întreg.",[("c5_slide",.60,1.0,1.04,1.0,None,0.),("c6_seal",.5,1.0,1.0,1.0,"Iar")],{}),
("cg02",0,99,"Ianuarie 2009, o pădure de lângă București. Gardul e tăiat. Lacătele au dispărut. Singurul bec e ars.",[("t_title",.5,1.0,1.0,1.0),("a4_cut",.42,1.0,1.05,1.0,"Gardul",.3),("c5_hasp",.5,1.0,1.0,1.0,"Lacătele"),("i5_bulb",.5,1.0,1.0,1.0,"Singurul")],{}),
("cg03",0,99,"Pe urmele hoților pleacă 76.000 de polițiști. Verifică aproape 650.000 de oameni. Nimic.",[("a5_checkpoint",.50,1.0,1.05,1.0),("d5_car",(.60,.74),1.0,1.03,1.0,"Verifică"),("d7_dog",.60,1.0,1.05,1.0,"Nimic.")],{"big":("76.000","DE POLIȚIȘTI","76.000"),"by":420}),
("cg04",0,99,"Așa că bănuiala cade pe cei dinăuntru. Trei sunt arestați. Unul e fochistul. Omul de la cazane.",[("d4_keys",.5,1.0,1.0,1.0),("e5_corridor",.5,1.0,1.0,1.0,"Trei"),("e4_fire",.50,1.0,1.05,1.0,"Unul")],{}),
("cg05",0,99,"Dar, în laborator, o urmă nu se potrivește cu nimeni. Cineva fusese acolo. Și nimeni nu știa cine.",[("e3_lab",.5,1.0,1.0,1.0),("g8_cell",.5,1.0,1.0,1.0,"o"),("e9_shadow",.5,1.0,1.0,1.0,"Cineva")],{}),
("cg06",0,99,"Aproape un an mai târziu, poliția ajunge la alți oameni. Unul dintre hoți era deja în baza națională de date genetice. Pentru o tâlhărie.",[("f1_village",.5,1.0,1.0,1.0),("g1_vans",(.45,.66),1.0,1.03,1.0,"poliția"),("g7_lab",.5,1.0,1.0,1.0,"Unul")],{}),
("cg07",0,99,"Crezi că fochistul scapă? Nu. Un tribunal îl condamnă pentru furt. Abia după opt luni, e achitat.",[("h2_court",.5,1.0,1.0,1.0),("h4_door",.5,1.0,1.0,1.0,"Abia")],{"note":"A rămas condamnat doar pentru călcarea consemnului.","na":"achitat"}),
("cg08",0,99,"Ce s-a furat din clădirea aceea? Și s-a găsit tot? Filmul întreg e pe YouTube, pe canalul Reconstituit. Abonează-te, ca să nu pierzi următoarea poveste!",[("c3_hole",.5,1.0,1.0,1.0),("i6_shed",.5,1.0,1.0,1.0,"Și"),("card",.5,1.0,1.0,1.0,"Filmul"),("i5_forest",.5,1.0,1.0,1.0,"Abonează-te")],{"end":1}),
],sfx=[("wagon_door","c5_slide",.1,-26),("wire_snap","a4_cut",.9,-25),("police_radio","a5_checkpoint",0,-30),("car_leave","d5_car",0,-32),("steps_leaves","d7_dog",0,-28),("cell_door","e5_corridor",.2,-26),("furnace","e4_fire",0,-27),("lab_hum","g8_cell",0,-31),("van_pass","g1_vans",0,-27),("court_room","h2_court",0,-31),("night_crickets","c3_hole",0,-34)])

# 1 ian 2027, 19:58 (proprietarul): ceferistul din miniatura „E RUPT!”, el pe tot parcursul, trenul care trece; altă poveste: unde s-a deschis ușa? Fără arme, lăzi militare sau vinovați
CEFERIST=dict(name="ceferistul",speed=1.07,music="heist",hy=980,hz=92,hd=2.6,head=("E RUPT!",""),end=("FILMUL E PE YOUTUBE","CAUTĂ: RECONSTITUIT"),src={"card_rupt":"FILMUL COMPLET, PE YOUTUBE"},seg=[
("X1",0,0,"E rupt! Veniți repede! Aici!",[("er_striga",.5,1.0,1.03,1.0,None,0.)],{"dlg":1}),
("ce01",0,99,"Iulie 2011. Giurgiu, ultima gară dinainte de graniță. Un ceferist ia trenul la rând. La vagonul 13, se oprește.",[("r_gara",(.42,.62),1.0,1.03,1.0,None,.2),("er_merge",.5,1.0,1.0,1.0,"Un",0.)],{}),
("ce02",0,99,"Sigiliul e rupt. Ușa e deschisă. Lipsesc 4 lăzi. Iar în trenul ăsta călătoreau 10 jandarmi.",[("er_sigiliu",.5,1.0,1.0,1.0,None,0.),("er_gol",.5,1.0,1.0,1.0,"Lipsesc",0.),("s_guards_n",.5,1.0,1.04,1.0,"Iar",0.)],{"big":("10 JANDARMI","ERAU ÎN TREN","10"),"by":-60}),
("ce03",0,99,"Unde s-a deschis ușa? De la Brașov până aici, trenul oprise sau încetinise de vreo 10 ori.",[("er_capat",.5,1.0,1.0,1.0,None,0.),("r_cimpie",(.26,.72),1.0,1.0,1.0,"trenul",1.2)],{}),
("ce04",0,99,"Prima pistă e mecanicul. Oprise în câmp, lângă o mașină. Dar el vindea motorină.",[("v_mec",.5,1.0,1.03,1.0),("r_stanesti",(.42,.50),1.0,1.0,1.0,"Oprise",.2),("v_cans",.5,1.0,1.03,1.0,"Dar",0.)],{}),
("ce05",0,99,"Jandarmii spun că, la Rădulești, toate sigiliile erau întregi. Deci ușa s-a deschis după aceea.",[("v_gend",.5,1.0,1.04,1.0,None,0.),("r_sigiliu",.48,1.0,1.03,1.0,"toate",.5),("er_trece",.5,1.0,1.0,1.0,"Deci",2.6)],{}),
("ce06",0,99,"Numai că lăzile apar în partea cealaltă. Lângă București. Trei dintre ele, într-o fântână secată.",[("g1_search",.55,1.0,1.03,1.0,None,.2),("s_well",.5,1.0,1.04,1.0,"Trei",0.)],{}),
("ce07",0,99,"Iar pe acolo trenul trecuse înainte. Atunci, pe unde mersese cu ușa deschisă? Și cum de n-a văzut nimeni?",[("tren_b",.5,1.0,1.0,1.0,None,.2),("tren_a",.5,1.0,1.0,1.0,"Atunci",.3),("s_train",.5,1.0,1.03,1.0,"Și",0.)],{}),
("ce08",0,99,"Cine a luat lăzile? La răspunsul ăsta nu te-ai fi gândit.",[("s_agents",.5,1.0,1.04,1.0,None,0.)],{}),
("ce09",0,99,"Filmul întreg e pe YouTube, pe canalul Reconstituit. Abonează-te, ca să nu pierzi următoarea poveste!",[("card_rupt",.5,1.0,1.0,1.0),("a2_walk",(.30,.34),1.0,1.03,1.0,"Abonează-te",.2)],{"end":1}),
],sfx=[("steps_ballast","er_merge",0,-28),("wire_snap","er_sigiliu",.2,-25),("wagon_door","er_gol",0,-28),("train_pass","r_cimpie",.6,-27),("car_gravel","v_cans",0,-31),("train_ride","v_gend",0,-31),("steps_leaves","g1_search",0,-30),("train_pass","er_trece",0,-24),("train_ride","tren_a",0,-28)])

# 1 ian 2027, 20:07 (proprietarul): fermierul din miniatura „M-A STROPIT!” și avionul în prima scenă; poveste nouă: evadarea camuflată în zbor de stropit. Filmul e încă unlisted: „apare în curând”
STROPIT=dict(name="m_a_stropit",speed=1.07,music="vault_run",hy=1088,endy=900,hz=80,hd=2.6,head=("M-A STROPIT!",""),end=("URMEAZĂ PE YOUTUBE","CAUTĂ: RECONSTITUIT"),src={"card_stropit":"FILMUL ÎNTREG, ÎN CURÂND"},seg=[
("X6",0,0,"M-a stropit! Avionul ăla m-a stropit!",[("st_striga",.5,1.0,1.03,1.0,None,0.)],{"dlg":1}),
("ms01",0,99,"Cine vedea avionul ăsta știa ce face. Stropește culturile. Pe asta s-a bazat și pilotul.",[("st_lan",.5,1.0,1.0,1.0,None,0.),("m_an2_stropit",(.50,.60),1.0,1.0,1.0,"Stropește",.5),("b01_pilot",(.30,.36),1.0,1.03,1.0,"Pe",.2)],{}),
("ms02",0,99,"Pe 3 iulie 1980, la bord avea 20 de oameni. Fugeau din România.",[("e02_interior",(.46,.56),1.0,1.03,1.0,None,.2),("m_an2_cabluri_v",.5,1.0,1.0,1.0,"Fugeau",.3)],{"big":("20 DE OAMENI","ÎNTR-UN AVION DE STROPIT","20"),"by":-60}),
("ms03",0,99,"Nu s-au ascuns. Au zburat la vedere, la câțiva metri de pământ, ca un avion aflat la muncă.",[("m_an2_umbra_v",.5,1.0,1.0,1.0,None,.2),("m_an2_jos_v",.5,1.0,1.03,1.0,"câțiva",.6)],{}),
("ms04",0,99,"În Ungaria, oamenii de pe câmp ridicau mâna și îl salutau. Avioane la fel stropeau și la ei.",[("f06_camp",(.50,.60),1.0,1.03,1.0,None,.2),("m_an2_peste_v",.5,1.0,1.0,1.0,"Avioane",.2)],{"tag":"UNGARIA"}),
("ms05",0,99,"Înăuntru mirosea a chimicale. Copiilor li se făcea rău. Iar benzina era pe terminate.",[("g01_miros",(.42,.52),1.0,1.03,1.0,None,.2),("h05_zero",(.72,.82),1.0,1.04,1.0,"Iar",.3)],{}),
("ms06",0,99,"În Austria, avionul s-a oprit într-un lan de porumb. Țăranii au alergat spre el. Nu știau cine e înăuntru.",[("m_an2_porumb_v",.5,1.0,1.0,1.0,None,1.2),("st_alearga",.5,1.0,1.0,1.0,"Țăranii",0.)],{"tag":"AUSTRIA"}),
("ms07",0,99,"Iar acasă, în România, cineva îi dăduse deja de gol. Cine? Exact cine nu te aștepți.",[("d02_umbra",.56,1.0,1.04,1.0,None,.2),("r5_receptor_jos",(.48,.55),1.0,1.04,1.0,"Cine#1",.2)],{}),
("ms08",0,99,"Filmul întreg apare în curând pe YouTube, pe canalul Reconstituit. Abonează-te, ca să-l vezi printre primii!",[("card_stropit",.5,1.0,1.0,1.0),("st_sterge",.5,1.0,1.0,1.0,"Abonează-te",0.)],{"end":1}),
],sfx=[("motor_vechi","st_striga",0,-27),("rain_soft","st_striga",0,-29),("train_ride","m_an2_cabluri_v",0,-33),("motor_vechi","m_an2_jos_v",0,-29),("summer_field","f06_camp",0,-31),("steps_leaves","st_alearga",0,-26),("phone_line","d02_umbra",0,-32),("cell_door","r5_receptor_jos",.8,-30),("rain_soft","st_sterge",0,-32)])

# 1 ian 2027, 21:05 (proprietarul): avioanele 3D în prima scenă, de ce a atacat Trump Cuba, trimite la film. Patru explicații, fără verdict; fără bombe, drone sau arme în imagine, voce ori text
DECE=dict(name="de_ce_cuba",speed=1.06,music="heist",hd=3.2,hy=440,head=("DE CE CUBA?",""),end=("FILMUL E PE YOUTUBE","CAUTĂ: RECONSTITUIT"),endy=1010,src={"card_cuba":"FILMUL COMPLET, PE YOUTUBE"},seg=[
("kb01",0,99,"Patru avioane, în noapte. La capătul drumului, Cuba. Ordinul l-a dat Donald Trump. De ce?",[("m_jeturi_v",.5,1.0,1.0,1.0,None,0.),("y_pen",(.22,.30),1.0,1.04,1.0,"Ordinul",.1)],{"tag":"28 DECEMBRIE 2026","sy":("m_jeturi_v",690)}),
("kb02",0,99,"Explicația lui: la Havana se construia ceva care putea zbura până în America. Până în Florida sunt doar 150 de kilometri.",[("n_santier_seara",(.40,.56),1.0,1.03,1.0,None,.1),("m_150_v",.5,1.0,1.0,1.0,"Până",.5)],{"big":("150 KM","PÂNĂ ÎN FLORIDA","150"),"by":-20}),
("kb03",0,99,"Numai că doi politicieni americani, informați chiar de guvern, spun că n-au văzut niciun pericol iminent. Iar Havana neagă totul.",[("y_briefing",(.53,.53),1.0,1.04,1.0,None,.1),("x_senate",(.50,.56),1.0,1.04,1.0,"spun",.1),("a_phone",(.34,.40),1.0,1.04,1.0,"Iar",.2)],{"note":"Senatorul Warner și congresmanul Himes, 28 decembrie 2026","nz":"Iar"}),
("kb04",0,99,"A doua explicație: presiunea. Din ianuarie, insula rămâne fără petrol. Apoi, fără lumină. Iar liderilor li s-ar fi oferit exilul.",[("b_queue",(.40,.56),1.0,1.03,1.0,None,.1),("b_candle",(.42,.50),1.0,1.04,1.0,"Apoi",.1),("d_jet",(.44,.50),1.0,1.04,1.0,"Iar",.1)],{"note":"Potrivit New York Times. Havana răspunde: „basme”.","na":"liderilor"}),
("kb05",0,99,"A treia: Trump vrea alt regim la Havana. Asta a spus-o chiar el.",[("g_mural",(.54,.60),1.0,1.03,1.0,None,.1),("d_news",(.46,.54),1.0,1.04,1.0,"Asta",.1)],{}),
("kb06",0,99,"A patra vine de la adversarii lui: că voia să pară puternic. E o acuzație, nu o dovadă.",[("y_vote",(.40,.56),1.0,1.03,1.0,None,.1),("g_scale",(.50,.54),1.0,1.04,1.0,"E",.1)],{}),
("kb07",0,99,"Care e cea adevărată? Poate mai multe deodată. Dar povestea începe mult mai devreme. Tot noaptea, tot în portul Havanei.",[("f_papers",(.44,.50),1.0,1.04,1.0,None,.1),("m_maine_noapte",(.26,.44),1.0,1.03,1.0,"Dar",.1)],{}),
("ce09",0,99,"Filmul întreg e pe YouTube, pe canalul Reconstituit. Abonează-te, ca să nu pierzi următoarea poveste!",[("card_cuba",.5,1.0,1.0,1.0),("h_malecon",(.36,.42),1.0,1.04,1.0,"Abonează-te",.1)],{"end":1}),
],sfx=[("wind_forest","m_jeturi_v",0,-24),("paper","y_pen",.1,-32),("phone_line","a_phone",0,-33),("car_gravel","b_queue",0,-34),("night_crickets","b_candle",0,-32),("court_room","y_vote",0,-31),("paper","f_papers",.2,-31)])

# 2 ian 2027, 01:09 (proprietarul): trei Short-uri noi înaintea ep. 007, alarmante și emoționante, fără să supere nicio tabără: fără „dictator”, fără verdict; ambele păreri rostite; fără arme sau execuție
URM=("URMEAZĂ PE YOUTUBE","CAUTĂ: RECONSTITUIT")
AUTO2=dict(name="ceausescu_autostopul",speed=1.06,music="vault_run",hy=430,hd=2.9,endy=900,head=("FĂCEAU AUTOSTOPUL",""),end=URM,src={"card7":"FILMUL ÎNTREG, ÎN CURÂND"},seg=[
("X7",0,0,"Uite-i! Fac autostopul! Știi cine sunt ăștia?",[("ca_striga",.5,1.0,1.03,1.0,None,0.)],{"dlg":1,"sy":("ca_striga",700)}),
("fa01",0,99,"22 decembrie 1989. La marginea unei șosele, doi bătrâni încearcă să oprească o mașină. Cu o oră în urmă, conduceau România.",[("au_drum",.5,1.0,1.04,1.0,None,0.),("au_mana",.5,1.0,1.03,1.0,"doi",0.),("au_birou",.5,1.0,1.05,1.0,"Cu",0.)],{}),
("fa02",0,99,"Elicopterul i-a lăsat într-un câmp și a plecat fără ei. Trece un Mercedes. Trece o Dacie. Nu-i ia nimeni.",[("p_pleaca_v",.5,1.0,1.03,1.0,None,.6),("e02_mercedes",.5,1.0,1.0,1.0,"Trece"),("p_trece_v",.5,1.0,1.0,1.0,"Trece#2",1.2)],{}),
("fa03",0,99,"Apoi, o Dacie roșie frânează. La volan e un medic, care se întoarce de la serviciu.",[("p_rosie_v",.5,1.0,1.03,1.0,None,1.7),("r7_trusa",.48,1.0,1.04,1.0,"La")],{}),
("fa04",0,99,"Pune-te în locul lui. În spatele tău stă omul din toate tablourile. Iar televizorul tocmai a anunțat că a fugit. Ce faci?",[("r7_maini_volan",.58,1.0,1.04,1.0),("a04_caciula_v",.5,1.0,1.0,1.0,"spatele",0.),("c06_televizor_v",.5,1.0,1.03,1.0,"Iar",0.),("k02_oglinda",.5,1.0,1.0,1.0,"Ce")],{}),
("fa05",0,99,"Medicul trage pe dreapta. Spune că nu mai are benzină. Urmează a doua mașină. A treia. A patra.",[("p_dreapta_v",.5,1.0,1.03,1.0,None,.4),("e10_ac",.5,1.0,1.0,1.0,"Spune"),("p_patru_v",.5,1.0,1.0,1.0,"Urmează",.6)],{}),
("fa06",0,99,"Unii îl plâng. Alții nu l-au iertat niciodată. Dar, în ziua aceea, nimeni nu știa unde se termină drumul.",[("f09_scaun",.5,1.0,1.0,1.0),("b01_lumanari_v",.5,1.0,1.03,1.0,"Alții",0.),("r7_drum_gol",.40,1.0,1.04,1.0,"Dar")],{}),
("fa07",0,99,"Ce s-a întâmplat în cele patru mașini? Filmul întreg urmează să apară pe YouTube, pe canalul Reconstituit. Abonează-te, ca să-l vezi printre primii!",[("p_drum_s_v",.5,1.0,1.0,1.0,None,.3),("card7",.5,1.0,1.0,1.0,"Filmul"),("a05_mana",.5,1.0,1.0,1.0,"Abonează-te")],{"end":1}),
],sfx=[("wind_forest","ca_striga",0,-28),("wind_forest","au_drum",0,-30),("van_pass","e02_mercedes",.1,-27),("car_leave","p_trece_v",0,-30),("car_gravel","p_rosie_v",.9,-29),("car_gravel","p_dreapta_v",.6,-27),("wind_forest","a05_mana",0,-31)])
TREI=dict(name="ceausescu_trei_zile",speed=1.05,music="memory_piano",hy=430,hz=200,hd=3.0,endy=900,head=("MAI AU 3 ZILE",""),end=URM,src={"card7":"FILMUL ÎNTREG, ÎN CURÂND"},seg=[
("tz01",0,99,"Mai au 3 zile. Și niciunul dintre ei nu știe.",[("ca_cearta",.5,1.0,1.03,1.0,None,0.)],{"sy":("ca_cearta",700)}),
("tz02",0,99,"Târgoviște, seara de 22 decembrie 1989. Nicolae și Elena Ceaușescu sunt aduși într-o cazarmă. De dimineață, conduceau o țară.",[("p_aro_d_v",.5,1.0,1.03,1.0,None,0.),("i04_poarta_v",.5,1.0,1.03,1.0,"Nicolae",0.),("au_birou",.5,1.0,1.05,1.0,"dimineață",0.)],{}),
("tz03",0,99,"Acum au o cameră, două paturi, o felie de brânză și un ceai. Noaptea, se ascund sub paturi.",[("r7_cearta2",.455,1.0,1.0,1.0,None,0.),("j01_masa_v",.5,1.0,1.03,1.0,"o#2",0.),("j01_pat_v",.5,1.0,1.04,1.0,"Noaptea",0.)],{"tag":"DUPĂ NOTA MILIȚIANULUI"}),
("tz04",0,99,"Cu ei e un milițian. Tot ce a văzut acolo a scris într-o notă. Arhiva a publicat-o abia în 2026.",[("r7_paza",.50,1.0,1.04,1.0,None,0.),("h02_foaie",.5,1.0,1.0,1.0,"Tot"),("r7_cutie_arh",.64,1.0,1.04,1.0,"Arhiva",.3)],{}),
("tz05",0,99,"Scrie că s-au certat. El i-a spus: „Vezi dacă m-am luat după voi, iată unde am ajuns.”",[("j03_spate",(.24,.70),1.0,1.0,1.0,None,0.),("r7_caciula",.36,1.0,1.05,1.0,"iată")],{"tag":"DUPĂ NOTA MILIȚIANULUI"}),
("tz06",0,99,"Scrie că, într-o noapte, i-a oferit 5 milioane de lei, ca să-i scoată de acolo. Milițianul n-a făcut-o.",[("r7_ceas_noapte",.78,1.0,1.04,1.0),("j04_mana",.5,1.0,1.0,1.0,"Milițianul")],{"big":("5.000.000","DE LEI","5"),"bz":"Milițianul"}),
("tz07",0,99,"De Crăciun, drumul lor s-a terminat. Pentru unii, a fost dreptate. Pentru alții, o nedreptate. Noi îți arătăm doar ce s-a întâmplat, oră cu oră.",[("i06_poarta_v",.5,1.0,1.03,1.0,None,0.),("b01_lumanari_v",.5,1.0,1.03,1.0,"Pentru",0.),("f09_scaun",.5,1.0,1.0,1.0,"Pentru#2"),("r7_drum_gol",.40,1.0,1.04,1.0,"Noi")],{}),
("tz08",0,99,"Filmul întreg urmează să apară pe YouTube, pe canalul Reconstituit. Abonează-te, ca să fii anunțat când iese!",[("card7",.5,1.0,1.0,1.0),("au_drum",.5,1.0,1.04,1.0,"Abonează-te",0.)],{"end":1}),
],sfx=[("wind_forest","ca_cearta",0,-28),("car_leave","p_aro_d_v",0,-30),("steel_door","i04_poarta_v",.3,-31),("night_crickets","j01_pat_v",0,-36),("paper","h02_foaie",.1,-30),("paper","r7_cutie_arh",.3,-30),("tick","r7_ceas_noapte",0,-32),("rain_soft","i06_poarta_v",0,-32),("wind_forest","au_drum",0,-30)])
PRIND=dict(name="ceausescu_ma_duc",speed=1.06,music="heist",hy=690,hd=3.0,endy=900,head=("MĂ DUC SĂ-L PRIND!",""),end=URM,src={"card7":"FILMUL ÎNTREG, ÎN CURÂND"},seg=[
("pr01",0,99,"„Eu mă duc să-l prind.” Atât a spus un subofițer, când toți ceilalți ezitau.",[("ca_umar",.5,1.0,1.03,1.0,None,0.)],{}),
("pr02",0,99,"Târgoviște, 22 decembrie 1989. La miliție sunase telefonul. O voce fără nume: l-am văzut pe Ceaușescu.",[("f03_combinat",.45,1.0,1.06,1.0,None,0.),("g01_telefon_v",.5,1.0,1.04,1.0,"La",0.),("r7_cabina",.38,1.0,1.04,1.0,"O")],{}),
("pr03",0,99,"Pleacă 2 oameni, într-o Dacie albă. Unul are 33 de ani. Celălalt, 26.",[("p_alba_v",.5,1.0,1.03,1.0,None,.2),("r7_doi",.45,1.0,1.04,1.0,"Unul")],{}),
("pr04",0,99,"Îi găsesc. El și Elena urcă în spate. Dar, la primul pod, cineva îi recunoaște.",[("g05_portiere_v",.5,1.0,1.03,1.0,None,0.),("g06_palma_v",.5,1.0,1.03,1.0,"Dar",0.)],{}),
("pr05",0,99,"3 sau 4 mașini se iau după ei. Îi lovesc din toate părțile. Trec pe roșu. O dată. Încă o dată.",[("p_urm",(.45,.55),1.0,1.0,1.0,None,.3),("p_urm2",.43,1.0,1.0,1.0,"Îi",1.2),("p_semafor",.45,1.0,1.0,1.0,"Trec",.2)],{}),
("pr06",0,99,"În spate, omul pe care îl caută o țară întreagă. În urmă, mulțimea. Iar sediul miliției e deja devastat. Unde te duci?",[("a04_caciula_v",.5,1.0,1.03,1.0,None,0.),("g05_geam",.5,1.0,1.0,1.0,"În#2"),("g10_usa_v",.5,1.0,1.03,1.0,"Iar",0.),("k02_oglinda",.5,1.0,1.0,1.0,"Unde")],{}),
("pr07",0,99,"Ies pe câmp. Acoperă mașina cu stuf. Și așteaptă, în tăcere, să se facă noapte.",[("p_stuf_v",.5,1.0,1.03,1.0,None,.6),("p_faruri_v",.5,1.0,1.03,1.0,"Și",0.)],{"tag":"DUPĂ NOTA MILIȚIANULUI"}),
("pr08",0,99,"Filmul întreg urmează să apară pe YouTube, pe canalul Reconstituit. Abonează-te, ca să afli cum au scăpat de acolo!",[("card7",.5,1.0,1.0,1.0),("h06_portiera",.5,1.0,1.0,1.0,"Abonează-te")],{"end":1}),
],sfx=[("steps_leaves","ca_umar",0,-33),("phone_line","r7_cabina",0,-31),("van_pass","p_alba_v",.1,-26),("car_leave","p_urm",0,-27),("car_gravel","p_urm2",.1,-24),("van_pass","p_semafor",0,-26),("court_room","g05_geam",0,-31),("sack","p_stuf_v",.6,-29),("night_crickets","p_faruri_v",0,-33),("wind_forest","h06_portiera",0,-31)])

# 2 ian 2027, 11:33 (proprietarul): trei Short-uri înaintea ep. 008. Prima scenă: hoții urcă în locomotivă, titlu „AU FURAT LOCOMOTIVA!”; filmul urmează pe YouTube, abonare pentru notificare. Fără arme în imagine, voce ori text
_L=dict(hy=388,hc=(.93,.13,.10),hz=176,hd=3.2,endy=330,head=("AU FURAT","LOCOMOTIVA!"),end=URM,src={"card8":"FILMUL ÎNTREG, ÎN CURÂND"})
_F="Filmul întreg urmează să apară pe YouTube, pe canalul Reconstituit. Abonează-te, ca să primești notificarea când apare!"
LOCO1=dict(name="loco_povestea",speed=1.05,music="heist",**_L,seg=[
("X8",0,0,"Urcă! Urcă, bă, mai repede!",[("v_urca1",.5,1.0,1.03,1.0,None,0.)],{"dlg":1}),
("lo01",0,99,"Au furat o locomotivă. Nu ca s-o vândă. 7 oameni vor să fugă cu ea din România.",[("v_urca3",.5,1.0,1.0,1.0,None,.2),("p_singura_v",.5,1.0,1.0,1.0,"7",.3)],{}),
("lo02",0,99,"Jimbolia, anii '70. De aici până la graniță, trei kilometri și jumătate de linie dreaptă. Iar mecanicul doarme la 30 de metri.",[("v_parcata",.5,1.0,1.03,1.0,None,0.),("p_harta2_v",.5,1.0,1.0,1.0,"De",.2),("v_doarme",.5,1.0,1.03,1.0,"Iar",0.)],{"tag":"JIMBOLIA, ANII ’70"}),
("lo03",0,99,"Apasă pe buton. Motorul tușește și tace.",[("c_buton",.45,1.0,1.03,1.0,None,0.)],{}),
("e8d08",0,99,"Nu pornește!",[("v_nuporneste",.5,1.0,1.03,1.0,None,0.)],{"dlg":1}),
("lo04",0,99,"Mai încearcă o dată. Acum pornește și se aude în toată strada. Nu se mai pot întoarce.",[(">",),("p_motor2_v",.5,1.0,1.0,1.0,"Acum",.9),("v_caine",.5,1.0,1.03,1.0,"Nu",0.)],{}),
("lo05",0,99,"Frânele merg cu aer, iar aerul se strânge în câteva minute. Așa că au de ales: stau și îi prinde cineva, sau pleacă fără frâne.",[("v_nuarefrane",.5,1.0,1.03,1.0,None,0.),("v_incet",.5,1.0,1.03,1.0,"Așa",0.)],{}),
("lo06",0,99,"Pleacă. 45 de tone, prin noapte, spre graniță. Și nu se pot opri.",[("p_pleaca_v",.5,1.0,1.0,1.0,None,.2),("p_viteza_v",.5,1.0,1.0,1.0,"Și",.9)],{"big":("45 DE TONE","FĂRĂ FRÂNE","45"),"by":-60}),
("lo07",0,99,"Ce-i așteaptă la capătul liniei?",[("p_foisor1_v",.5,1.0,1.0,1.0,None,.2)],{}),
("lo08",0,99,_F,[("card8",.5,1.0,1.0,1.0),("v_singura",.5,1.0,1.03,1.0,"Abonează-te",0.)],{"end":1}),
],sfx=[("loco_ralanti","v_urca1",0,-28),("loco_mers","p_singura_v",0,-28),("sforait","v_doarme",.1,-27),("demaraj_esuat","c_buton",.5,-22),("pornire","p_motor2_v",0,-21),("caini","v_caine",0,-25),("loco_ralanti","v_nuarefrane",0,-31),("loco_trece","p_pleaca_v",0,-23),("loco_mers","p_viteza_v",0,-28),("vant_camp","p_foisor1_v",0,-30)])
LOCO2=dict(name="loco_mecanicul",speed=1.05,music="vault_run",**_L,seg=[
("X9",0,0,"Încet, bă, că se trezește!",[("v_urca2",.5,1.0,1.03,1.0,None,0.)],{"dlg":1}),
("lm01",0,99,"Mecanicul își ținea locomotiva la poartă, ca pe o Dacie. Și tot orașul știa.",[("v_parcata",.5,1.0,1.03,1.0,None,0.)],{"tag":"JIMBOLIA, ANII ’70"}),
("lm02",0,99,"Într-o noapte, în timp ce el doarme, 7 oameni urcă în cabină. Vor să fugă cu ea din România.",[("v_doarme",.5,1.0,1.03,1.0,None,0.),("v_urca3",.5,1.0,1.0,1.0,"7",0.)],{"big":("7 OAMENI","ÎNTR-O CABINĂ","7"),"by":-60}),
("lm03",0,99,"Pornesc motorul. Dar locomotiva stă pe o linie moartă. Cineva trebuie să coboare și să schimbe macazul.",[("p_motor2_v",.5,1.0,1.0,1.0,None,.9),("v_macaz",.5,1.0,1.03,1.0,"Cineva",0.)],{}),
("lm04",0,99,"Două șine se mută cu o palmă. Locomotiva iese din spatele casei și dispare în noapte.",[("p_limba_v",.5,1.0,1.0,1.0,None,.4),("p_pleaca_v",.5,1.0,1.0,1.0,"Locomotiva",.2)],{}),
("lm05",0,99,"Dimineața, omul deschide geamul. La poartă a rămas doar șina.",[("v_striga",.5,1.0,1.03,1.0,None,0.),("p_gol_v",.5,1.0,1.0,1.0,"La",.3)],{}),
("e8g07",0,99,"Unde mi-e locomotiva?!",[("v_gol",.5,1.0,1.03,1.0,None,0.)],{"dlg":1}),
("lm06",0,99,"Locomotiva lui era deja în altă țară, abandonată pe linie. Iar el trebuia să explice cum a pierdut 45 de tone.",[("v_sta",.5,1.0,1.03,1.0,None,0.),("v_spate",.5,1.0,1.03,1.0,"Iar",0.),("v_singura",.5,1.0,1.03,1.0,"cum",0.)],{}),
("lm07",0,99,"Cum au trecut granița, fără să-i oprească nimeni?",[("p_stalp2_v",.5,1.0,1.0,1.0,None,.3)],{}),
("lo08",0,99,_F,[("card8",.5,1.0,1.0,1.0),("v_incet",.5,1.0,1.03,1.0,"Abonează-te",0.)],{"end":1}),
],sfx=[("greieri","v_urca2",0,-30),("zori","v_parcata",0,-32),("sforait","v_doarme",.1,-27),("pornire","p_motor2_v",0,-22),("macaz","v_macaz",.8,-21),("macaz","p_limba_v",.3,-26),("loco_trece","p_pleaca_v",0,-24),("zori","p_gol_v",0,-29),("loco_ralanti","v_sta",0,-31),("loco_trece","p_stalp2_v",0,-22)])
LOCO3=dict(name="loco_cinci_minute",speed=1.06,music="heist",**_L,seg=[
("e8e05",0,99,"Merge! Urcă! Urcă!",[("v_urca3",.5,1.0,1.0,1.0,None,0.)],{"dlg":1}),
("l501",0,99,"Au furat o locomotivă. Și au 5 minute ca să scape din România.",[(">",),("p_viteza_v",.5,1.0,1.0,1.0,"Și",.9)],{"big":("5 MINUTE","PÂNĂ LA GRANIȚĂ","5"),"by":-60}),
("l502",0,99,"Sunt 7 oameni. Planul lor are 3 probleme. Unu: face zgomot. Doi: nu poate ocoli pe nimeni. Trei: la început, nu are frâne.",[("p_singura_v",.5,1.0,1.0,1.0,None,.2),("v_caine",.5,1.0,1.03,1.0,"Unu",0.),("p_limba_v",.5,1.0,1.0,1.0,"Doi",.4),("v_nuarefrane",.5,1.0,1.03,1.0,"Trei",0.)],{}),
("l503",0,99,"Pe câmp sunt foișoare, câini și sârmă. Toate caută un om care se târăște. Nu o locomotivă.",[("p_foisor1_v",.5,1.0,1.0,1.0,None,.2),("c_binoclu",.33,1.0,1.03,1.0,"Toate",0.),("p_pleaca_v",.5,1.0,1.0,1.0,"Nu",.4)],{}),
("e8e14",0,99,"Ce tren e ăsta?!",[("v_cetren",.5,1.0,1.03,1.0,None,0.)],{"dlg":1}),
("l504",0,99,"Pe linia asta treceau marfare. Numai că marfarul are vagoane. Asta nu trage nimic.",[("p_marfar_v",.5,1.0,1.0,1.0,None,.2),("v_singura",.5,1.0,1.03,1.0,"nu",0.)],{}),
("l505",0,99,"Ultimul kilometru. Acum au aer în frâne. Și nu mai vor să frâneze.",[("p_harta2_v",.5,1.0,1.0,1.0,None,1.2),("v_nuporneste",.5,1.0,1.03,1.0,"Și",0.)],{}),
("e8f06",0,99,"Stâlpul! Uite stâlpul!",[("v_stalpul",.5,1.0,1.03,1.0,None,0.)],{"dlg":1}),
("l506",0,99,"Un stâlp. Atât era granița. Au ajuns la el?",[("p_stalpgol_v",.5,1.0,1.10,1.0,None,0.)],{}),
("lo08",0,99,_F,[("card8",.5,1.0,1.0,1.0),("v_urca2",.5,1.0,1.03,1.0,"Abonează-te",0.)],{"end":1}),
],sfx=[("loco_ralanti","v_urca3",0,-27),("loco_mers","p_viteza_v",0,-27),("caini","v_caine",0,-25),("macaz","p_limba_v",.3,-26),("vant_camp","p_foisor1_v",0,-30),("marfar","p_marfar_v",0,-23),("loco_mers","v_stalpul",0,-30),("vant_camp","p_stalpgol_v",0,-28)])

# 2 ian 2027, 13:11 (proprietarul): ep. 005 e public; Short-urile cu avionul trimit direct la film („e pe YouTube”), nu mai spun „urmează”
_ACUM="Filmul întreg e pe YouTube, pe canalul Reconstituit. Abonează-te, ca să nu pierzi următoarea poveste!"
def _acum(E,nume,ultimul,src=None,**k):
    D=dict(E,name=nume,end=FIN,**k); D["seg"]=E["seg"][:-1]+[("ce09",0,99,_ACUM,[("card_avion",.5,1.0,1.0,1.0),ultimul],{"end":1})]
    D["src"]={"card_avion":"FILMUL ÎNTREG, PE YOUTUBE"}; return D
AN2D2=_acum(AN2D,"an2_acum",("m_an2_sus_v",.5,1.0,1.04,1.0,"Abonează-te"))
STROPIT2=_acum(STROPIT,"m_a_stropit_acum",("st_sterge",.5,1.0,1.0,1.0,"Abonează-te",0.))
AN2C2=_acum(AN2C,"an2_securitatea_acum",("m_an2_sus_v",.5,1.0,1.04,1.0,"Abonează-te"),raw=("an2_primul",),head=None)
AN2C2["seg"][0]=AN2C["seg"][0][:4]+([("an2_primul",.5,1.0,1.0,1.0,None,.3),("r5_umbra_aus",(.60,.54),1.0,1.05,1.0,"Securitatea")],{})
