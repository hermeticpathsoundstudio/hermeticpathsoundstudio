# -*- coding: utf-8 -*-
"""Katalog – Arbeiten von Daniel Bovolon und Aaron Giaier.

Jeder Eintrag steht hier einmal, mit Texten in DE / IT / EN.
Felder:
  slug      kurzer Name (Kleinbuchstaben, Bindestriche); auch Name des Bildes
  who       "daniel", "aaron" oder beide: ["daniel", "aaron"]
  cat       "film" (Film und Serie), "music" (Musik und Aufnahme), "art" (Klangkunst)
  year      Jahr als Text ("2025", "2025–2026"); sort = Zahl für die Reihenfolge
  title     Titel
  kind      Art des Projekts                       T(de, it, en)
  role      was wir gemacht haben (kurz)           T(de, it, en)
  director  Regie (Name)
  prod      Produktion / Vertrieb (Name)
  place     Ort                                    T(de, it, en) oder Text
  desc      kurze Beschreibung                     T(de, it, en)
  recog     Festivals, Preise, Anerkennung         Liste von T(...) oder Text
  team      Liste von (T(Aufgabe), "Name")
  thanks    Dank / Special thanks                  T(...) oder Text
  links     Liste von (T(Linktext), "https://…")
  tone      Farbe des Covers, wenn kein Bild da ist: ink, emerald, oxblood, coal, stone, paper

Bild: assets_in/img/katalog/<slug>.jpg (quadratisch, ca. 1200 × 1200 px).
Liegt dort ein Bild, erscheint es als Cover; sonst entsteht ein typografisches Cover.
"""


def T(de, it=None, en=None):
    return {"de": de, "it": it or de, "en": en or it or de}


WATCH = T("Ansehen", "Guarda", "Watch")
TRAILER = T("Trailer ansehen", "Guarda il trailer", "Watch the trailer")
LISTEN = T("Anhören", "Ascolta", "Listen")

_ALL_ENTRIES = [
    # ------------------------------------------------------------ Film und Serie
    dict(
        slug="la-grazia", who="aaron", cat="film", year="2025", sort=2025.9, tone="oxblood",
        title="La Grazia",
        kind=T("Spielfilm", "Lungometraggio", "Feature film"),
        role=T("Schnitt der deutschen Fassung", "Montaggio della versione tedesca", "German version editing"),
        director="Paolo Sorrentino",
        prod="The Apartment (Fremantle), Numero 10, PiperFilm; MUBI (Deutschland)",
        place=T("Italien", "Italia", "Italy"),
        desc=T("Sorrentinos elfter Spielfilm, mit Toni Servillo und Anna Ferzetti: ein Präsident, der zweifelt. "
               "Für den deutschen Kinostart bei MUBI am 19. März 2026 hat Aaron am Schnitt der deutschen Fassung gearbeitet.",
               "L'undicesimo film di Sorrentino, con Toni Servillo e Anna Ferzetti: un presidente che dubita. "
               "Per l'uscita nelle sale tedesche con MUBI, il 19 marzo 2026, Aaron ha lavorato al montaggio della versione tedesca.",
               "Sorrentino's eleventh feature, with Toni Servillo and Anna Ferzetti: a president full of doubt. "
               "For the German cinema release by MUBI on 19 March 2026, Aaron worked on editing the German version."),
        recog=[T("Eröffnungsfilm der 82. Filmfestspiele von Venedig, Wettbewerb (2025)",
                 "Film d'apertura dell'82ª Mostra del Cinema di Venezia, in Concorso (2025)",
                 "Opening film of the 82nd Venice International Film Festival, in competition (2025)"),
               T("Coppa Volpi für Toni Servillo", "Coppa Volpi a Toni Servillo", "Volpi Cup for Toni Servillo"),
               T("8 Nastri d'Argento, darunter bester Film und beste Regie",
                 "8 Nastri d'Argento, tra cui miglior film e miglior regia",
                 "8 Nastri d'Argento, including best film and best director")],
        links=[(T("La Biennale di Venezia"), "https://www.labiennale.org/en/node/17647")],
    ),
    dict(
        slug="bring-her-back", who="aaron", cat="film", year="2025", sort=2025.8, tone="coal",
        title="Bring Her Back",
        kind=T("Spielfilm, Horror", "Lungometraggio, horror", "Feature film, horror"),
        role=T("Synchronisation, deutsche Fassung", "Doppiaggio, versione tedesca", "Dubbing, German version"),
        director="Danny Philippou, Michael Philippou",
        prod="A24",
        place=T("Australien, USA", "Australia, USA", "Australia, USA"),
        desc=T("Der zweite Spielfilm der Brüder Philippou nach Talk to Me, mit Sally Hawkins. "
               "Die deutsche Fassung entstand bei den Oxygen Sound Studios in Berlin; Aaron ist in den Credits für die Synchronisation genannt.",
               "Il secondo film dei fratelli Philippou dopo Talk to Me, con Sally Hawkins. "
               "La versione tedesca è stata realizzata agli Oxygen Sound Studios di Berlino; Aaron è accreditato per il doppiaggio.",
               "The Philippou brothers' second feature after Talk to Me, starring Sally Hawkins. "
               "The German version was made at Oxygen Sound Studios in Berlin; Aaron is credited for the dubbing."),
        team=[(T("Dialogbuch", "Adattamento dialoghi", "Dialogue script"), "Cora Mainz"),
              (T("Dialogregie", "Direzione del doppiaggio", "Dubbing direction"), "Cora Mainz, Olaf Mierau"),
              (T("Studio"), "Oxygen Sound Studios, Berlin")],
        links=[(T("Wikipedia (deutsch)", "Wikipedia (tedesco)", "Wikipedia (German)"), "https://de.wikipedia.org/wiki/Bring_Her_Back")],
    ),
    dict(
        slug="tarot", who="aaron", cat="film", year="2024", sort=2024.5, tone="ink",
        title="Tarot",
        kind=T("Spielfilm, Horror", "Lungometraggio, horror", "Feature film, horror"),
        role=T("Synchronisation, deutsche Fassung", "Doppiaggio, versione tedesca", "Dubbing, German version"),
        director="Spenser Cohen, Anna Halberg",
        prod="Screen Gems, Alloy Entertainment, Ground Control",
        place="USA",
        desc=T("Übernatürlicher Horror nach dem Roman Horrorscope von Nicholas Adams, im Mai 2024 im Kino. "
               "Aaron steht in den Credits für die Synchronisation der deutschen Fassung.",
               "Horror soprannaturale tratto dal romanzo Horrorscope di Nicholas Adams, uscito al cinema a maggio 2024. "
               "Aaron è accreditato per il doppiaggio della versione tedesca.",
               "Supernatural horror based on Nicholas Adams' novel Horrorscope, released in cinemas in May 2024. "
               "Aaron is credited for the dubbing of the German version."),
        links=[(T("IMDb – Credits"), "https://www.imdb.com/title/tt14088510/fullcredits/")],
    ),
    dict(
        slug="detektiv-conan", who="aaron", cat="film", year="2025", sort=2025.1, tone="stone",
        title="Detektiv Conan",
        kind=T("Anime-Serie, deutsche Fassung", "Serie anime, versione tedesca", "Anime series, German version"),
        role=T("Schnitt", "Montaggio", "Editing"),
        prod="Oxygen Sound Studios, Berlin",
        place="Berlin",
        desc=T("Die neuen Folgen der deutschen Fassung, ab Folge 484. Aaron schneidet im Team mit Anne Günther, Thomas Funk und Marc Davis.",
               "I nuovi episodi della versione tedesca, dal numero 484. Aaron monta in squadra con Anne Günther, Thomas Funk e Marc Davis.",
               "The new episodes of the German version, from episode 484 on. Aaron edits in a team with Anne Günther, Thomas Funk and Marc Davis."),
        team=[(T("Regie", "Regia", "Direction"), "Henning Frenzel"),
              (T("Buch", "Adattamento", "Script"), "Karin Lehmann, Nicole Hise"),
              (T("Tonmeister", "Fonici", "Sound engineers"), "Konstantin Hennecke, Konstantin Hofmann, Mathis Peckedrath, Philipp Witt")],
        links=[(T("Details zur Synchronisation", "Dettagli sul doppiaggio", "Dubbing details"),
                "https://conannews.org/neue-folgen-weitere-details-zur-synchronisation/56010/")],
    ),
    dict(
        slug="detektiv-conan-film-28", who="aaron", cat="film", year="2025", sort=2025.85, tone="emerald",
        title="Detektiv Conan: Der Flashback des Einäugigen",
        kind=T("Anime-Kinofilm, deutsche Fassung", "Film d'animazione, versione tedesca", "Anime feature, German version"),
        role=T("Synchronschnitt", "Montaggio per il doppiaggio", "Dubbing editing"),
        director="Katsuya Shigehara",
        prod="Crunchyroll, Sony Pictures",
        place=T("Japan; deutsche Fassung Berlin", "Giappone; versione tedesca Berlino", "Japan; German version Berlin"),
        desc=T("Der 28. Kinofilm der Reihe, in Deutschland, Österreich und der Schweiz seit dem 26. August 2025 im Kino. "
               "Die deutsche Fassung entstand bei den Oxygen Sound Studios in Berlin; Aaron ist zusammen mit Thomas Funk als Synchron-Cutter genannt.",
               "Il 28° film della serie, nei cinema di Germania, Austria e Svizzera dal 26 agosto 2025. "
               "La versione tedesca è stata realizzata agli Oxygen Sound Studios di Berlino; Aaron è accreditato come montatore del doppiaggio insieme a Thomas Funk.",
               "The 28th film in the series, in cinemas in Germany, Austria and Switzerland from 26 August 2025. "
               "The German version was made at Oxygen Sound Studios in Berlin; Aaron is credited as dubbing editor together with Thomas Funk."),
        team=[(T("Dialogbuch", "Adattamento dialoghi", "Dialogue script"), "Karin Lehmann"),
              (T("Dialogregie", "Direzione del doppiaggio", "Dubbing direction"), "Henning Frenzel"),
              (T("Synchron-Cutter", "Montaggio doppiaggio", "Dubbing editors"), "Thomas Funk, Aaron Giaier"),
              (T("Dialogschnitt und Mischung", "Montaggio dialoghi e mix", "Dialogue edit and mix"), "Gabor Poszt"),
              (T("Studio"), "Oxygen Sound Studios, Berlin")],
        links=[(T("Credits der deutschen Fassung", "Credits della versione tedesca", "German version credits"),
                "http://215072.homepagemodules.de/t5091099f11776735-Detektiv-Conan-Der-Flashback-des-Einaeugigen-J.html")],
    ),
    dict(
        slug="gluehendes-feuer", who="aaron", cat="film", year="2022", sort=2022.6, tone="oxblood",
        title="Glühendes Feuer",
        kind=T("Netflix-Serie, deutsche Fassung", "Serie Netflix, versione tedesca", "Netflix series, German version"),
        role=T("Synchronschnitt", "Montaggio per il doppiaggio", "Dubbing editing"),
        prod="Netflix",
        place=T("Mexiko; deutsche Fassung Berlin", "Messico; versione tedesca Berlino", "Mexico; German version Berlin"),
        desc=T("Die mexikanische Feuerwehr-Serie „Donde hubo fuego“, seit dem 17. August 2022 bei Netflix. "
               "Die deutsche Fassung entstand bei TV+Synchron in Berlin; Aaron gehört zum Schnitt-Team.",
               "La serie messicana sui vigili del fuoco «Donde hubo fuego», su Netflix dal 17 agosto 2022. "
               "La versione tedesca è stata realizzata da TV+Synchron a Berlino; Aaron fa parte della squadra di montaggio.",
               "The Mexican firefighter series “Donde hubo fuego”, on Netflix since 17 August 2022. "
               "The German version was made at TV+Synchron in Berlin; Aaron is part of the editing team."),
        team=[(T("Schnitt", "Montaggio", "Editing"), "Aaron Giaier, Hanna Kopel, Sandra Ziegenbalg, Doreén Höft, Paul Stähr, Jörg Busch"),
              (T("Studio"), "TV+Synchron Berlin")],
        links=[(T("Credits der deutschen Fassung", "Credits della versione tedesca", "German version credits"),
                "http://215072.homepagemodules.de/t530950f11776744-Gluehendes-Feuer-MEX.html")],
    ),
    dict(
        slug="streaming", who="aaron", cat="film", year="2019–2026", sort=2023.0, tone="emerald",
        title="Netflix, Prime Video, Disney+",
        kind=T("Serien und Filme, deutsche Fassungen", "Serie e film, versioni tedesche", "Series and films, German versions"),
        role=T("Synchronschnitt", "Montaggio per il doppiaggio", "Dubbing editing"),
        prod="VSI Berlin, Iyuno-SDI, Oxygen Sound Studio, K13 Studios, TV Synchron",
        place="Berlin",
        desc=T("Angefangen hat es mit Anime-Serien für Crunchyroll – über hundert Produktionen, Take für Take. "
               "Danach deutsche Fassungen für die großen Plattformen. Eine Schule für Tempo, Timing und Genauigkeit unter Termindruck.",
               "Tutto è iniziato con le serie anime per Crunchyroll: oltre cento produzioni, take dopo take. "
               "Poi versioni tedesche per le grandi piattaforme. Una scuola di ritmo, timing e precisione sotto scadenza.",
               "It started with anime series for Crunchyroll – more than a hundred productions, take by take. "
               "Then German versions for the major platforms. A school in pace, timing and precision under deadline."),
        recog=["Crunchyroll", "Netflix", "Prime Video", "Disney+"],
    ),
    dict(
        slug="threading-pasts", who="daniel", cat="film", year="2026", sort=2026.9, tone="paper",
        title="Threading Pasts",
        kind=T("Dokumentarfilm, drei Teile: Us, Pasts, Mirrors", "Documentario in tre parti: Us, Pasts, Mirrors",
               "Documentary in three parts: Us, Pasts, Mirrors"),
        role=T("Sounddesign, Mischung und Supervision", "Sound design, mix e supervisione", "Sound design, mix and supervision"),
        director="Thaís Mancini",
        place=T("Berlin, Bozen", "Berlino, Bolzano", "Berlin, Bolzano"),
        desc=T("Drei Filme, eine Klangsprache. Daniel hat das Sounddesign und die Mischung aller drei Teile gemacht "
               "und den Ton als Supervisor durch das ganze Projekt geführt.",
               "Tre film, un unico linguaggio sonoro. Daniel ha curato sound design e mix di tutte e tre le parti "
               "e ha seguito il suono dell'intero progetto come supervisore.",
               "Three films, one sonic language. Daniel did the sound design and mix of all three parts "
               "and supervised the sound across the whole project."),
    ),
    dict(
        slug="tshegl", who="daniel", cat="film", year="2025", sort=2025.7, tone="emerald",
        title="TSHEGL",
        kind=T("Kurzdokumentarfilm, 11 Min.", "Cortometraggio documentario, 11 min", "Short documentary, 11 min"),
        role=T("Sounddesign", "Sound design", "Sound design"),
        director="Philipp Silbernagl",
        prod="Sandgrain",
        place=T("Südtirol", "Alto Adige", "South Tyrol"),
        desc=T("Ein Porträt des jungen Bauern Tobias Gasser. Der Film räumt mit dem Bild vom rückständigen Bergbauern auf "
               "und zeigt Tradition als bewusste Lebensform. Daniel hat das Sounddesign gestaltet.",
               "Il ritratto del giovane contadino Tobias Gasser. Il film smonta l'immagine del contadino di montagna arretrato "
               "e mostra la tradizione come scelta consapevole. Daniel ha curato il sound design.",
               "A portrait of the young farmer Tobias Gasser. The film takes apart the cliché of the backward mountain farmer "
               "and shows tradition as a conscious way of living. Daniel created the sound design."),
        recog=[T("Filmfestival Münster 2025, nominiert (Kurzfilm)", "Filmfestival Münster 2025, nomination (cortometraggio)",
                 "Filmfestival Münster 2025, nominated (short film)"),
               "Mountainfilm Graz 2025",
               T("Berlin Commercial 2025, Official Selection (Personal Work, Cultural Impact)")],
        team=[(T("Kamera", "Fotografia", "Cinematography"), "Philipp Hafner"),
              (T("Produzent", "Produttore", "Producer"), "Tobias Gruber"),
              (T("Schnitt", "Montaggio", "Editing"), "Karina Rainer, Philipp Silbernagl"),
              (T("Musik", "Musica", "Score"), "Robert Nogler"),
              (T("Tonaufnahme und Mischung", "Presa diretta e mix", "Sound recording and mix"), "Jakob Gebert, Valentin Vankann")],
        links=[(TRAILER, "https://vimeo.com/1070281135"),
               (T("Crew United"), "https://www.crew-united.com/en/Tshegl__323737.html")],
    ),
    dict(
        slug="wolfhaus", who="daniel", cat="film", year="2025", sort=2025.5, tone="coal",
        title="Wolfhaus",
        kind=T("Werbefilm", "Spot pubblicitario", "Commercial"),
        role=T("Sounddesign", "Sound design", "Sound design"),
        director="Philipp Silbernagl",
        prod="Bocek Visual Storytelling, Lana",
        place=T("Südtirol", "Alto Adige", "South Tyrol"),
        desc=T("Ein Werbefilm für Wolfhaus, entstanden mit Bocek Visual Storytelling aus Lana. Daniel hat das Sounddesign gestaltet.",
               "Un film pubblicitario per Wolfhaus, realizzato con Bocek Visual Storytelling di Lana. Daniel ha curato il sound design.",
               "A commercial for Wolfhaus, made with Bocek Visual Storytelling from Lana. Daniel created the sound design."),
        links=[(WATCH, "https://vimeo.com/1063071817")],
    ),
    dict(
        slug="one-square", who="daniel", cat="film", year="2026", sort=2026.8, tone="stone",
        title="One Square",
        kind=T("Animierter Kurzfilm", "Cortometraggio d'animazione", "Animated short film"),
        role=T("Sound Supervision, Aufnahme, Arrangement, Sounddesign und Mischung",
               "Supervisione del suono, registrazione, arrangiamento, sound design e mix",
               "Sound supervision, recording, arrangement, sound design and mix"),
        director="Ammar Adnan Obeid",
        place=T("Berlin, Bozen", "Berlino, Bolzano", "Berlin, Bolzano"),
        desc=T("Ein animierter Kurzfilm von Ammar Adnan Obeid. Daniel hat die Musik aufgenommen und arrangiert, "
               "das Sounddesign gebaut und den Film gemischt.",
               "Un cortometraggio d'animazione di Ammar Adnan Obeid. Daniel ha registrato e arrangiato la musica, "
               "costruito il sound design e mixato il film.",
               "An animated short by Ammar Adnan Obeid. Daniel recorded and arranged the music, "
               "built the sound design and mixed the film."),
    ),
    dict(
        slug="born-to-live-in-berlin", who="daniel", cat="film", year="2026", sort=2026.7, tone="ink",
        title="Born to live in Berlin",
        kind=T("Dokumentarfilm", "Documentario", "Documentary"),
        role=T("Sounddesign und Mischung", "Sound design e mix", "Sound design and mix"),
        place=T("Berlin, Bozen", "Berlino, Bolzano", "Berlin, Bolzano"),
        desc=T("Ein Dokumentarfilm über Berlin. Sounddesign und Mischung entstanden zwischen Berlin und Bozen.",
               "Un documentario su Berlino. Sound design e mix realizzati tra Berlino e Bolzano.",
               "A documentary about Berlin. Sound design and mix made between Berlin and Bolzano."),
    ),
    dict(
        slug="fest", who="daniel", cat="film", year="2024", sort=2024.8, tone="paper",
        title="Und sie begannen ein fröhliches Fest",
        kind=T("Kurzspielfilm", "Cortometraggio", "Short film"),
        role=T("Sounddesign und Mischung", "Sound design e mix", "Sound design and mix"),
        director="Maya Bartetzko",
        prod="Maya Bartetzko",
        place="Berlin",
        desc=T("Ein Kurzfilm von Maya Bartetzko: eine Familie am Tisch, gefaltete Hände. Daniel hat Sounddesign und Mischung gemacht.",
               "Un cortometraggio di Maya Bartetzko: una famiglia a tavola, mani giunte. Daniel ha curato sound design e mix.",
               "A short film by Maya Bartetzko: a family at the table, folded hands. Daniel did the sound design and mix."),
        links=[(WATCH, "https://danielbovolon.com/")],
    ),
    dict(
        slug="out-of-the-nest", who="daniel", cat="film", year="2025", sort=2025.3, tone="paper",
        title="Out of the Nest",
        kind=T("Kurzfilm, Ausbildungsproduktion", "Cortometraggio, produzione di scuola", "Short film, film school production"),
        role=T("Sounddesign und Mischung", "Sound design e mix", "Sound design and mix"),
        place="Berlin",
        desc=T("Eine Hochschulproduktion aus Berlin. Daniel hat das Sounddesign zusammen mit Pavel Kurak entwickelt und den Film gemischt.",
               "Una produzione di scuola di Berlino. Daniel ha sviluppato il sound design insieme a Pavel Kurak e ha mixato il film.",
               "A Berlin film school production. Daniel developed the sound design together with Pavel Kurak and mixed the film."),
        team=[(T("Sounddesign", "Sound design", "Sound design"), "Pavel Kurak, Daniel Bovolon")],
        links=[(T("Crew United"), "https://www.crew-united.com/de/Out-of-the-Nest__351577.html")],
    ),
    dict(
        slug="ido", who="daniel", cat="film", year="2026", sort=2026.6, tone="coal",
        title="Ido",
        kind=T("Film, RBB / DFFB", "Film, RBB / DFFB", "Film, RBB / DFFB"),
        role=T("Originalton", "Presa diretta", "Production sound"),
        place="Berlin",
        desc=T("Eine Produktion im Umfeld von RBB und Deutscher Film- und Fernsehakademie Berlin. Daniel war am Set für den Originalton verantwortlich.",
               "Una produzione legata a RBB e alla Deutsche Film- und Fernsehakademie Berlin. Daniel ha curato la presa diretta sul set.",
               "A production connected to RBB and the German Film and Television Academy Berlin. Daniel recorded production sound on set."),
    ),
    dict(
        slug="analog", who="daniel", cat="film", year="2026", sort=2026.5, tone="stone",
        title="Analog",
        kind=T("Kurzfilm", "Cortometraggio", "Short film"),
        role=T("Originalton", "Presa diretta", "Production sound"),
        place="Berlin",
        desc=T("Originalton am Set: Dialoge sauber einfangen, Räume und Atmosphären mitnehmen und dem Schnitt Material geben, mit dem er arbeiten kann.",
               "Presa diretta sul set: dialoghi puliti, stanze e atmosfere registrate, materiale su cui il montaggio può lavorare.",
               "Production sound on set: clean dialogue, rooms and atmospheres captured, material the edit can work with."),
        links=[(WATCH, "https://www.youtube.com/watch?v=QZfO0MFYk0E")],
    ),
    dict(
        slug="dormiveglia", who="daniel", cat="film", year="2026", sort=2026.95, tone="ink",
        title="Dormiveglia",
        kind=T("Kurzfilm", "Cortometraggio", "Short film"),
        role=T("Originalton", "Presa diretta", "Production sound"),
        director="Max Gurschler",
        place=T("Südtirol", "Alto Adige", "South Tyrol"),
        desc=T("Ein Kurzfilm von Max Gurschler, gedreht im November 2026 in Südtirol. Neben dem Dialog ging es am Set auch um eigenes Klangmaterial "
               "für die Postproduktion, mit Kontakt- und elektromagnetischen Mikrofonen.",
               "Un cortometraggio di Max Gurschler, girato a novembre 2026 in Alto Adige. Oltre ai dialoghi, sul set abbiamo raccolto materiale sonoro "
               "per la post-produzione, con microfoni a contatto ed elettromagnetici.",
               "A short film by Max Gurschler, shot in South Tyrol in November 2026. Besides dialogue, we recorded our own material on set "
               "for post-production, with contact and electromagnetic microphones."),
    ),
    # ------------------------------------------------------------ Musik und Aufnahme
    dict(
        slug="exira-string-quartet", who="daniel", cat="music", year="2025–2026", sort=2026.4, tone="paper",
        title="Exira String Quartet",
        kind=T("Streichquartett", "Quartetto d'archi", "String quartet"),
        role=T("Aufnahme, Toningenieur, Mischung", "Registrazione, tecnico del suono, mix", "Recording, engineering, mixing"),
        place=T("Colours Studio, Funkhaus Berlin"),
        desc=T("Ein Streichquartett im Funkhaus Berlin, aufgenommen am SSL Origin: ORTF-Paar vor dem Ensemble, ein Bändchenmikrofon im Hallraum.",
               "Un quartetto d'archi al Funkhaus di Berlino, registrato su SSL Origin: coppia ORTF davanti all'ensemble, un microfono a nastro nella camera d'eco.",
               "A string quartet at Funkhaus Berlin, recorded on an SSL Origin: an ORTF pair in front of the ensemble, a ribbon mic in the echo chamber."),
    ),
    dict(
        slug="julius-heimann-quartet", who="daniel", cat="music", year="2025–2026", sort=2026.3, tone="coal",
        title="Julius Heimann Quartet",
        kind=T("Jazz, vier Stücke", "Jazz, quattro brani", "Jazz, four pieces"),
        role=T("Aufnahme, Toningenieur, Mischung", "Registrazione, tecnico del suono, mix", "Recording, engineering, mixing"),
        place=T("Studio K4, Funkhaus Berlin"),
        desc=T("Vier Stücke, live eingespielt im Studio K4 des Funkhaus Berlin am SSL Origin. Die erste Mischung entstand gemeinsam mit Julius am Pult.",
               "Quattro brani suonati dal vivo nello Studio K4 del Funkhaus di Berlino, su SSL Origin. Il primo mix è nato insieme a Julius al banco.",
               "Four pieces played live in Studio K4 at Funkhaus Berlin, on an SSL Origin. The first mix was made together with Julius at the desk."),
    ),
    dict(
        slug="vorspuelung", who="daniel", cat="music", year="2025", sort=2025.2, tone="coal",
        title="Spülmittel – Vorspülung",
        kind=T("Musikveröffentlichung", "Pubblicazione musicale", "Music release"),
        role=T("Produktion und Mischung", "Produzione e mix", "Production and mix"),
        place="Berlin",
        desc=T("Produktion und Mischung für Spülmittel in Berlin. Auf Charcoal Dreams spielt Daniel außerdem selbst Schlagzeug und Percussion.",
               "Produzione e mix per Spülmittel a Berlino. In Charcoal Dreams Daniel suona anche batteria e percussioni.",
               "Production and mix for Spülmittel in Berlin. On Charcoal Dreams Daniel also plays drums and percussion himself."),
    ),
    dict(
        slug="ennead", who="aaron", cat="music", year="2025", sort=2025.25, tone="emerald",
        title="ENNEAD – EP Nr. 1",
        kind=T("EP, The Nine Records", "EP, The Nine Records", "EP, The Nine Records"),
        role=T("Produktion", "Produzione", "Production"),
        place="Berlin",
        desc=T("Elektronik, filmische Klangräume und Atmosphären: ein gemeinsames Projekt von Aaron Giaier, Alessandro Ruggi und Ernesto Ruiz Vicente, "
               "mit Christopher Bo. Erschienen am 15. März 2025.",
               "Elettronica, paesaggi sonori cinematografici e atmosfere: un progetto comune di Aaron Giaier, Alessandro Ruggi ed Ernesto Ruiz Vicente, "
               "con Christopher Bo. Uscito il 15 marzo 2025.",
               "Electronics, cinematic soundscapes and atmospheres: a joint project by Aaron Giaier, Alessandro Ruggi and Ernesto Ruiz Vicente, "
               "with Christopher Bo. Released on 15 March 2025."),
        team=[(T("Mit", "Con", "With"), "Alessandro Ruggi, Ernesto Ruiz Vicente, Christopher Bo"),
              (T("Mastering", "Mastering", "Mastering"), "Giorgio Cattaneo")],
        recog=[T("Debüt des Projekts ENNEAD, gebaut um die Zahl Neun", "Debutto del progetto ENNEAD, costruito attorno al numero nove",
                 "Debut of the ENNEAD project, built around the number nine"),
               "Mental Abstractionism · Cosmic · Quante Volte · Still Here! · Unknown"],
        links=[(LISTEN, "https://theninerecords.bandcamp.com/album/ennead-ep-nr-1")],
    ),
    dict(
        slug="schwarzbild-condition", who="aaron", cat="music", year="2021", sort=2021.5, tone="coal",
        title="Schwarzbild Condition",
        kind=T("Elektronische Musik, Live-Projekt", "Musica elettronica, progetto live", "Electronic music, live project"),
        role=T("Produktion und Live-Performance", "Produzione e live performance", "Production and live performance"),
        place="Berlin",
        desc=T("Aarons Techno-Projekt aus Berlin: analog, roh und hypnotisch, ganz aus Hardware und live gespielt. "
               "„Introspection“ auf der Catalyst Cassette Volume One entstand im Lockdown mit einem einzigen Instrument, der Korg ESX1.",
               "Il progetto techno di Aaron a Berlino: analogico, crudo e ipnotico, suonato dal vivo solo con hardware. "
               "«Introspection», sulla Catalyst Cassette Volume One, è nata durante il lockdown con un solo strumento, la Korg ESX1.",
               "Aaron's techno project from Berlin: analogue, raw and hypnotic, played live on hardware only. "
               "“Introspection” on Catalyst Cassette Volume One was made in lockdown with a single instrument, the Korg ESX1."),
        recog=[T("Catalyst Cassette Volume One, Seite A"), T("Album „From Instinct to Madness“", "Album «From Instinct to Madness»", "Album “From Instinct to Madness”")],
        links=[(LISTEN, "https://schwarzbildcondition.bandcamp.com/album/from-instinct-to-madness"),
               (T("Catalyst Cassette"), "https://catalyst-berlin.com/stories/catalyst-cassette-volume-one")],
    ),
    dict(
        slug="anomalia-boom-2018", who="aaron", cat="music", year="2018", sort=2018.6, tone="stone",
        title="Anomalia live – Boom. Festival",
        kind=T("Live-Set, „.mood“ beim Boom. Festival", "Live set, «.mood» al Boom. Festival", "Live set, “.mood” at Boom. Festival"),
        role=T("Live-Performance", "Live performance", "Live performance"),
        place=T("Sarnthein, Südtirol", "Sarentino, Alto Adige", "Sarnthein, South Tyrol"),
        desc=T("Am 17. und 18. August 2018 präsentierte das Boom. Festival in Sarnthein „.mood“ – Aaron spielte als Anomalia ein Live-Set, "
               "im selben Line-up wie Shlømo und Stimming.",
               "Il 17 e 18 agosto 2018 il Boom. Festival di Sarentino ha presentato «.mood»: Aaron ha suonato un live set come Anomalia, "
               "nello stesso line-up di Shlømo e Stimming.",
               "On 17 and 18 August 2018 Boom. Festival in Sarnthein presented “.mood” – Aaron played a live set as Anomalia, "
               "on the same line-up as Shlømo and Stimming."),
        recog=[T("Line-up u. a. mit Shlømo (live), Stimming (live), nthng, Etapp Kyle",
                 "Line-up con, tra gli altri, Shlømo (live), Stimming (live), nthng, Etapp Kyle",
                 "Line-up including Shlømo (live), Stimming (live), nthng, Etapp Kyle")],
    ),
    dict(
        slug="anomalia", who="aaron", cat="music", year="2017", sort=2017.6, tone="stone",
        title="Anomalia live",
        kind=T("Live-Techno, Grounded Festival", "Techno live, Grounded Festival", "Live techno, Grounded Festival"),
        role=T("Live-Performance", "Live performance", "Live performance"),
        place=T("Fennberg, Südtirol", "Favogna, Alto Adige", "Fennberg, South Tyrol"),
        desc=T("Im August 2017 spielte Aaron als Anomalia beim Grounded Festival am Fennberg – trotz strömendem Regen und, wie immer, live: "
               "mit Synthesizern und eigenen Samples statt fertiger Tracks.",
               "Ad agosto 2017 Aaron ha suonato come Anomalia al Grounded Festival di Favogna, sotto la pioggia battente e, come sempre, dal vivo: "
               "sintetizzatori e campioni propri invece di tracce pronte.",
               "In August 2017 Aaron played as Anomalia at Grounded Festival on the Fennberg – in pouring rain and, as always, live: "
               "synthesizers and his own samples instead of finished tracks."),
        links=[(T("Interview (Radio Freier Fall)"), "https://radiofreierfall.blogspot.com/2017/07/anomalia-live-techno.html")],
    ),
    # ------------------------------------------------------------ Klangkunst
    dict(
        slug="anything-that-moves", who="daniel", cat="art", year="2026", sort=2026.2, tone="paper",
        title="Anything That Moves",
        kind=T("Raumklang-Komposition, 60 Min.", "Composizione spazializzata, 60 min", "Spatial composition, 60 min"),
        role=T("Komposition und Sounddesign", "Composizione e sound design", "Composition and sound design"),
        place=T("Galerie Zimmer 48, Berlin"),
        desc=T("Eine psychoakustische Raumklang-Komposition von sechzig Minuten, uraufgeführt bei Daydreaming++. "
               "Entstanden als Abschlussarbeit am Catalyst Institute Berlin.",
               "Una composizione psicoacustica spazializzata di sessanta minuti, presentata in prima a Daydreaming++. "
               "Nata come progetto finale al Catalyst Institute di Berlino.",
               "A sixty-minute psychoacoustic spatial composition, premiered at Daydreaming++. "
               "Created as the final project at Catalyst Institute Berlin."),
        recog=[T("Uraufführung bei Daydreaming++, Galerie Zimmer 48, Berlin", "Prima a Daydreaming++, Galerie Zimmer 48, Berlino",
                 "Premiere at Daydreaming++, Galerie Zimmer 48, Berlin"),
               T("First Class Honours; nominiert für das beste große Abschlussprojekt",
                 "First Class Honours; nomination per il miglior progetto finale di grande formato",
                 "First Class Honours; nominated for Best Large Scale Project")],
    ),
    dict(
        slug="klingenthal", who="daniel", cat="art", year="2026", sort=2026.1, tone="stone",
        title="Klingenthal 1930",
        kind=T("Klangbibliothek", "Libreria di suoni", "Sound library"),
        role=T("Aufnahme und Sounddesign", "Registrazione e sound design", "Recording and sound design"),
        place="Berlin",
        desc=T("Eine Akkordzither aus den 1930er-Jahren, gebaut von C. Robert Hopf in Klingenthal und vertrieben als „Jubeltöne“. "
               "Mit Händen und Bogen gespielt, aus sechs historischen Perspektiven gedeutet, aufgenommen mit LOM Basic Ucho.",
               "Una cetra ad accordi degli anni Trenta, costruita da C. Robert Hopf a Klingenthal e venduta come «Jubeltöne». "
               "Suonata con mani e archetto, interpretata da sei prospettive storiche, registrata con LOM Basic Ucho.",
               "A 1930s accord zither built by C. Robert Hopf in Klingenthal and sold as “Jubeltöne”. "
               "Played with hands and bow, read through six historical perspectives, recorded with LOM Basic Ucho."),
        links=[(LISTEN, "https://danielbovolon.com/")],
    ),
    dict(
        slug="wilhelm", who="daniel", cat="art", year="2026", sort=2026.05, tone="emerald",
        title="Wilhelm the Hunter",
        kind=T("Feldaufnahmen", "Registrazioni sul campo", "Field recordings"),
        role=T("Aufnahme und Sounddesign", "Registrazione e sound design", "Recording and sound design"),
        place=T("Müggelsee, Berlin"),
        desc=T("Feldaufnahmen vom Müggelsee im Osten Berlins, aufgenommen und gestaltet zu einer eigenen Klangsammlung.",
               "Registrazioni sul campo al Müggelsee, a est di Berlino, raccolte e modellate in una collezione sonora.",
               "Field recordings from the Müggelsee in eastern Berlin, recorded and shaped into a sound collection of their own."),
        links=[(LISTEN, "https://danielbovolon.com/")],
    ),
    dict(
        slug="subzero", who="daniel", cat="art", year="2026", sort=2026.0, tone="paper",
        title="Subzero – Frostschichten",
        kind=T("Klangbibliothek", "Libreria di suoni", "Sound library"),
        role=T("Aufnahme und Sounddesign", "Registrazione e sound design", "Recording and sound design"),
        place="Berlin",
        desc=T("Klänge der zugefrorenen Spree in Berlin, geordnet zu einer Bibliothek für Film, Komposition und Sounddesign.",
               "I suoni della Sprea ghiacciata a Berlino, ordinati in una libreria per film, composizione e sound design.",
               "Sounds of the frozen river Spree in Berlin, shaped into a library for film, composition and sound design."),
        links=[(LISTEN, "https://danielbovolon.com/")],
    ),
    dict(
        slug="patchokrog", who="aaron", cat="art", year="2021", sort=2021.4, tone="ink",
        title="The Patchokrog",
        kind=T("Instrument in Max/MSP", "Strumento in Max/MSP", "Instrument in Max/MSP"),
        role=T("Entwicklung", "Sviluppo", "Development"),
        place="Berlin",
        desc=T("Ein Max-Patch, gemeinsam mit Ian entwickelt: Samples laden und in Reihen von Delays, Modulationswellen und weiteren Parametern umformen. "
               "Veröffentlicht in der Projektgalerie von Cycling '74.",
               "Una patch in Max, sviluppata insieme a Ian: si caricano i campioni e li si trasforma con file di delay, onde di modulazione e altri parametri. "
               "Pubblicata nella galleria progetti di Cycling '74.",
               "A Max patch developed together with Ian: load samples and reshape them through rows of delays, modulating waves and other parameters. "
               "Published in the Cycling '74 project gallery."),
        links=[(T("Cycling '74"), "https://cycling74.com/projects/the-patchokrog")],
    ),
]
# Seit 08.12.2026: Film- und Serienarbeiten stehen nur noch in den Filmografien (CREDITS, DANIEL_CREDITS).
# Ihre ausführlichen Karten liegen in ARCHIV_FILM und werden nicht mehr gezeigt.
CATALOG = [e for e in _ALL_ENTRIES if e["cat"] != "film"]
ARCHIV_FILM = [e for e in _ALL_ENTRIES if e["cat"] == "film"]


LABELS = dict(
    de=dict(nav="Katalog", h="Katalog", cards_h="Musik, Klangkunst, Live und Apps", sum="{f} Film- und Serientitel, dazu {n} Arbeiten aus Musik, Klangkunst, Live und Apps",
            lede="Filme, Serien, Aufnahmen und Klangarbeiten, an denen wir gearbeitet haben – vom Set in Südtirol bis zur Premiere in Venedig.",
            meta=("Katalog – Hermetic Path Sound Studio, Bozen",
                  "Arbeiten von Daniel Bovolon und Aaron Giaier: Filmton, Sounddesign, Mischung, deutsche Fassungen, Musik und Klangkunst."),
            cats=dict(all="Alles", music="Musik und Aufnahme", art="Klangkunst", live="Live", app="Apps"),
            whos=dict(all="Beide", daniel="Daniel", aaron="Aaron"),
            cat_label="Bereich", who_label="Person",
            count="{n} Arbeiten", count1="1 Arbeit",
            f_year="Jahr", f_role="Unsere Rolle", f_dir="Regie", f_prod="Produktion / Vertrieb", f_place="Ort", f_who="Von",
            recog="Festivals und Anerkennung", team="Team", thanks="Dank", links="Links",
            prev="Vorherige Arbeit", next="Nächste Arbeit", close="Schließen", open="Details zu",
            home_h="Ausgewählte Arbeiten", home_link="Zum Katalog",
            note="Bilder: Standbilder und Cover aus den Projekten; wo noch keines vorliegt, ein Cover in unserer Handschrift."),
    it=dict(nav="Catalogo", h="Catalogo", cards_h="Musica, arte sonora, live e app", sum="{f} titoli di cinema e serie, più {n} lavori di musica, arte sonora, live e app",
            lede="Film, serie, registrazioni e lavori sonori a cui abbiamo lavorato: dal set in Alto Adige alla prima a Venezia.",
            meta=("Catalogo – Hermetic Path Sound Studio, Bolzano",
                  "Lavori di Daniel Bovolon e Aaron Giaier: suono per il cinema, sound design, mix, versioni tedesche, musica e arte sonora."),
            cats=dict(all="Tutto", music="Musica e registrazione", art="Arte sonora", live="Live", app="App"),
            whos=dict(all="Entrambi", daniel="Daniel", aaron="Aaron"),
            cat_label="Ambito", who_label="Persona",
            count="{n} lavori", count1="1 lavoro",
            f_year="Anno", f_role="Il nostro ruolo", f_dir="Regia", f_prod="Produzione / distribuzione", f_place="Luogo", f_who="Di",
            recog="Festival e riconoscimenti", team="Squadra", thanks="Ringraziamenti", links="Link",
            prev="Lavoro precedente", next="Lavoro successivo", close="Chiudi", open="Dettagli su",
            home_h="Lavori scelti", home_link="Vai al catalogo",
            note="Immagini: fotogrammi e copertine dai progetti; dove non c'è ancora un'immagine, una copertina disegnata da noi."),
    en=dict(nav="Catalogue", h="Catalogue", cards_h="Music, sound art, live and apps", sum="{f} film and series titles, plus {n} works in music, sound art, live and apps",
            lede="Films, series, recordings and sound works we have worked on – from the set in South Tyrol to the premiere in Venice.",
            meta=("Catalogue – Hermetic Path Sound Studio, Bolzano",
                  "Work by Daniel Bovolon and Aaron Giaier: film sound, sound design, mixing, German versions, music and sound art."),
            cats=dict(all="Everything", music="Music and recording", art="Sound art", live="Live", app="Apps"),
            whos=dict(all="Both", daniel="Daniel", aaron="Aaron"),
            cat_label="Field", who_label="Person",
            count="{n} works", count1="1 work",
            f_year="Year", f_role="Our role", f_dir="Director", f_prod="Production / distribution", f_place="Place", f_who="By",
            recog="Festivals and recognition", team="Team", thanks="Thanks", links="Links",
            prev="Previous work", next="Next work", close="Close", open="Details on",
            home_h="Selected work", home_link="Open the catalogue",
            note="Images: stills and covers from the projects; where none is available yet, a cover in our own hand."),
)

HOME_PICKS = ["anything-that-moves", "klingenthal", "anomalia-boom-2018", "exira-string-quartet"]

# Reihenfolge im Katalog (kuratiert, nicht nur nach Jahr). Neue Einträge hier einreihen;
# was hier fehlt, kommt ans Ende.
ORDER = ["la-grazia", "tshegl", "fest", "detektiv-conan-film-28", "threading-pasts", "bring-her-back",
         "anything-that-moves", "one-square", "klingenthal", "wolfhaus", "tarot", "exira-string-quartet", "gluehendes-feuer",
         "dormiveglia", "detektiv-conan", "wilhelm", "julius-heimann-quartet", "anomalia-boom-2018", "schwarzbild-condition",
         "born-to-live-in-berlin", "streaming", "vorspuelung", "ido", "out-of-the-nest", "ennead", "analog", "patchokrog",
         "subzero", "anomalia"]

FAN = ["klingenthal", "wilhelm", "anything-that-moves", "subzero", "anomalia-boom-2018"]

# ---------------------------------------------------------------- Aaron: Filmografie (Liste von Aaron, 08.12.2026)
# Titel mit Karte im Katalog verlinken auf diese (slug). Noch offen und deshalb nicht veröffentlicht:
# "The Mastermind" (Museum Mastermind?), Dokumentarfilm über Donald Trump, BTWAU, Q.Q, NovoC.,
# S961, S633, S966, MONDE_25_SY_06, UUA_25_SY_15, Elsa.
CREDITS_TEXT = dict(
    de=dict(h="Aaron Giaier – Filmografie / German Dub Production",
            lede="Dialogschnitt, Feinschnitt und Takung für deutsche Fassungen: Kino, Streaming, Serien und Anime "
                 "aus Aarons Jahren in Berliner Synchronstudios, bevor wir Hermetic Path gegründet haben.",
            studios="Studios", count="{n} Titel", link_note="Verlinkte Titel führen zu ihrer Seite bei IMDb."),
    it=dict(h="Aaron Giaier – Filmografia / German Dub Production",
            lede="Montaggio dei dialoghi, Feinschnitt e Takung per le versioni tedesche: cinema, streaming, serie e anime "
                 "dagli anni di Aaron negli studi di doppiaggio di Berlino, prima di fondare Hermetic Path.",
            studios="Studi", count="{n} titoli", link_note="I titoli con link portano alla loro pagina su IMDb."),
    en=dict(h="Aaron Giaier – Filmography / German Dub Production",
            lede="Dialogue editing, fine editing (Feinschnitt) and timecode segmentation (Takung) for German versions: "
                 "cinema, streaming, series and anime from Aaron's years in Berlin dubbing studios, before we founded Hermetic Path.",
            studios="Studios", count="{n} titles", link_note="Linked titles go to their page on IMDb."),
)
CREDITS_STUDIOS = "TV Synchron, Oxygen Sound Studio, VSI Group, Iyuno-SDI, K13, RRP Media, Speak Easy Berlin, GLS München"
CREDITS = [
    (T("Kinofilme", "Film per il cinema", "Theatrical feature films"), [
        "A Long Winter", "Bring Her Back", "Cat & Dog", "Chopin, Chopin!", "Four Mothers",
        "Gloria!", "La Grazia", "Strange Darling", "Tarot", "The Secret Agent",
        "Transamazonia", "Werewolves", "Wild Diamond",
        "Zari & der fliegende Asylbewerber Heinz-Bodo von Grüneberg"]),
    (T("Internationale Serien", "Serie internazionali", "International TV series"), [
        "Back to 15", "Barry", "Donde hubo fuego (High Heat)", "Etty", "Fauda",
        "Fantasy Island", "Firefly Lane", "Gossip Girl (2021)", "Klangor", "Merlí", "Never Have I Ever", "Saving Hope",
        "The Fabulous", "The Power", "Zero"]),
    (T("Anime-Serien", "Serie anime", "Anime series"), [
        "Alya Sometimes Hides Her Feelings in Russian", "Black Clover", "Dandadan", "Dead Mount Death Play",
        "Demon Slayer: Kimetsu no Yaiba", "Detective Conan",
        "Don’t Toy with Me, Miss Nagatoro", "Dr. Stone", "Fire Force", "Gamera: Rebirth", "Ghost in the Shell",
        "Gods’ Games We Play", "Golden Kamuy", "Haikyu!!", "Jujutsu Kaisen", "Lupin III",
        "Magia Record: Puella Magi Madoka Magica Side Story", "Metallic Rouge", "Oshi no Ko", "Re:Monster",
        "Re:Zero – Starting Life in Another World", "The Dangers in My Heart",
        "The Demon Sword Master of Excalibur Academy", "The Rising of the Shield Hero",
        "The Weakest Tamer Began a Journey to Pick Up Trash", "Tiger & Bunny", "Uncle from Another World",
        "Undead Unluck", "Why Raeliana Ended Up at the Duke’s Mansion"]),
    (T("Anime-Kinofilme", "Film anime", "Anime feature films"), [
        "Blue Lock: The Movie – Episode Nagi", "Detective Conan: The Million-dollar Pentagram",
        "Detective Conan: One-eyed Flashback"]),
    (T("Streaming-Filme", "Film per lo streaming", "Streaming feature films"), [
        "Beauty", "Boston Strangler", "Eres tú (Love at First Kiss)", "Inheritance", "Mixed by Erry",
        "Night at the Kindergarten"]),
    (T("Internationale Animation", "Animazione internazionale", "International animation"), [
        "Angry Birds", "Beavis and Butt-Head Do the Universe", "Big Mouth", "Big Tree City", "Booba", "Princess Power", "Sharkdog"]),
    (T("Digitale Unterhaltung", "Intrattenimento digitale", "Digital entertainment"), ["MrBeast"]),
]

# IMDb-Seiten der Filmografie (über Wikidata/IMDb abgeglichen, 08.12.2026).
# Ohne Eintrag bleibt ein Titel ohne Link: Version unklar (A Long Winter, Inheritance, Fantasy Island,
# Lupin III, Ghost in the Shell, Angry Birds, MrBeast) oder nicht gefunden (Zari).
IMDB = {
    "Bring Her Back": "tt32246771", "Cat & Dog": "tt18113118", "Chopin, Chopin!": "tt33305572",
    "Four Mothers": "tt19391518", "Gloria!": "tt26757264", "La Grazia": "tt34886821", "Strange Darling": "tt22375054",
    "Tarot": "tt14088510", "The Secret Agent": "tt27847051", "Transamazonia": "tt28523931", "Werewolves": "tt15041836",
    "Wild Diamond": "tt28319139",
    "Beauty": "tt11364112", "Boston Strangler": "tt2560078", "Eres tú (Love at First Kiss)": "tt14463514",
    "Mixed by Erry": "tt16425284", "Night at the Kindergarten": "tt19724270",
    "Back to 15": "tt15301854", "Barry": "tt5348176", "Donde hubo fuego (High Heat)": "tt17641200", "Etty": "tt27237072",
    "Fauda": "tt4565380", "Firefly Lane": "tt9012876", "Klangor": "tt13513268", "Merlí": "tt4580372",
    "Never Have I Ever": "tt10062292", "Saving Hope": "tt1954804", "The Fabulous": "tt22373732", "The Power": "tt10369484",
    "Zero": "tt10619486", "Gossip Girl (2021)": "tt10653784",
    "Alya Sometimes Hides Her Feelings in Russian": "tt31131295", "Black Clover": "tt7441658", "Dandadan": "tt30217403",
    "Dead Mount Death Play": "tt27489241", "Demon Slayer: Kimetsu no Yaiba": "tt9335498", "Detective Conan": "tt0131179",
    "Don’t Toy with Me, Miss Nagatoro": "tt12635162", "Dr. Stone": "tt9679542", "Fire Force": "tt9307686",
    "Gamera: Rebirth": "tt23730842", "Gods’ Games We Play": "tt31860621", "Golden Kamuy": "tt8225204",
    "Haikyu!!": "tt3398540", "Jujutsu Kaisen": "tt12343534", "Magia Record: Puella Magi Madoka Magica Side Story": "tt9547400",
    "Metallic Rouge": "tt29510641", "Oshi no Ko": "tt21030032", "Re:Monster": "tt31514720",
    "Re:Zero – Starting Life in Another World": "tt5607616", "The Dangers in My Heart": "tt21423786",
    "The Demon Sword Master of Excalibur Academy": "tt15739134", "The Rising of the Shield Hero": "tt9529546",
    "The Weakest Tamer Began a Journey to Pick Up Trash": "tt30644010", "Tiger & Bunny": "tt2061527",
    "Uncle from Another World": "tt15219320", "Undead Unluck": "tt21927720",
    "Why Raeliana Ended Up at the Duke’s Mansion": "tt27484853",
    "Blue Lock: The Movie – Episode Nagi": "tt28671146", "Detective Conan: The Million-dollar Pentagram": "tt31474158",
    "Detective Conan: One-eyed Flashback": "tt35444710",
    "Beavis and Butt-Head Do the Universe": "tt14145426", "Big Mouth": "tt6524350", "Big Tree City": "tt15527362", "Booba": "tt6581428", "Princess Power": "tt22013036",
    "Sharkdog": "tt12211696",
}


# ---------------------------------------------------------------- Daniel: Filmografie (aus den früheren Film-Karten)
DANIEL_TEXT = dict(
    de=dict(h="Daniel Bovolon – Filmografie",
            lede="Originalton am Set, Sounddesign, Mischung und Supervision für Dokumentar-, Kurz- und Werbefilme, "
                 "zwischen Berlin und Südtirol.",
            studios="Orte", count="{n} Titel", link_note="Verlinkte Titel führen zum Film oder zu seinen Credits."),
    it=dict(h="Daniel Bovolon – Filmografia",
            lede="Presa diretta sul set, sound design, mix e supervisione per documentari, cortometraggi e spot, "
                 "tra Berlino e l'Alto Adige.",
            studios="Luoghi", count="{n} titoli", link_note="I titoli con link portano al film o ai suoi crediti."),
    en=dict(h="Daniel Bovolon – Filmography",
            lede="Production sound, sound design, mixing and supervision for documentaries, short films and commercials, "
                 "between Berlin and South Tyrol.",
            studios="Places", count="{n} titles", link_note="Linked titles go to the film or its credits."),
)
DANIEL_PLACES = "Berlin, Bozen / Bolzano, Dresden"
_D = {e["slug"]: e for e in ARCHIV_FILM}
_DLINK = {"tshegl": "https://vimeo.com/1070281135", "wolfhaus": "https://vimeo.com/1063071817",
          "out-of-the-nest": "https://www.crew-united.com/de/Out-of-the-Nest__351577.html",
          "analog": "https://www.youtube.com/watch?v=QZfO0MFYk0E"}
def _d(slug):
    e = _D[slug]
    return dict(t=e["title"], y=e["year"], role=e["role"], url=_DLINK.get(slug))
_PS = T("Originalton", "Presa diretta", "Production sound")
_SDM = T("Sounddesign und Mischung", "Sound design e mix", "Sound design and mix")
def _n(t, y, role, url=None):
    return dict(t=t, y=y, role=role, url=url)
# Quelle: danielbovolon.com/#catalog (Stand 08.12.2026); Threading Pasts (Us, Pasts, Mirrors) als ein Eintrag,
# Muttermal und The Apple Rejecting the Tree je einmal (dort doppelt gelistet).
DANIEL_CREDITS = [
    (T("Sounddesign und Mischung", "Sound design e mix", "Sound design and mix"), [
        _d("threading-pasts"), _d("born-to-live-in-berlin"), _d("one-square"),
        _n("In the Margins", "2026", _SDM),
        _n("Muttermal", "2026", T("Originalton, Sounddesign und Mischung", "Presa diretta, sound design e mix",
                                  "Production sound, sound design and mix")),
        _n("The Deal", "2026", _SDM),
        _d("tshegl"), _d("wolfhaus"),
        _n("Gaza Flashmob", "2025", _SDM),
        _d("out-of-the-nest"), _d("fest")]),
    (T("Originalton am Set", "Presa diretta sul set", "Production sound on set"), [
        _d("ido"), _d("dormiveglia"), _d("analog"),
        _n("Apart", "2026", _PS), _n("Exposure", "2026", _PS),
        _n("The Apple Rejecting the Tree", "2025–2026", _PS),
        _n("Be Safe", "2025", _PS), _n("Fantasia", "2025", _PS), _n("Mit großem K", "2025", _PS),
        _n("Vignette", "2025", _PS), _n("When Hell Freezes Over", "2025", _PS),
        _n("Silent Quake", "2024–2025", _PS), _n("Obsessed", "2024", _PS)]),
]


# ---------------------------------------------------------------- Daniel: weitere Arbeiten (danielbovolon.com/#catalog)
_PROD = T("Produktion", "Produzione", "Production")
_LIB = T("Klangbibliothek", "Libreria di suoni", "Sound library")
_MUDRAL = T("Track von Mudral", "Brano di Mudral", "Track by Mudral")
def _c(slug, cat, year, sort, tone, title, kind, role, place, desc=None):
    e = dict(slug=slug, who="daniel", cat=cat, year=year, sort=sort, tone=tone, title=title, kind=kind, role=role, place=place)
    if desc:
        e["desc"] = desc
    return e
NEW_CARDS = [
    _c("dance-of-fire", "music", "2026", 2026.6, "oxblood", "Dance of Fire",
       T("EP von Mudral, erscheint bei Heidrun Records", "EP di Mudral, in uscita per Heidrun Records", "EP by Mudral, out on Heidrun Records"),
       _PROD, T("Berlin / Alpen", "Berlino / Alpi", "Berlin / Alps")),
    _c("midnight-zone", "music", "2026", 2026.35, "ink", "Midnight Zone", _MUDRAL, _PROD, "Berlin"),
    _c("oseee", "music", "2026", 2026.34, "coal", "Oseee", _MUDRAL, _PROD, "Berlin"),
    _c("larry-the-fridge", "music", "2026", 2026.33, "stone", "Larry the Fridge",
       T("Song von Blind Apex", "Brano di Blind Apex", "Song by Blind Apex"),
       T("Mischung", "Mix", "Mixing"), "Bozen / Bolzano"),
    _c("dqh", "music", "2025", 2025.45, "emerald", "DQH", _MUDRAL, _PROD, "Berlin"),
    _c("to-find-at-all", "music", "2025", 2025.44, "paper", "To Find at All", _MUDRAL, _PROD, "Berlin"),
    _c("charcoal-dreams", "music", "2024", 2024.5, "coal", "Spülmittel – Charcoal Dreams",
       T("Song von Spülmittel", "Brano di Spülmittel", "Song by Spülmittel"),
       T("Schlagzeug und Percussion", "Batteria e percussioni", "Drums and percussion"), "Berlin"),
    _c("what-could-it-be", "music", "2024", 2024.4, "stone", "What Could It Be (Outro)", _MUDRAL, _PROD, "Berlin"),
    _c("fractures", "art", "2026", 2026.04, "coal", "Fractures Vol. 1", _LIB, T("Aufnahme und Sounddesign", "Registrazione e sound design", "Recording and sound design"), "Berlin"),
    _c("glocken", "art", "2026", 2026.03, "oxblood", "Glocken", _LIB, T("Aufnahme und Sounddesign", "Registrazione e sound design", "Recording and sound design"), "Bozen / Bolzano"),
    _c("furor-et-ardor", "art", "2025", 2025.4, "ink", "Furor et Ardor", _LIB, T("Aufnahme und Sounddesign", "Registrazione e sound design", "Recording and sound design"), "Berlin"),
    _c("daydreaming", "art", "2026", 2026.02, "paper", "Daydreaming++",
       T("Klangperformance und Multimedia-Ausstellung", "Performance sonora e mostra multimediale", "Sound performance and multimedia exhibition"),
       T("Klangperformance", "Performance sonora", "Sound performance"), "Zimmer 48, Berlin"),
    _c("ida", "art", "2025", 2025.35, "stone", "Ida",
       T("Klangperformance", "Performance sonora", "Sound performance"),
       T("Klangperformance und Tontechnik", "Performance sonora e tecnica del suono", "Sound performance and sound engineering"),
       "Hosek Contemporary, Berlin"),
    _c("saav-carambolage", "live", "2026", 2026.31, "ink", "SAAV @ Carambolage",
       T("Theater", "Teatro", "Theatre"), T("Ton- und Lichttechnik", "Tecnica del suono e luci", "Sound and lighting engineering"), "Bozen / Bolzano"),
    _c("transart", "live", "2026", 2026.3, "emerald", "Transart Festival",
       T("Festival", "Festival", "Festival"), T("Bühne und PA", "Palco e impianto audio", "Stage and PA"), "Bozen / Bolzano"),
    _c("mudral-parvatinight", "live", "2025", 2025.5, "oxblood", "Mudral – Debut Liveset, Parvatinight",
       T("Elektronisches Liveset", "Live set elettronico", "Electronic live set"), T("Live-Performance", "Live performance", "Live performance"), "Berlin"),
    _c("talkback", "app", "2026", 2026.29, "paper", "Talkback", T("App", "App", "App"), _PROD, "Bozen / Bolzano"),
    _c("wildtrack", "app", "2026", 2026.28, "emerald", "Wildtrack", T("App", "App", "App"), _PROD, "Bozen / Bolzano"),
    _c("understory", "app", "2026", 2026.27, "coal", "Understory", T("App", "App", "App"), _PROD, "Bozen / Bolzano"),
]
CATALOG.extend(NEW_CARDS)
ORDER = [e["slug"] for e in sorted(CATALOG, key=lambda e: -e["sort"])]


# ---------------------------------------------------------------- Reihenfolge: neuestes zuerst
# Aaron: Erscheinungsjahr der Produktion (bei Serien die letzte Staffel; Quelle Wikidata/IMDb, 08.12.2026),
# nicht das Jahr seiner Arbeit. Titel ohne bekanntes Jahr stehen am Ende ihrer Gruppe.
IMDB_YEARS = {"tt10653784": [2023, 2021], "tt15527362": [2022, 2022], "tt1954804": [2017, 2012], "tt4580372": [2018, 2015], "tt6524350": [2025, 2017], "tt5348176": [2023, 2018], "tt9335498": [2022, 2019], "tt8225204": [2018, 2018], "tt3398540": [2020, 2014], "tt9012876": [2023, 2021], "tt7441658": [2021, 2017], "tt9547400": [2022, 2020], "tt10062292": [2023, 2020], "tt12343534": [2026, 2020], "tt12635162": [2023, 2021], "tt15301854": [2024, 2022], "tt10619486": [2021, 2021], "tt12211696": [2023, 2021], "tt15739134": [2023, 2023], "tt22373732": [2022, 2022], "tt21030032": [2026, 2023], "tt15219320": [2023, 2022], "tt31860621": [2024, 2024], "tt2061527": [2011, 2011], "tt30644010": [2024, 2024], "tt27489241": [2023, 2023], "tt21423786": [2026, 2023], "tt21927720": [2024, 2023], "tt29510641": [2024, 2024], "tt31514720": [2024, 2024], "tt2560078": [2023, 2023], "tt14145426": [2022, 2022], "tt11364112": [2022, 2022], "tt19724270": [2022, 2022], "tt16425284": [2023, 2023], "tt14463514": [2023, 2023], "tt23730842": [2023, 2023], "tt22375054": [2023, 2023], "tt31474158": [2024, 2024], "tt14088510": [2024, 2024], "tt18113118": [2024, 2024], "tt26757264": [2024, 2024], "tt19391518": [2026, 2024], "tt28319139": [2025, 2024], "tt28671146": [2024, 2024], "tt28523931": [2024, 2024], "tt15041836": [2024, 2024], "tt32246771": [2025, 2025], "tt33305572": [2026, 2025], "tt35444710": [2025, 2025], "tt27847051": [2026, 2025], "tt34886821": [2026, 2026], "tt0131179": [2025, 1996], "tt4565380": [2023, 2015], "tt6581428": [2014, 2014], "tt9679542": [2025, 2019], "tt9529546": [2025, 2019], "tt5607616": [2024, 2016], "tt9307686": [2025, 2019], "tt13513268": [2021, 2021], "tt10369484": [2023, 2023], "tt17641200": [2022, 2022], "tt22013036": [2023, 2023], "tt31131295": [2024, 2024], "tt27484853": [2023, 2023], "tt30217403": [2025, 2024], "tt27237072": [2025, 2025]}
def _aaron_key(t):
    y = IMDB_YEARS.get(IMDB.get(t), (0, 0))
    return (-y[0], -y[1], t.lower())
CREDITS = [(g, sorted(ts, key=_aaron_key)) for g, ts in CREDITS]
def _ykey(y):
    parts = [int(p) for p in str(y).replace("–", "-").split("-") if p.strip().isdigit()]
    return (-max(parts), -min(parts)) if parts else (0, 0)
DANIEL_CREDITS = [(g, sorted(ts, key=lambda d: _ykey(d["y"]))) for g, ts in DANIEL_CREDITS]
ORDER = [e["slug"] for e in sorted(CATALOG, key=lambda e: (_ykey(e["year"]), -e["sort"]))]
