#!/usr/bin/env python3
"""Verified brand facts, real Google Maps reviews, gallery items, FAQs, and blog case studies for Atelierul de Sprâncene Adela Czitron."""

REPO_NAME = "atelierul-de-sprancene-adela-czitron"
SITE_URL = "https://atelieruldesprancene.ro/"

BRAND = {
    "name": "Atelierul de Sprâncene Adela Czitron",
    "short_name": "Adela Czitron",
    "person": "Adela Czitron",
    "role": "Trainer Brow Artist & Specialist Laminare",
    "experience_years": "10+",
    "city": "Pitești",
    "county": "Argeș",
    "postal_code": "110001",
    "street": "Strada Ana Ipătescu nr. 2, bl. 2, sc. A, ap. 1",
    "street_short": "Str. Ana Ipătescu nr. 2, Pitești",
    "full_address": "Strada Ana Ipătescu nr. 2, bl. 2, sc. A, ap. 1, 110001 Pitești, jud. Argeș",
    "phone_e164": "+40785697475",
    "phone_display": "0785 697 475",
    "whatsapp_url": "https://wa.me/40785697475",
    "instagram_handle": "@adela.sprancene.pitesti",
    "instagram_url": "https://www.instagram.com/adela.sprancene.pitesti/",
    "threads_url": "https://www.threads.net/@adela.sprancene.pitesti",
    "directions_url": "https://www.google.com/maps/dir/?api=1&destination=44.860158%2C24.8697102",
    "maps_url": "https://www.google.com/maps/search/?api=1&query=Atelierul+de+Spr%C3%A2ncene+Adela+Czitron+Strada+Ana+Ip%C4%83tescu+2+Pite%C8%99ti",
    "firmadeaur_url": "https://www.firmadeaur.ro/company/atelierul-de-sprancene-adela-czitron-4427868",
    "ambassador_brand": "@beautyandart.ro",
    "ambassador_url": "https://www.instagram.com/beautyandart.ro/",
    "ambassador_code": "ADELA10",
    "rating_value": "5.0",
    "rating_count": "15",
    "geo_lat": "44.8598964",
    "geo_lng": "24.8694595",
    "date_published": "2026-12-27",
}

# 100% Verbatim Real Public Google Maps Reviews (verified via Firma de Aur / Google Maps)
REAL_REVIEWS = [
    {
        "author": "Mihaela M.",
        "source": "Recenzie Google Maps",
        "rating": 5,
        "quote": "Ada este perfectionista, serioasa si foarte creativa in ceea ce face. Din salonul ei iesi fericita cu tine si parca mai increzatoare. Multumesc, draga mea.",
    },
    {
        "author": "Diana A.",
        "source": "Recenzie Google Maps · Clientă de 10 ani",
        "rating": 5,
        "quote": "Ada face cele mai frumoase si profi sprâncene din Pitesti. Vin la ea de 10 ani si am fost mereu foarte mulțumita. Tine-o tot asa, Ada!",
    },
    {
        "author": "Dana B.",
        "source": "Recenzie Google Maps",
        "rating": 5,
        "quote": "Servicii de calitate! Simetrie, stil și naturalețe!!",
    },
]

# Gallery items mapped to real processed slugs in media-manifest.json
GALLERY_ITEMS = [
    {
        "slug": "laminare-sprancene-dupa-blonda",
        "cat": "laminare",
        "title": "Laminare și stilizare sprâncene pe păr blond",
        "sub": "Direcționare naturală și nuanță caldă echilibrată",
    },
    {
        "slug": "tonare-vopsire-sprancene-dupa",
        "cat": "tonare",
        "title": "Tonare și vopsire pentru corectarea asimetriei",
        "sub": "Armonizare cu nuanța părului fără decolorare agresivă",
    },
    {
        "slug": "korean-lash-lift-dupa-ochi-caprui",
        "cat": "korean-lash",
        "title": "Laminare gene tehnica coreeană (Korean Lash Lift)",
        "sub": "Curbură curată de la baza genelor, efect până la 7 săptămâni",
    },
    {
        "slug": "korean-lash-lift-dupa-profil",
        "cat": "korean-lash",
        "title": "Korean Lash Lift pe gene drepte",
        "sub": "Ridicare vizibilă de la rădăcină fără extensii",
    },
    {
        "slug": "korean-lash-lift-macro-curbura-radacina",
        "cat": "korean-lash",
        "title": "Detaliu macro laminare gene coreeană",
        "sub": "Separare fir cu fir și curbură uniformă",
    },
    {
        "slug": "korean-lash-lift-transformare-completa",
        "cat": "korean-lash",
        "title": "Înainte și după laminare gene Korean",
        "sub": "Privire deschisă și luminoasă timp de până la 7 săptămâni",
    },
    {
        "slug": "sprancene-detaliu-macro-before-after",
        "cat": "laminare",
        "title": "Detaliu apropiat înainte și după stilizare",
        "sub": "Contur curat și fire așezate natural",
    },
    {
        "slug": "tonare-mecanica-si-chimica-sprancene",
        "cat": "tonare",
        "title": "Deschidere mecanică și chimică sprâncene",
        "sub": "Îmblânzirea sprâncenelor prea închise față de păr",
    },
    {
        "slug": "deschidere-ton-vopsire-sprancene",
        "cat": "tonare",
        "title": "Deschidere de ton și revopsire caldă",
        "sub": "Expresie mai blândă și luminoasă a chipului",
    },
    {
        "slug": "tonare-chimica-rezultat-natural",
        "cat": "tonare",
        "title": "Tonare sprâncene în armonie cu șatenul deschis",
        "sub": "Tranziție fină fără contrast dur pe piele",
    },
    {
        "slug": "tonare-asimetrie-sprancene-before-after",
        "cat": "tonare",
        "title": "Corecție de simetrie prin tonare și vopsire",
        "sub": "Echilibrarea arcului și a intensității de culoare",
    },
    {
        "slug": "vopsire-sprancene-dyed-brows",
        "cat": "tonare",
        "title": "Vopsire sprâncene adaptată tenului deschis",
        "sub": "Definire delicată pe păr blond",
    },
    {
        "slug": "stilizare-sprancene-blonda-before-after",
        "cat": "laminare",
        "title": "Stilizare și nuanțare sprâncene blonde",
        "sub": "Volum vizual fără încărcarea pielii",
    },
    {
        "slug": "simetrie-sprancene-stilizare-pitesti",
        "cat": "laminare",
        "title": "Arhitectură și simetrie pe fizionomie",
        "sub": "Corectarea liniei inferioare și păstrarea grosimii naturale",
    },
    {
        "slug": "definire-sprancene-bruneta-pitesti",
        "cat": "laminare",
        "title": "Stilizare sprâncene dese pe păr brunet",
        "sub": "Curățare precisă și ordine în fire",
    },
    {
        "slug": "arhitectura-sprancene-naturale-1",
        "cat": "laminare",
        "title": "Înainte și după pensat și stilizare naturală",
        "sub": "Păstrarea volumului și deschiderea privirii",
    },
    {
        "slug": "arhitectura-sprancene-naturale-2",
        "cat": "laminare",
        "title": "Corecție blândă pentru sprâncene cu goluri",
        "sub": "Construcție treptată a formei",
    },
    {
        "slug": "stilizare-sprancene-luminozitate-chip",
        "cat": "laminare",
        "title": "Stilizare adaptată trăsăturilor feței",
        "sub": "Echilibru natural între ambele sprâncene",
    },
    {
        "slug": "armonizare-sprancene-satena-before-after",
        "cat": "tonare",
        "title": "Armonizare sprâncene cu șuvițele calde",
        "sub": "Ton neutru spre cald ales prin colorimetrie",
    },
    {
        "slug": "corectie-forma-sprancene-pitesti",
        "cat": "laminare",
        "title": "Definire curată și simetrie sprâncene",
        "sub": "Rezultat natural lucrat în atelierul din Pitești",
    },
    {
        "slug": "stilizare-sprancene-gene-ochi-albastri",
        "cat": "korean-lash",
        "title": "Armonie sprâncene și gene curbate natural",
        "sub": "Contur curat care pune ochii în evidență",
    },
    {
        "slug": "curs-individual-demonstratie-adela",
        "cat": "atelier",
        "title": "Demonstrație live la cursul individual 1-la-1",
        "sub": "Adela explică fiecare pas direct pe model real",
    },
    {
        "slug": "curs-individual-practica-cursanta-model",
        "cat": "atelier",
        "title": "Practică asistată 1-la-1 pe model real",
        "sub": "Toată atenția trainerului pe o singură cursantă",
    },
    {
        "slug": "suport-curs-laminare-sprancene-adela",
        "cat": "atelier",
        "title": "Suportul de curs tipărit pentru cursante",
        "sub": "Manual structurat pentru laminarea și stilizarea sprâncenelor",
    },
    {
        "slug": "procedura-arhitectura-pasta-sprancene",
        "cat": "atelier",
        "title": "Marcarea arhitecturii cu pastă profesională",
        "sub": "Verificarea simetriei înainte de aplicarea vopselei",
    },
    {
        "slug": "consultatie-atelier-sprancene-pitesti",
        "cat": "atelier",
        "title": "Analiza fizionomiei în atelierul din Pitești",
        "sub": "Strada Ana Ipătescu nr. 2, Pitești",
    },
    {
        "slug": "adela-czitron-trainer-costum-alb",
        "cat": "atelier",
        "title": "Adela Czitron, Trainer Brow Artist Pitești",
        "sub": "Peste 10 ani de experiență în domeniul beauty",
    },
    {
        "slug": "adela-czitron-pensule-trainer",
        "cat": "atelier",
        "title": "Adela Czitron, Atelierul de Sprâncene",
        "sub": "Ambasador oficial @beautyandart.ro",
    },
]

# 4 Authentic, Deep Case-Study Blog Articles written from Adela's real chat explanations & video frames
BLOG_POSTS = [
    {
        "slug": "se-tund-sprancenele-dese",
        "tag": "Stilizare",
        "title": "Se tund sprâncenele dese?",
        "meta_title": "Se tund sprâncenele dese? Tuns sau rarefiere | Adela Czitron",
        "meta_desc": "Cum deosebești un fir prea lung de o zonă prea deasă. Adela Czitron explică prin două exemple când păstrează lungimea și ce face după un tuns prea scurt.",
        "hero_img": "sprancene-detaliu-macro-before-after",
        "date": "2026-12-29",
        "read_min": "3 min",
        "excerpt": "Un fir care trece de contur când îl piepteni în sus poate acoperi un gol când îl lași la loc. Vezi cum alege Adela între tuns și rarefiere.",
        "quick_answer": "De obicei, Adela păstrează lungimea firelor. Dacă un vârf iese din contur și după ce așază sprânceana, îl poate scurta separat. Când mai multe fire se suprapun și formează o pată închisă, poate fi suficientă rarefierea în acel loc.",
        "sources": {
            "trim": "reel/DLDOFiyMx9Y/",
            "single": "reel/DL2pxxNshWF/",
            "density": "p/DRmrkbgiDk-/",
            "correction": "p/DIKI0_ssSUu/",
        },
        "sections": [
            ("De ce contează unde se așază vârful", [
                "Piaptănă firele de la începutul sprâncenei drept în sus. Câte vârfuri depășesc acum conturul? Acum treci ușor cu periuța spre tâmplă, așa cum le-ai aranja înainte să ieși din casă. Mai ies aceleași vârfuri din contur?",
                "Uită-te și la locul în care a ajuns fiecare vârf. Un fir lung poate porni dintr-o zonă deasă și se poate termina exact acolo unde începe un mic gol. Dacă tai toate firele la același nivel când sunt ridicate, golul poate deveni vizibil când le așezi la loc.",
                "În descrierea filmării, Adela explică de ce păstrează vârful fin și flexibil al firului. E partea care îl ajută să se așeze pe piele. „Eu nu zic să nu tundem niciodată”, precizează ea în filmare. Uneori scurtează câteva fire alese pe rând.",
            ]),
            ("Tuns, rarefiere sau pensat?", [
                "Tunsul scurtează firul. Dacă un singur vârf iese din contur și după pieptănare, Adela verifică dacă îl poate scurta fără să lase un spațiu vizibil.",
                "Rarefierea mecanică reduce densitatea. Adela alege câteva fire din interiorul zonei prea încărcate. Poate astfel să atenueze o umbră fără să îngusteze sprânceana de la margine.",
                "Pensatul definește conturul. Dacă îți place grosimea pe care o ai, dar te deranjează o pată la mijloc, scoaterea unui rând de fire de jos ar schimba tocmai partea pe care vrei să o păstrezi.",
            ]),
            ("Doar rarefiere, fără vopsea", [
                "În primul caz, sprâncenele erau pline, iar culoarea părea mai intensă în câteva locuri. Adela a lucrat doar la densitate. Când compari fotografiile, urmărește zonele în care se vede mai multă piele printre fire, deși conturul a rămas plin.",
            ]),
            ("După un tuns prea scurt", [
                "În al doilea caz, firele dinspre nas fuseseră scurtate prea mult și stăteau în direcții diferite. Adela a combinat rarefierea cu vopsirea pentru a contura din nou începutul sprâncenei. Aici, diferența de culoare se datorează și vopselei.",
            ]),
        ],
        "faqs": [
            ("Mi-am tuns sprâncenele prea scurt. Ce fac până la programare?",
             "Lasă firele să crească și evită să mai tai din cealaltă sprânceană ca să le egalezi. Dacă ai o fotografie de dinainte, adu-o la atelier. Adela poate vedea cum se așezau firele la lungimea lor obișnuită."),
            ("Pot să păstrez sprâncenele groase dacă le rarefiez?",
             "Da, dacă surplusul este în interiorul formei. Arată-i Adelei zona care ți se pare prea închisă și spune-i ce margine vrei să păstrezi. Dacă firele sunt deja rare acolo, Adela poate recomanda să le lași așa."),
            ("Am nevoie și de vopsea la rarefiere?",
             "Nu neapărat. Dacă îți place nuanța firelor și te deranjează doar o zonă prea deasă, poți cere o stilizare fără vopsea. Discuția despre culoare are sens dacă vrei să definești și o porțiune mai puțin vizibilă."),
        ],
    },
    {
        "slug": "fotografia-de-inspiratie-forma-sprancenelor",
        "tag": "Forma sprâncenelor",
        "title": "Ai salvat o poză cu sprâncenele pe care le vrei. Ce putem păstra din ea?",
        "meta_title": "Forma sprâncenelor după o fotografie | Adela Czitron",
        "meta_desc": "Cum folosești o fotografie la stilizarea sprâncenelor. Ce putem adapta la forma ta și de ce merită să păstrezi firele până la programare.",
        "hero_img": "arhitectura-sprancene-naturale-1",
        "date": "2026-12-29",
        "full_portrait": True,
        "read_min": "2 min",
        "excerpt": "Poate îți place doar cum începe sprânceana din poză. Dacă îmi arăți exact ce te-a făcut să salvezi imaginea, putem păstra mai mult din forma ta.",
        "quick_answer": "Arată-mi ce îți place în poză înainte să te pensezi acasă. Dacă vrei coada puțin mai ridicată, de exemplu, trebuie să văd întâi ce fire avem acolo. Odată ce le-ai scos, avem mai puține variante la programare.",
        "figures": [
            ("procedura-masurare-ata-simetrie", "Începem cu reperele de pe fața ta, cu fruntea relaxată."),
            ("simetrie-sprancene-stilizare-pitesti", "Uită-te la linia de jos și la cât din grosime s-a păstrat."),
        ],
        "sections": [
            ("Ce ai observat prima dată în poză?", [
                "Când îmi arăți o fotografie, te întreb ce ai vrea să vezi și la tine în oglindă. De multe ori răspunsul e foarte precis. Îți place că se văd firele de la începutul sprâncenei, dar coada din imagine ți se pare prea închisă.",
                "În cazul ăsta, culoarea din poză ne poate încurca. Dacă apropii telefonul, vezi că tocmai zona lăsată mai deschisă îți place. Putem porni de acolo fără să schimbăm tot conturul.",
            ]),
            ("Dacă vrei o coadă mai ridicată", [
                "Să zicem că în fotografia salvată coada e scurtă și urcă ușor. La tine, ultimele fire cresc în jos. Dacă le scurtăm din pensetă doar ca să ajungem la același unghi, s-ar putea să rămână un gol care se vede când te uiți din profil.",
                "Mai întâi pieptănăm firele și ne uităm la ambele sprâncene din față. Îți arăt până unde ar veni capătul și cât din grosime am pierde. Dacă îți place deja cum arată după ce am așezat firele, putem lăsa lungimea în pace.",
            ]),
            ("Ce fotografii merită să aduci", [
                "Păstrează și un cadru în care se vede toată fața. Într-un prim-plan e greu să îți dai seama cât de mult a ridicat persoana sprânceana când s-a fotografiat.",
                "Dacă ai o poză mai veche cu tine în care îți plăceau sprâncenele, adu-o și pe aceea. E de ajutor mai ales dacă în ultima perioadă ai tot subțiat coada și vrei să revii la forma de atunci.",
            ]),
        ],
        "faqs": [
            ("Pot veni cu două poze foarte diferite?", "Da. Arată-mi ce îți place la fiecare și ce ai evita. Poate din prima vrei doar grosimea, iar din a doua felul în care se văd firele după vopsire."),
            ("Trebuie să îmi curăț conturul înainte de programare?", "Lasă firele așa cum sunt. Unele dintre cele care par în plus ne pot ajuta să păstrăm grosimea acolo unde sprânceana se subțiază."),
            ("Pot avea exact aceeași culoare ca în fotografie?", "Lumina din cadru și ecranul telefonului schimbă felul în care vezi nuanța. Alegem intensitatea uitându-ne la firele tale și la cum te machiezi de obicei."),
        ],
    },
    {
        "slug": "cum-alegi-creionul-pentru-sprancene",
        "tag": "Machiaj acasă",
        "title": "Cum alegi creionul de sprâncene când vrei să acoperi doar un gol",
        "meta_title": "Cum alegi creionul de sprâncene și nuanța potrivită",
        "meta_desc": "Încearcă nuanța lângă fire, verifică rezultatul la lumină naturală și vezi unde merită să oprești conturul înainte să încarci sprânceana.",
        "hero_img": "definire-sprancene-bruneta-pitesti",
        "date": "2026-12-29",
        "full_portrait": True,
        "read_min": "2 min",
        "excerpt": "Când coada e mai rară, poți completa doar zona aceea. Încearcă întâi câteva linii fine și privește rezultatul de la distanță.",
        "quick_answer": "Alege o nuanță care se pierde printre fire după ce le piepteni. Dacă vezi întâi linia de creion și abia după aceea sprânceana, încearcă să apeși mai puțin înainte să cumperi altă culoare.",
        "figures": [],
        "sections": [
            ("Încearcă pe o singură sprânceană", [
                "Piaptănă firele așa cum le porți de obicei. Uită-te unde se mai vede pielea. Dacă golul e în coadă, începe acolo și lasă deocamdată partea dinspre nas așa cum e.",
                "Trasează două sau trei linii scurte în direcția firelor de lângă gol. Treci cu periuța peste ele și fă un pas în spate. Acum poți compara partea completată cu cealaltă sprânceană.",
            ]),
            ("Creionul pare prea roșcat sau prea gri?", [
                "Uită-te lângă o fereastră. Lumina caldă de la oglinda din baie te poate păcăli, mai ales dacă alegi între două nuanțe apropiate de maro.",
                "Dacă după ce ai estompat culoarea rămâne o dungă roșcată între fire, compară cu un maro mai rece. Dacă zona arată cenușie, încearcă o nuanță puțin mai caldă. Păstrează aceeași presiune când le compari.",
            ]),
            ("Când conturul se vede prea tare în poze", [
                "Imaginează-ți că ai completat coada și îți place rezultatul. Apoi tragi o linie pe toată marginea de jos ca să fie dreaptă. Dintr-odată sprânceana pare mult mai groasă, deși ai folosit același creion.",
                "Estompează doar linia de jos și păstrează ce ai desenat în gol. Dacă e suficient, data viitoare poți sări peste contur. La programare poți veni cu creionul pe care îl folosești ca să îmi arăți unde ți-e greu să potrivești cele două părți.",
            ]),
        ],
        "faqs": [
            ("Aleg creionul după culoarea părului vopsit?", "Începe cu nuanța firelor din sprânceană. Dacă ți-ai deschis părul, poți testa o aplicare mai discretă înainte să schimbi creionul."),
            ("Cum evit un început prea închis?", "Lasă partea dinspre nas pentru final. După ce completezi zonele rare, piaptănă firele de la început și vezi dacă mai ai nevoie de culoare acolo."),
            ("Creionul poate schimba direcția firelor?", "Creionul adaugă culoare pe piele. Dacă golul dispare când piepteni firele, uită-te mai întâi la cum se așază pe parcursul zilei."),
        ],
    },
    {
        "slug": "deschidere-chimica-tonare-sprancene-vs-decolorare",
        "tag": "Colorimetrie & Tonare",
        "title": "Tonarea sprâncenelor prea închise: diferența dintre deschiderea chimică blândă și decolorare",
        "meta_title": "Tonare Sprâncene vs Decolorare | Adela Czitron Pitești",
        "meta_desc": "Cum funcționează deschiderea chimică (tonarea sprâncenelor) fără decolorare agresivă, când îmblânzește trăsăturile și cum păstrăm firul sănătos.",
        "hero_img": "tonare-mecanica-si-chimica-sprancene",
        "date": "2026-12-27",
        "read_min": "5 min",
        "excerpt": "Când sprâncenele sunt mult mai închise decât părul din cap, fața pare mai aspră. Vezi cum facem în atelier o tonare controlată, nu o decolorare agresivă, ca să armonizăm culoarea fără să uscăm firul.",
        "quick_answer": "Tonarea sprâncenelor (deschiderea chimică blândă) deschide controlat pigmentul natural al firului cu 1 sau 2 tonuri, fără să îl golească total cum face pudra decolorantă clasică. Procedura îmblânzește expresia feței și apropie sprâncenele de culoarea părului vopsit blond, șaten cald sau arămiu.",
        "figures": [
            ("produse-profesionale-tonare-zola", "Soluții profesionale dedicate pentru deschidere controlată a tonului pe firul de sprânceană."),
            ("procedura-arhitectura-pasta-sprancene", "Construirea conturului în pastă după echilibrarea tonului, înainte de nuanțarea finală."),
            ("deschidere-ton-vopsire-sprancene", "Rezultat real din atelier: îmblânzirea contrastului dur și armonizarea cu tenul și părul."),
            ("tonare-chimica-rezultat-natural", "Înainte și după tonare chimică urmată de nuanțare caldă."),
        ],
        "sections": [
            (
                "De ce sprâncenele prea negre înăspresc trăsăturile când îți deschizi părul",
                [
                    "Multe cliente ajung în atelier după ce și-au vopsit părul șaten deschis, șuvițe balayage sau blond, dar au rămas cu sprâncenele lor naturale foarte închise și reci. Chiar dacă forma este pensată curat, contrastul mare dintre părul deschis și sprânceana aproape neagră trage toată atenția pe zona frunții și face privirea mai dură.",
                    "Aici depinde mult de structura firului și de câtă diferență există între rădăcina părului și sprâncene. Dacă încerci doar să pui o vopsea maro deschis peste un fir negru natural, nu se întâmplă nimic vizibil pe fir, cel mult se pătează pielea dedesubt pentru două zile și sprânceana pare și mai încărcată.",
                ],
            ),
            (
                "Diferența reală dintre tonare (deschidere chimică) și decolorare",
                [
                    "Când spui deschidere chimică la sprâncene, multe fete se sperie pentru că se gândesc la pudra decolorantă de coafor care lasă firul galben, poros și aspru. În realitate, în atelier nu facem o decolorare agresivă până la blond alb, ci o tonare controlată cu emulsii dedicate exclusiv sprâncenelor.",
                    "Scopul tonării este să coboare intensitatea firului cu unul sau două tonuri, exact cât să dispară acel negru greu sau cenușiu închis. Supraveghem vizual reacția la fiecare minut, oprim procesul la subtonul potrivit și apoi venim, acolo unde este nevoie, cu o nuanțare ton pe ton care așază culoarea finală în armonie cu părul din cap.",
                    "Dacă sprânceana pare mai închisă doar în zonele în care firele se suprapun, pot folosi rarefierea mecanică. Uneori o combin cu tonarea, în funcție de densitatea și culoarea firelor.",
                ],
            ),
            (
                "Când nu recomandăm procedura în aceeași ședință",
                [
                    "Nu orice sprânceană trebuie deschisă chimic pe loc. Dacă firul a fost recent laminat la alt salon cu timpi prea mari sau este deja uscat și casant, mai bine lucrăm întâi pe hidratare și arhitectură din pensat. Sănătatea firului rămâne mereu pe primul loc, pentru că o culoare frumoasă stă bine doar pe un fir elastic și lucios.",
                    "Dacă ești specialistă în sprâncene și simți că încă eviți clientele cu sprâncene foarte închise de teamă să nu iasă portocalii sau prea deschise, acesta este unul dintre modulele pe care le lucrăm practic la cursul individual 1-la-1 în Pitești. Testăm timpii, citim subtonul și lucrezi direct pe model real cu mine lângă tine.",
                ],
            ),
        ],
        "faqs": [
            (
                "Tonarea sprâncenelor lasă firul portocaliu sau galben?",
                "Nu, atunci când este lucrată cu produse dedicate sprâncenelor și oprită la momentul corect, urmată de neutralizare și vopsire în subtonul potrivit părului tău.",
            ),
            (
                "Cât timp se menține rezultatul după tonare și vopsire?",
                "Pe firul de sprânceană, nuanța mai deschisă se menține aproximativ 4 până la 6 săptămâni, pe măsură ce firele naturale se regenerează treptat, fără o linie bruscă de creștere.",
            ),
            (
                "Pot învăța doar partea de colorimetrie și tonare la un curs individual?",
                "Da. Dacă ai deja bază în pensat și stilizare, poți alege un curs individual 1-la-1 de perfecționare în Pitești axat strict pe colorimetrie, deschidere chimică și formule de vopsire.",
            ),
        ],
    },
    {
        "slug": "laminare-gene-coreeana-korean-lash-lift-ghid",
        "tag": "Korean Lash Lift",
        "title": "Laminarea coreeană de gene (Korean Lash Lift): de ce ridică de la bază și genele mici, drepte sau țepoase",
        "meta_title": "Laminare Gene Korean Lash Lift | Ghid Adela Czitron",
        "meta_desc": "Diferența dintre Korean Lash Lift și laminarea clasică: curbură de la bază, efect până la 7 săptămâni și rezultate pe gene scurte sau drepte.",
        "hero_img": "korean-lash-lift-macro-curbura-radacina",
        "date": "2026-12-27",
        "read_min": "5 min",
        "excerpt": "Ai gene mici, drepte sau crescute în jos pe care bigudiurile clasice abia le ondulează la vârf? Vezi de ce tehnica Korean Lash Lift oferă ridicare de la rădăcină și rezistă până la 7 săptămâni.",
        "quick_answer": "Laminarea coreeană de gene (Korean Lash Lift) ridică firul chiar de la baza pleoapei folosind soluții blânde pe bază de cisteamină și protecții din silicon adaptate anatomiei ochiului. Rezultatul durează până la 7 săptămâni și funcționează excelent inclusiv pe genele mici, drepte sau țepoase.",
        "figures": [
            ("korean-lash-lift-inainte-profil", "Înainte de procedură: gene naturale drepte, orientate ușor în jos, care ascund lungimea reală."),
            ("korean-lash-lift-dupa-profil", "După Korean Lash Lift: curbură pornită chiar de la baza genelor și alungire vizibilă."),
            ("bigudiuri-silicon-korean-lash-lift", "Bigudiuri anatomice din silicon moale alese în funcție de lungimea genelor și forma pleoapei."),
            ("korean-lash-lift-dupa-ochi-caprui", "Separare curată fir cu fir și luciu sănătos, fără încărcare."),
        ],
        "sections": [
            (
                "De ce laminarea clasică nu prinde mereu pe genele scurte sau țepoase",
                [
                    "Multe cliente îmi spun că au mai încercat o dată laminare de gene și fie nu s-a văzut aproape nimic, fie vârfurile s-au întors prea tare spre pleoapă după două săptămâni. De cele mai multe ori, cauza este alegerea unui bigudiu clasic prea rotund și aplicarea soluției prea sus pe lungimea firului, fără control la rădăcină.",
                    "Genele mici, drepte sau țepoase au un fir mai rigid care crește orizontal ori chiar în jos, peste linia ochiului. Dacă nu lucrezi precis baza firului, geana rămâne căzută la rădăcină și doar vârful capătă o mică buclă care nu deschide privirea.",
                ],
            ),
            (
                "Ce aduce diferit tehnica Korean Lash Lift",
                [
                    "În tehnica coreeană de laminare a genelor, diferența majoră vine din două locuri: geometria suportului din silicon și formula mai blândă a soluțiilor de modelare, care permite lucrul în siguranță aproape de baza genelor fără să ardă vârfurile subțiri.",
                    "Astfel, geana pleacă în sus direct de la rădăcină, ceea ce face ca toată lungimea ta naturală să devină vizibilă din față. Nu adăugăm fire false și nu îngreunăm pleoapa, doar punem în valoare fiecare milimetru din genele tale naturale și le vopsim intens ca să arate definite și fără rimel.",
                ],
            ),
            (
                "Cât ține efectul și cum îți îngrijești genele acasă",
                [
                    "Efectul de ridicare și curbură durează până la 7 săptămâni, în ritmul natural de regenerare a genelor. Singura regulă strictă este în primele 24 de ore după ședință: eviți apa fierbinte, aburul, sauna și demachiantele uleioase, ca legăturile noi din fir să se stabilizeze complet.",
                    "După prima zi, îți poți spăla fața normal, poți folosi mascara dacă mergi la un eveniment și nu ai restricții la dormitul pe o parte, așa cum se întâmplă des la extensiile fir cu fir.",
                ],
            ),
        ],
        "faqs": [
            (
                "Cât durează efectul unei laminări coreene de gene?",
                "Curbura obținută prin tehnica Korean Lash Lift se menține până la 7 săptămâni, coborând treptat și uniform pe măsură ce genele naturale se înlocuiesc.",
            ),
            (
                "Merge Korean Lash Lift dacă am genele foarte scurte și drepte?",
                "Depinde de lungimea și starea genelor. La programare vedem cât de mult se poate ridica firul și ce curbură i se potrivește.",
            ),
            (
                "Pot purta rimel după laminarea genelor?",
                "În atelier recomand să lași primele 24 de ore fără rimel. Apoi poți folosi unul pe bază de apă, dacă indicațiile primite la ședință permit asta.",
            ),
        ],
    },
    {
        "slug": "corectarea-asimetriei-sprancenelor-tonare-vopsire",
        "tag": "Arhitectură & Simetrie",
        "title": "Cum corectăm asimetria sprâncenelor prin măsurare, tonare și vopsire în ton cu părul",
        "meta_title": "Corectarea Asimetriei Sprâncenelor | Adela Czitron Pitești",
        "meta_desc": "Studiu de caz din atelierul din Pitești: cum echilibrăm două sprâncene asimetrice fără subțiere, prin măsurare pe fizionomie, tonare și vopsire.",
        "hero_img": "tonare-asimetrie-sprancene-before-after",
        "date": "2026-12-27",
        "read_min": "4 min",
        "excerpt": "Aproape niciun chip nu are două sprâncene identice din natură. Iată cum corectăm diferențele de înălțime și densitate fără să pensăm excesiv din sprânceana mai plină.",
        "quick_answer": "Asimetria sprâncenelor se corectează durabil fără subțiere excesivă: echilibrăm întâi greutatea de culoare prin tonare, construim reperele cu ață și pastă pe musculatura feței în repaus și cu ochii deschiși, apoi completăm optic zonele mai rare prin vopsire precisă.",
        "figures": [
            ("tonare-vopsire-sprancene-inainte", "Înainte: diferență vizibilă de înălțime a arcului și nuanță prea rece și închisă față de șuvițele părului."),
            ("procedura-masurare-ata-simetrie", "Verificarea axelor de simetrie cu ața de arhitectură și clienta ridicată în poziție naturală."),
            ("tonare-vopsire-sprancene-dupa", "După: simetrie optică echilibrată și ton cald armonizat cu părul."),
            ("simetrie-sprancene-stilizare-pitesti", "Alt caz din atelier: alinierea bazei sprâncenelor fără pierderea grosimii."),
        ],
        "sections": [
            (
                "Ce faci dacă ai pensat prea subțire acasă",
                [
                    "Dacă ai luat prea mult dintr-o parte, oprește-te înainte să o subțiezi și pe cealaltă. Fă o fotografie din față, cu fruntea relaxată. Până vii la programare, lasă firele să crească și păstrează poza ca să îmi arăți de unde ai pornit.",
                    "În atelier măsurăm cu fața în poziție naturală. Îți arăt ce fire merită păstrate și unde putem lucra doar cu nuanța. Pentru firele izolate pot folosi penseta. În zonele mai mari discutăm dacă are rost să folosim ață sau ceară. Când vrem să recuperăm grosimea, uneori cea mai bună alegere e să lăsăm zona aceea în pace.",
                ],
            ),
            (
                "De ce culoarea contează la fel de mult ca pensatul în simetrie",
                [
                    "De multe ori, două sprâncene par asimetrice nu doar din cauza formei, ci fiindcă una are fire mai dese și mai întunecate în centru, iar cealaltă este mai rară spre coadă. Ochiul uman citește zona mai închisă ca fiind mai grea și mai coborâtă.",
                    "În cazul din imaginile de mai sus, am făcut întâi o tonare ca să aducem ambele sprâncene într-o bază luminoasă apropiată de părul clientei, apoi am folosit vopseaua în straturi diferite: mai aerisit pe zona deasă și puțin mai susținut acolo unde lipsea conturul pe linia inferioară.",
                ],
            ),
            (
                "Cum păstrezi forma între două programări",
                [
                    "Când pleci din salon cu arhitectura așezată corect, timp de 3 sau 4 săptămâni nu mai ai nevoie să intri cu penseta în linia principală a sprâncenei. Poți curăța cel mult firele izolate apărute mult sub pleoapă, iar forma se păstrează curată și chiar se îndreaptă de la o lună la alta acolo unde lăsăm golurile vechi să se regenereze.",
                ],
            ),
        ],
        "faqs": [
            (
                "Am pensat prea subțire acasă. Ce fac până ajung la programare?",
                "Păstrează firele care mai cresc în goluri și evită să mai muți conturul. Dacă te deranjează diferența, poți completa discret cu creionul până vedem împreună forma.",
            ),
            (
                "Cât durează o ședință completă de arhitectură, tonare și vopsire?",
                "În funcție de densitatea firului și de pașii necesari, ședința durează în jur de 45 până la 60 de minute.",
            ),
            (
                "Unde are loc consultația și procedura în Pitești?",
                "Te aștept în Atelierul de Sprâncene Adela Czitron, pe Strada Ana Ipătescu nr. 2, bl. 2, sc. A, ap. 1, în Pitești, cu programare în prealabil.",
            ),
        ],
    },
    {
        "slug": "cum-alegi-cursul-de-stilizare-si-laminare-sprancene-1-la-1",
        "tag": "Academie & Cursuri 1-la-1",
        "title": "Curs individual 1-la-1 vs curs de grup la sprâncene și laminare: cum scapi de emoția primei cliente",
        "meta_title": "Curs Individual 1-la-1 Sprâncene & Laminare Pitești | Ghid",
        "meta_desc": "Cum alegi între cursul de bază pentru stilizarea sprâncenelor și cursurile de laminare din Pitești. Vezi cum se desfășoară practica individuală.",
        "hero_img": "curs-individual-demonstratie-adela",
        "date": "2026-12-27",
        "read_min": "5 min",
        "excerpt": "Ai prima clientă în față, știi teoria și totuși te întrebi: oare fac bine? Vezi cum decurge un curs fizic individual 1-la-1 în atelierul din Pitești și cum alegi între cursul de bază și perfecționare.",
        "quick_answer": "La un curs fizic individual 1-la-1 toată atenția trainerului rămâne pe o singură cursantă: primești suport de curs tipărit, urmărești demonstrația explicată pas cu pas, apoi lucrezi singură pe model real cu trainerul lângă tine ca să înțelegi de ce alegi fiecare formă, timp de acțiune și formulă.",
        "figures": [
            ("suport-curs-laminare-sprancene-adela", "Suportul de curs tipărit cu schemele și pașii pe care îi păstrezi și după terminarea cursului."),
            ("curs-individual-explicatii-tehnica", "Analiza fizionomiei modelului și explicația logicii din spatele fiecărei decizii."),
            ("curs-individual-practica-cursanta-model", "Practică reală pe model: lucrezi cu mâna ta, iar corecțiile fine se fac pe loc, calm și clar."),
            ("procedura-laminare-pieptanare-fire", "Direcționarea corectă a firelor în timpul cursului individual de laminare sprâncene."),
        ],
        "sections": [
            (
                "Momentul în care rămâi singură cu prima clientă în scaun",
                [
                    "Orice specialistă își amintește primele trei cliente după terminarea unui curs. Ai suportul pe masă, ai produsele cumpărate, știi ordinea pașilor, dar când vezi două sprâncene reale cu vârtejuri, goluri sau fire groase, apare întrebarea firească: oare așez bine linia aici, oare mai las soluția un minut sau o șterg acum?",
                    "La un curs de grup cu șase sau opt fete în sală, trainerul trece două minute pe la masa ta, îți corectează rapid un punct și merge mai departe. Rămâi cu o sprânceană reușită în poză, dar fără să fi apucat să înțelegi singură de ce a fost nevoie de acea ajustare.",
                ],
            ),
            (
                "De ce lucrez exclusiv cursuri individuale 1-la-1 în Pitești",
                [
                    "După peste 10 ani de lucru în domeniul beauty și în arta sprâncenelor, am ales să țin cursurile fizice doar individual, 1-la-1. Pentru mine un curs bun nu înseamnă doar să îți arăt o tehnică pe care să o copiezi mecanic, ci să înțelegi de ce folosim un anumit produs și cum adaptăm forma pentru fiecare fizionomie.",
                    "Începem cu logica arhitecturii și suportul de curs tipărit, apoi îți arăt eu pe model cum citesc firul, cum măsor și cum așez direcția. Imediat după aceea lucrezi tu, cu mâna ta, iar eu sunt lângă tine la fiecare etapă. Putem opri, întreba și relua orice detaliu fără grabă și fără presiunea altor cursante în jur.",
                ],
            ),
            (
                "Curs de bază sau perfecționare pe o singură temă",
                [
                    "La cursul de bază începem cu igiena și organizarea postului de lucru. Pe model înveți cum alegi forma și cum pensezi. Îți arăt unde poți folosi rarefierea mecanică și unde e mai bine să păstrezi firele. În a doua zi exersăm alegerea culorii și corecția formei prin vopsire. Pentru laminarea sprâncenelor și a genelor poți alege cursuri separate sau pachetul de două zile.",
                    "Dacă lucrezi deja în salon dar simți că o anumită procedură îți dă bătăi de cap, nu are rost să plătești și să repeți teoria pe care o știi deja. Îți alegi exact tema pe care vrei să o aprofundezi, fie că este laminarea sprâncenelor, laminarea coreeană a genelor, aplicarea hennei sau colorimetria și tonarea sprâncenelor închise, și lucrăm intens doar pe ea. În plus, ca ambasador oficial @beautyandart.ro, îți arăt exact produsele cu care lucrez zi de zi în atelier și ai 10% reducere cu codul ADELA10 atunci când îți formezi trusa.",
                ],
            ),
        ],
        "faqs": [
            (
                "Trebuie să am experiență anterioară în beauty ca să vin la cursul de bază?",
                "Nu. Cursul individual de bază este gândit special pentru începătoare și luăm totul de la zero, în ritmul tău, cu explicații clare și practică pe model real.",
            ),
            (
                "Primesc suport de curs și recomandări pentru trusa de produse?",
                "Da, primești suportul de curs tipărit realizat de Adela Czitron, lista clară cu produsele care chiar merită cumpărate la început și codul ADELA10 cu 10% reducere pe beautyandart.ro.",
            ),
            (
                "Cum stabilesc perioada pentru un curs individual 1-la-1 în Pitești?",
                "Fiind curs 1-la-1, stabilim zilele de comun acord direct pe WhatsApp sau telefonic la 0785 697 475, în funcție de programul tău și de disponibilitatea în atelier.",
            ),
        ],
    },
    {
        "slug": "vopsit-sprancene-clasic-vs-henna-brows-cum-alegi",
        "tag": "Vopsire & Henna Brows",
        "title": "Henna sau vopsea chimică pentru sprâncene? Cum aleg în funcție de fir și piele",
        "meta_title": "Henna sau vopsea chimică pentru sprâncene? | Adela Czitron",
        "meta_desc": "Cum aleg între henna și vopsea chimică în funcție de fir și piele, cum acopăr golurile fir cu fir și cum obțin un efect natural sau grafic.",
        "hero_img": "procedura-laminare-pieptanare-fire",
        "date": "2026-12-27",
        "read_min": "2 min",
        "excerpt": "Poți avea sprâncene naturale și cu henna? Da. Îți arăt cum aleg produsul după fir și piele și cum schimb efectul prin felul în care aplic culoarea.",
        "quick_answer": "Atât cu henna, cât și cu vopsea chimică pot obține un rezultat natural sau grafic. Aleg produsul în funcție de nevoile firului și ale pielii. Tehnica de aplicare dă aspectul final, iar pentru goluri folosesc vopsirea fir cu fir.",
        "figures": [
            ("stilizare-sprancene-blonda-before-after", "Vopsire delicată pe păr blond: definire pe fir fără întunecarea exagerată a pielii."),
            ("definire-sprancene-bruneta-pitesti", "Sprâncene dese unde ordinea din pensat și nuanțarea ușoară păstrează naturalețea."),
            ("arhitectura-sprancene-naturale-2", "Definirea zonelor mai rare, cu păstrarea conturului natural."),
            ("stilizare-sprancene-luminozitate-chip", "Echilibru de ton ales în funcție de luminozitatea tenului și culoarea ochilor."),
        ],
        "sections": [
            (
                "Cum aleg între henna și vopsea chimică",
                [
                    "Dacă îmi spui că vrei sprâncene naturale, încep prin a te întreba ce înseamnă asta pentru tine. Poate îți place culoarea pe care o ai și vrei doar să se observe mai puțin un gol. Sau poate vrei să păstrezi începutul sprâncenei foarte discret, dar să se vadă mai bine coada.",
                    "Mă uit apoi la grosimea și densitatea firelor și la pielea de sub ele. Așa aleg dacă lucrez cu henna sau cu vopsea chimică. Nu trebuie să alegi produsul înainte de programare.",
                ],
            ),
            (
                "Cum obțin un efect natural sau grafic",
                [
                    "Pentru un efect natural, las începutul sprâncenei mai aerisit și urmăresc felul în care se așază firele. Dacă îți place un efect grafic, lucrez conturul mai precis. Pot face ambele lucruri cu oricare dintre cele două produse.",
                    "Uită-te, de exemplu, la linia de jos a sprâncenei. Unele cliente vor o linie bine definită, altele preferă să se vadă fiecare fir în parte. Aici contează cum aplic culoarea.",
                ],
            ),
            (
                "Cum acopăr golurile prin vopsire fir cu fir",
                [
                    "Când ai un gol în arcadă, mă uit la direcția firelor din jurul lui. Aplic acolo culoarea în linii fine, fir cu fir. Pot astfel să completez porțiunea rară fără să închid la culoare și zonele care sunt deja dese.",
                ],
            ),
        ],
        "faqs": [
            (
                "Cât durează stilizarea cu vopsire în atelier?",
                "Rezervă 60 de minute pentru stilizare și vopsire, indiferent dacă alegem henna sau vopsea chimică.",
            ),
            (
                "Cât ține culoarea pe piele față de cât ține pe fir?",
                "Pe piele, atât henna cât și vopseaua hibridă rămân vizibile între 4 și 10 zile în funcție de tipul de ten și de demachiere, în timp ce pe firul de păr nuanța rezistă 3 până la 5 săptămâni.",
            ),
            (
                "Se predă diferența dintre henna și vopsea și la cursurile individuale?",
                "Da. La cursul de bază lucrăm cu vopsele chimice. La masterclassul de perfecționare putem compara henna cu vopseaua chimică și alegem formula în funcție de piele și subton.",
            ),
        ],
    },
    {
        "slug": "ingrijire-dupa-laminare-sprancene-cat-tine-efectul",
        "tag": "Ghid Îngrijire Acasă",
        "title": "Îngrijirea sprâncenelor după laminare: ce faci în primele 24 de ore și cum păstrezi firul sănătos 6 săptămâni",
        "meta_title": "Îngrijire După Laminare Sprâncene: Reguli 24h | Adela Czitron",
        "meta_desc": "Regulile simple de îngrijire acasă după laminarea sprâncenelor: ce eviți în primele 24 de ore, cum piepteni firul dimineața și când se repetă procedura.",
        "hero_img": "laminare-sprancene-dupa-blonda",
        "date": "2026-12-27",
        "read_min": "4 min",
        "excerpt": "Jumătate din frumusețea unei laminări ține de cum este lucrată în atelier, iar cealaltă jumătate de două gesturi mărunte acasă care îți iau 20 de secunde pe zi.",
        "quick_answer": "În primele 24 de ore după laminarea sprâncenelor evită apa, aburul, transpirația intensă, sauna și produsele uleioase pe zona arcadei. După 24 de ore, piaptănă ușor firele dimineața cu periuța curată și aplică seara un ser hidratant ca firul să rămână elastic. Lasă cel puțin 8 săptămâni între două laminări.",
        "figures": [
            ("laminare-sprancene-inainte-blonda", "Înainte de laminare: fire naturale fără o direcție unitară."),
            ("procedura-laminare-pieptanare-fire", "Așezarea firelor în unghi natural în timpul procedurii din atelier."),
            ("laminare-sprancene-dupa-blonda", "După laminare și nuanțare: volum ordonat și luciu natural pe fir."),
            ("sprancene-detaliu-macro-before-after", "Detaliu apropiat: fir suplu, neîncărcat și contur curat."),
        ],
        "sections": [
            (
                "Primele 24 de ore: de ce contează să nu uzi sprâncenele",
                [
                    "Imediat după ședința de laminare, legăturile din interiorul firului încă se stabilizează în noua direcție. Dacă intri sub dușul fierbinte, mergi la sală sau dormi cu fața apăsată în pernă în prima noapte, firele se pot îndoi strâmb și pot rămâne așa.",
                    "În această primă zi ocolește zona sprâncenelor când îți cureți tenul, nu aplica fond de ten ori creme grase peste ele și nu folosi gel fixator. Din a doua zi îți poți spăla fața absolut normal.",
                ],
            ),
            (
                "Mitul că sprâncenele laminate stau singure fără periuță",
                [
                    "O concepție greșită pe care o aud des este că după laminare sprâncenele rămân înghețate într-o singură poziție ca și cum ar fi date cu lipici. Din fericire, nu este așa. Laminarea face firul ascultător și moale, astfel încât după ce te speli pe față dimineața îți ia cinci secunde să treci cu periuța prin ele și rămân așezate toată ziua exact cum le-ai pieptănat.",
                    "Seara, după demachiere, un strop de ser nutritiv sau ulei ușor de regenerare aplicat pe vârfurile firelor păstrează cuticula netedă și previne uscarea pe măsură ce trec săptămânile.",
                ],
            ),
            (
                "Când revii în atelier pentru întreținere și când refacem laminarea",
                [
                    "În atelier repet laminarea sprâncenelor după cel puțin 8 săptămâni, ca firele să aibă timp să se regenereze. După 3 sau 4 săptămâni poți reveni pentru pensat, hidratare și reîmprospătarea culorii.",
                ],
            ),
        ],
        "faqs": [
            (
                "Ce fac dacă am udat din greșeală sprâncenele în primele ore după laminare?",
                "Tamponează ușor apa cu un șervețel curat fără să freci și piaptănă imediat firele cu periuța primită în direcția așezată în salon, ca să se usuce drept.",
            ),
            (
                "Mai am nevoie de gel de sprâncene după laminare?",
                "De cele mai multe ori nu, simpla pieptănare după spălarea feței este suficientă. Dacă mergi la un eveniment lung și vrei fixare suplimentară, poți folosi după 48 de ore un gel transparent hidratant fără alcool.",
            ),
            (
                "Pot face exfoliere sau acizi (retinol, AHA/BHA) în zona sprâncenelor?",
                "Evită aplicarea acizilor exfolianți și a retinolului cu 5 zile înainte și cel puțin 5 zile după laminare în zona arcadei, deoarece pielea devine mai sensibilă.",
            ),
        ],
    },
]


# Individual courses taught in Pitești. Prices cover the entire selected course.
COURSES = [
    {
        "id": "curs-baza",
        "name": "Stilizarea sprâncenelor de la A la Z",
        "label": "Încep de la zero cu stilizarea sprâncenelor",
        "type": "Curs de bază • Format hibrid",
        "price": 1750,
        "duration": "2 zile",
        "hours": "10:00 - 18:30",
        "summary": "Primești suportul tipărit cu două săptămâni înainte, ca să te familiarizezi cu termenii. În atelier lucrezi pe câte două modele în fiecare zi.",
        "topics": [
            ("Ziua 1. Forma și stilizarea", [
                "Studiem structura, anatomia, chimia și porozitatea firului de păr. Înveți să observi de ce are nevoie fiecare tip de fir.",
                "Măsurăm sprâncenele și trasăm forma în funcție de trăsăturile feței (mapping).",
                "Îți arăt cum fac rarefierea mecanică și cum lucrez cu ceară, pensetă și ață.",
                "După demonstrație, exersezi pe o fișă de desen (face chart), apoi stilizezi sprâncenele pe două modele.",
            ]),
            ("Ziua 2. Vopsirea și corecția formei", [
                "Comparăm vopsele chimice de la două sau trei mărci. Alegi textura și formula în funcție de rezultatul dorit.",
                "Pregătești pielea și trasezi conturul cu pastă sau creion. Îți arăt tehnici de aplicare, cum obții o linie grafică și cum corectezi forma prin vopsire.",
                "Urmărești demonstrația, lucrezi pe două modele și înveți cum să explici clientei îngrijirea de acasă.",
            ]),
            ("Ce primești", [
                "Asigur toate materialele de lucru. La final primești o diplomă de participare și poți pune întrebări în grupul de WhatsApp al cursantelor.",
            ]),
        ],
    },
    {
        "id": "curs-laminare-sprancene",
        "name": "Laminarea sprâncenelor",
        "label": "Vreau să învăț laminarea sprâncenelor",
        "type": "Curs individual",
        "price": 950,
        "duration": "1 zi",
        "hours": "10:00 - 18:00",
        "summary": "Înveți când se potrivește laminarea, cum alegi produsele după fir și cum vopsești sprâncenele fără să le închizi prea mult.",
        "topics": [
            ("Teorie, demonstrație și practică", [
                "Analizăm firul și discutăm cui i se potrivește procedura. Îți explic chimia produselor și cum le alegi în funcție de fir și de felul în care lucrezi.",
                "Îți arăt unde apar greșelile la laminare. Exersezi așezarea firelor și vopsirea, cu atenție la intensitatea culorii.",
                "Înveți ce recomandări de îngrijire să îi dai clientei pentru acasă.",
            ]),
        ],
    },
    {
        "id": "curs-laminare-gene",
        "name": "Laminarea genelor (Korean Lash Lift)",
        "label": "Vreau să învăț laminarea coreeană a genelor",
        "type": "Curs individual",
        "price": 950,
        "duration": "1 zi",
        "hours": "10:00 - 18:00",
        "summary": "Înveți să alegi produsele pentru genele clientei, urmărești demonstrația și exersezi tehnica de laminare coreeană și vopsirea genelor.",
        "topics": [
            ("Teorie, demonstrație și practică", [
                "Discutăm cui i se potrivește Korean Lash Lift. Studiem chimia produselor și alegem formula în funcție de fir și de modul tău de lucru.",
                "Îți arăt cum să recunoști și să eviți greșelile frecvente. Exersezi laminarea și vopsirea genelor în cadrul aceleiași proceduri.",
                "Înveți cum să îi explici clientei îngrijirea genelor acasă.",
            ]),
        ],
    },
    {
        "id": "curs-laminare",
        "name": "Laminarea sprâncenelor și a genelor",
        "label": "Vreau ambele cursuri de laminare",
        "type": "Pachet individual • Două cursuri",
        "price": 1750,
        "duration": "2 zile",
        "hours": "10:00 - 18:00",
        "summary": "Ai o zi pentru sprâncene și o zi pentru Korean Lash Lift. Cele două cursuri luate separat costă 1.900 lei. Cu pachetul economisești 150 lei.",
        "topics": [
            ("Laminarea sprâncenelor", [
                "Parcurgem programa completă pentru sprâncene, de la alegerea produselor și așezarea firelor până la vopsire și îngrijirea de acasă.",
            ]),
            ("Laminarea genelor", [
                "Parcurgem programa completă de Korean Lash Lift. Urmărești demonstrația, exersezi și înveți să eviți greșelile de laminare și vopsire.",
            ]),
        ],
    },
]
