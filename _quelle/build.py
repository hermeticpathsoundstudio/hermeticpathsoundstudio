#!/usr/bin/env python3
"""Baut die Website von Hermetic Path Sound Studio.

  python3 build.py

Ergebnis:
  dist/     -> fertige Website (6 Seiten x 3 Sprachen), zum Hochladen
  preview/  -> eine einzelne Vorschau-Datei mit allen Seiten

Texte stehen unten im Wörterbuch C, das Aussehen in src/site.css.
"""
import base64, json, math, os, random, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import katalog as K

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")
FONT_DIR = os.path.join(HERE, "npm", "node_modules", "@fontsource-variable")
LOCAL_FONTS = os.path.join(HERE, "fonts")  # im Quellpaket liegen die Schriften hier
BASE_URL = "https://www.hermeticpathsoundstudio.com"
YEAR = "2026"

LANGS = ["de", "it", "en"]
PAGES = ["home", "about", "services", "catalog", "voices", "studio", "contact"]
SLUG = {
    "de": {"home": "index", "about": "ueber-uns", "services": "leistungen", "catalog": "katalog", "voices": "sprecher", "studio": "studio", "contact": "kontakt"},
    "it": {"home": "index", "about": "chi-siamo", "services": "servizi", "catalog": "catalogo", "voices": "speaker", "studio": "studio", "contact": "contatti"},
    "en": {"home": "index", "about": "about", "services": "services", "catalog": "catalogue", "voices": "voices", "studio": "studio", "contact": "contact"},
}
FONTS = [
    ("Cormorant", "normal", "300 700", "100%", "cormorant/files/cormorant-latin-wght-normal.woff2"),
    ("Cormorant", "italic", "300 700", "100%", "cormorant/files/cormorant-latin-wght-italic.woff2"),
    ("Hanken Grotesk", "normal", "100 900", "100%", "hanken-grotesk/files/hanken-grotesk-latin-wght-normal.woff2"),
]

# ---------------------------------------------------------------- Inhalte
C = {}

C["de"] = dict(
    nav=dict(about="Wir", services="Leistungen", voices="Sprecher", studio="Studio", contact="Kontakt"),
    nav_label="Hauptnavigation", lang_label="Sprache", skip="Zum Inhalt springen",
    sub="Sound Studio, Bozen",
    tongues=["Italienisch", "Deutsch", "Englisch"],
    meta=dict(
        home=("Hermetic Path Sound Studio – Audio-Postproduktion und Musik, Bozen",
              "Hermetic Path Sound Studio, Bozen. Audio-Postproduktion für Film, ADR, Sprecher auf Italienisch, Deutsch und Englisch, Musik, Sounddesign und Mischung."),
        services=("Leistungen – Hermetic Path Sound Studio, Bozen",
                  "Film-Tonpostproduktion, ADR, Sprecher, Hörbücher und Podcasts, Sounddesign, Broadcast-Mix nach EBU R128, Musik und Mix."),
        voices=("Sprecher – Hermetic Path Sound Studio, Bozen",
                "Muttersprachliche Sprecher auf Italienisch, Deutsch und Englisch für Werbung, Imagefilme, Dokumentarfilme und TV. Aufnahme und Regie im Studio in Bozen."),
        studio=("Das Studio – Hermetic Path Sound Studio, Bozen",
                "Akustisch behandelter Raum in der Bozner Altstadt für Sprachaufnahmen, ADR, Sounddesign, Produktion und Mischung. Stundenweise, halb- oder ganztags buchbar."),
        contact=("Kontakt – Hermetic Path Sound Studio, Bozen",
                 "Angebot anfragen: Schicken Sie uns Beschreibung, Laufzeit und Abgabetermin. Wir antworten auf Italienisch, Deutsch oder Englisch."),
    ),
    hero=dict(kicker="Tonstudio für Aufnahme und Postproduktion in der Bozner Altstadt",
              lede="Audio-Postproduktion für Film, ADR, Sprachaufnahmen, Musik und Sounddesign. Wir arbeiten auf Italienisch, Deutsch und Englisch.",
              cta1="Kontakt", cta2="Sprecher anhören"),
    home=dict(
        fields_h="Was wir für Ihre Produktion tun",
        fields=[("film", "Film", "Tonpostproduktion von A bis Z und ADR."),
                ("voice", "Stimme", "Muttersprachliche Sprecher, Hörbücher und Podcasts."),
                ("sound", "Sound", "Sounddesign, Foley und Soundscapes."),
                ("broadcast", "Broadcast", "Restaurierung und Mischung nach EBU R128."),
                ("music", "Musik", "Musik, Lizenzen, Produktion und Mix.")],
        fields_link="Alle Leistungen ansehen",
        lang_h="Das dreisprachige Tonstudio",
        about_h="Zwei Toningenieure, zurück aus Berlin", about_link="Mehr über uns",
        clients_h="Für wen wir arbeiten",
        studio_h="Ein Raum in der Bozner Altstadt", studio_link="Das Studio ansehen",
    ),
    lang_text="In Südtirol erscheinen viele Produktionen in zwei oder drei Sprachen. Die Stimmen auf Italienisch, Deutsch und Englisch nehmen wir direkt im Studio auf, führen Regie, schneiden sie und kümmern uns rund um die Welt des Tons.",
    clients=["Film", "Theater", "Werbung", "TV und Radio", "Hörbuchverlage", "Museen", "Musiker"],
    services=dict(
        h="Leistungen",
        intro="Von der ersten Aufnahme bis zum sendefertigen Master: Ton für Film, Stimme, Musik und Broadcast.",
        groups=[
            ("film", "Film", [
                ("Film-Tonpostproduktion", "Von A bis Z: Dialogschnitt, Sounddesign, Foley, Premix und Endmischung, mit Lieferung von Stems und IT-Band (M&amp;E)."),
                ("ADR", "Take- und Timecode-Verwaltung, mischfertiger Schnitt."),
            ]),
            ("voice", "Stimme", [
                ("Sprecher auf Italienisch, Deutsch und Englisch", "Muttersprachliche Stimmen für Werbung, Imagefilme, Dokumentarfilme, Radio und TV. Hörproben finden Sie im Bereich {voices}."),
                ("Sprache, Hörbücher, Podcasts", "Studiosessions mit Toningenieur/en: Sprachaufnahmen, Hörbücher und Podcasts, Schnitt und Lieferung nach den Vorgaben der Plattformen."),
            ]),
            ("sound", "Sound", [
                ("Sounddesign und Foley", "Atmos, Effekte und Foley für Film, Kurzfilm, Werbung und Installationen."),
                ("Soundscapes und Installationen", "Klanglandschaften und Kompositionen für Museen, Ausstellungen, multimedialen und audiovisuellen Projekten."),
            ]),
            ("broadcast", "Broadcast", [
                ("Restaurierung und Broadcast-Mix", "Entfernen von Rauschen, Klicks und Störgeräuschen, Pegelung und Mischung für TV, Radio und Web nach EBU R128."),
            ]),
            ("music", "Musik", [
                ("Musik und Lizenzen", "Filmmusik und maßgeschneiderte Kompositionen, auch exklusiv, oder Stücke aus unserem Katalog mit nicht-exklusiver Lizenz für TV, Werbung und Film."),
                ("Produktion und Mix", "Gesangsaufnahme und Tuning, Mehrspurmischung für Streaming, CD und Broadcast – vom Schnitt bis zur fertigen Mischung."),
                ("Produktionsbegleitung", "Musikproduktion gemeinsam mit Künstlerinnen und Künstlern sowie Produktionsassistenz – für alle, die keinen eigenen Raum oder keine eigene Technik haben."),
            ]),
            ("teaching", "Unterricht", [
                ("Kurse in Audio und Musikproduktion", "Unterricht in Tontechnik und Musikproduktion, direkt im Studio."),
            ]),
        ],
        how=[("Lieferung", "WAV 24 Bit / 48 kHz, Stereo und Surround Mischung (5.1 und 7.1). Stems und M&amp;E; Broadcast-Mischungen nach EBU R128 auf Anfrage."),
             ("Musik", "Die Rechte an der Musik bleiben beim Studio; die Nutzung regelt eine schriftliche Lizenz: Produktion, Kanäle, Gebiet, Dauer, Exklusivität.")],
    ),
    voices=dict(
        h="Sprecher",
        intro="Muttersprachliche Stimmen auf Italienisch, Deutsch und Englisch, aufgenommen und geführt in unserem Studio. Hören Sie in die Demos und treten Sie mit uns in Kontakt.",
        filter_label="Sprachfilter", all="Alle",
        list_h="Stimmen nach Sprache",
        for_h="Wofür Sie unsere Stimmen buchen",
        for_p="Muttersprachliche Stimmen für Werbung, Imagefilme, Dokumentarfilme und TV.",
    ),
    studio=dict(
        h="Das Studio",
        p1="Das Studio liegt in der Bozner Altstadt. Der Raum ist akustisch behandelt und für Sprachaufnahmen, ADR, Sounddesign, Produktion und Mischung gefertigt.",
        p2="Das Setup ist modular: Film, Musik und Sprache arbeiten im selben Raum.",
        p3="Aufnahme und Regie teilen sich einen Raum: Stimme, Regie und Technik arbeiten direkt zusammen.",
        uses_h="Wofür der Raum ausgelegt ist",
        uses=["Sprachaufnahmen", "ADR", "Film-Postproduktion", "Sounddesign", "Musikproduktion", "Mischung"],
        specs_h="Abhöre",
        specs=[("Hauptabhöre", "Yamaha HS8", ""), ("Zweitabhöre", "IK iLoud Micro Monitor", "")],
        book_link="Termin anfragen",
        where_h="Lage", where_p="Bozner Altstadt, 39100 Bozen, Südtirol.",
    ),
    contact=dict(
        h="Sprechen wir über Ihr Projekt",
        email="E-Mail", where="Wo", addr="Altstadt, 39100 Bozen", langs="Sprachen", langs_v="Italienisch, Deutsch, Englisch",
        btn="In Kontakt treten",
    ),
    cta=dict(h="Sprechen wir über Ihr Projekt", btn="In Kontakt treten"),
    foot=dict(tag="Tonstudio für Aufnahme und Postproduktion in der Bozner Altstadt.", pages="Seiten", contact="Kontakt", home="Startseite",
              addr="Altstadt, 39100 Bozen"),
)

C["it"] = dict(
    nav=dict(about="Noi", services="Servizi", voices="Speaker", studio="Studio", contact="Contatti"),
    nav_label="Navigazione principale", lang_label="Lingua", skip="Vai al contenuto",
    sub="Sound Studio, Bolzano",
    tongues=["Italiano", "Tedesco", "Inglese"],
    meta=dict(
        home=("Hermetic Path Sound Studio – Post-produzione audio e musica, Bolzano",
              "Hermetic Path Sound Studio, Bolzano. Post-produzione audio per film, ADR, speaker in italiano, tedesco e inglese, musica, sound design e mix."),
        services=("Servizi – Hermetic Path Sound Studio, Bolzano",
                  "Post audio film, ADR, speaker, audiolibri e podcast, sound design, mix broadcast EBU R128, musica e mix."),
        voices=("Speaker – Hermetic Path Sound Studio, Bolzano",
                "Speaker madrelingua in italiano, tedesco e inglese per spot, video istituzionali, documentari e TV. Registrazione e direzione nello studio di Bolzano."),
        studio=("Lo studio – Hermetic Path Sound Studio, Bolzano",
                "Sala trattata acusticamente nel centro storico di Bolzano per registrazione voce, ADR, sound design, produzione e mix. Prenotabile a ore, mezza giornata o giornata intera."),
        contact=("Contatti – Hermetic Path Sound Studio, Bolzano",
                 "Richiedi un preventivo: mandaci descrizione, durata e data di consegna. Rispondiamo in italiano, tedesco o inglese."),
    ),
    hero=dict(kicker="Studio di registrazione e post-produzione nel centro storico di Bolzano",
              lede="Post-produzione audio per film, ADR, voci, musica e sound design. Lavoriamo in italiano, tedesco e inglese.",
              cta1="Contatti", cta2="Ascolta gli speaker"),
    home=dict(
        fields_h="Cosa facciamo per la tua produzione",
        fields=[("film", "Film", "Post-produzione audio dalla A alla Z e ADR."),
                ("voice", "Voce", "Speaker madrelingua, audiolibri e podcast."),
                ("sound", "Suono", "Sound design, Foley e paesaggi sonori."),
                ("broadcast", "Broadcast", "Restauro e mix conformi a EBU R128."),
                ("music", "Musica", "Musica, licenze, produzione e mix.")],
        fields_link="Vedi tutti i servizi",
        lang_h="Lo studio trilingue",
        about_h="Due tecnici del suono, di ritorno da Berlino", about_link="Scopri chi siamo",
        clients_h="Per chi lavoriamo",
        studio_h="Una sala nel centro storico di Bolzano", studio_link="Scopri lo studio",
    ),
    lang_text="In Alto Adige molte produzioni escono in due o tre lingue. Registriamo le voci in italiano, tedesco e inglese direttamente in studio, le dirigiamo, le montiamo e ci occupiamo di tutto ciò che riguarda il suono.",
    clients=["Cinema", "Teatro", "Pubblicità", "TV e radio", "Editoria audio", "Musei", "Musicisti"],
    services=dict(
        h="Servizi",
        intro="Dalla prima registrazione al master pronto per la messa in onda: audio per film, voce, musica e broadcast.",
        groups=[
            ("film", "Film", [
                ("Post audio film", "Dalla A alla Z: montaggio dialoghi, sound design, Foley, premix e mix finale, con consegna di stem e M&amp;E."),
                ("ADR", "Gestione di take e timecode, edit pronto per il mix."),
            ]),
            ("voice", "Voce", [
                ("Speaker in italiano, tedesco e inglese", "Voci madrelingua per spot, video istituzionali, documentari, radio e TV. Ascolta i demo nella sezione {voices}."),
                ("Voce, audiolibri e podcast", "Sessioni in studio con fonico/i: registrazione voce, audiolibri e podcast, editing e consegna secondo le specifiche delle piattaforme."),
            ]),
            ("sound", "Suono", [
                ("Sound design e Foley", "Ambienti, effetti e Foley per film, cortometraggi, spot pubblicitari e installazioni."),
                ("Paesaggi sonori e installazioni", "Paesaggi sonori e composizioni per musei, mostre, progetti multimediali e audiovisivi."),
            ]),
            ("broadcast", "Broadcast", [
                ("Restauro e mix broadcast", "Pulizia di rumori, fruscii e click, livellamento e mix per TV, radio e web, conforme a EBU R128."),
            ]),
            ("music", "Musica", [
                ("Musica e licenze", "Colonne sonore e musica su misura, anche in esclusiva, oppure brani del nostro catalogo con licenza non esclusiva per TV, spot e film."),
                ("Produzione e mix", "Registrazione voce e tuning, mix multitraccia per streaming, CD e broadcast, dall'editing al mix finale."),
                ("Affiancamento in produzione", "Produzione musicale insieme agli artisti e assistenza alla produzione, per chi non ha uno spazio proprio o le competenze tecniche."),
            ]),
            ("teaching", "Formazione", [
                ("Corsi di audio e produzione musicale", "Lezioni di tecnica del suono e produzione musicale, direttamente in studio."),
            ]),
        ],
        how=[("Consegna", "WAV 24 bit / 48 kHz, mix stereo e surround (5.1 e 7.1). Stem e M&amp;E; mix broadcast conformi a EBU R128 su richiesta."),
             ("Musica", "I diritti sui brani restano allo studio; l'uso è regolato da una licenza scritta: produzione, canali, territorio, durata, esclusiva.")],
    ),
    voices=dict(
        h="Speaker",
        intro="Voci madrelingua italiane, tedesche e inglesi, registrate e dirette nel nostro studio. Ascolta i demo e mettiti in contatto con noi.",
        filter_label="Filtro lingua", all="Tutti",
        list_h="Voci per lingua",
        for_h="Per cosa puoi prenotare le nostre voci",
        for_p="Voci madrelingua per spot, video istituzionali, documentari e TV.",
    ),
    studio=dict(
        h="Lo studio",
        p1="Lo studio si trova nel centro storico di Bolzano. La sala è trattata acusticamente ed è allestita per registrazione voce, ADR, sound design, produzione e mix.",
        p2="Il setup è modulare: film, musica e voce lavorano nella stessa stanza.",
        p3="Ripresa e regia condividono la stessa sala: voce, direzione e tecnica lavorano fianco a fianco.",
        uses_h="Per cosa è pensata la sala",
        uses=["Registrazione voce", "ADR", "Post-produzione film", "Sound design", "Produzione musicale", "Mix"],
        specs_h="Ascolto",
        specs=[("Ascolto principale", "Yamaha HS8", ""), ("Ascolto secondario", "IK iLoud Micro Monitor", "")],
        book_link="Richiedi una sessione",
        where_h="Dove siamo", where_p="Centro storico di Bolzano, 39100 Bolzano, Alto Adige.",
    ),
    contact=dict(
        h="Parliamo del progetto",
        email="Email", where="Dove", addr="Centro storico, 39100 Bolzano", langs="Lingue", langs_v="Italiano, tedesco, inglese",
        btn="Contattaci",
    ),
    cta=dict(h="Parliamo del progetto", btn="Contattaci"),
    foot=dict(tag="Studio di registrazione e post-produzione nel centro storico di Bolzano.", pages="Pagine", contact="Contatti", home="Home",
              addr="Centro storico, 39100 Bolzano"),
)

C["en"] = dict(
    nav=dict(about="Us", services="Services", voices="Voices", studio="Studio", contact="Contact"),
    nav_label="Main navigation", lang_label="Language", skip="Skip to content",
    sub="Sound Studio, Bolzano",
    tongues=["Italian", "German", "English"],
    meta=dict(
        home=("Hermetic Path Sound Studio – Audio post-production and music, Bolzano",
              "Hermetic Path Sound Studio, Bolzano. Audio post-production for film, ADR, voice talent in Italian, German and English, music, sound design and mixing."),
        services=("Services – Hermetic Path Sound Studio, Bolzano",
                  "Film audio post, ADR, voice talent, audiobooks and podcasts, sound design, broadcast mixes to EBU R128, music and mixing."),
        voices=("Voices – Hermetic Path Sound Studio, Bolzano",
                "Native voice talent in Italian, German and English for commercials, corporate films, documentaries and TV. Recorded and directed in our Bolzano studio."),
        studio=("The studio – Hermetic Path Sound Studio, Bolzano",
                "An acoustically treated room in Bolzano's old town for voice recording, ADR, sound design, production and mixing. Book by the hour, half day or full day."),
        contact=("Contact – Hermetic Path Sound Studio, Bolzano",
                 "Request a quote: send us a description, the running time and the delivery date. We reply in Italian, German or English."),
    ),
    hero=dict(kicker="Recording and post-production studio in Bolzano's old town",
              lede="Audio post-production for film, ADR, voice, music and sound design. We work in Italian, German and English.",
              cta1="Contact", cta2="Listen to the voices"),
    home=dict(
        fields_h="What we do for your production",
        fields=[("film", "Film", "Audio post from start to finish and ADR."),
                ("voice", "Voice", "Native voice talent, audiobooks and podcasts."),
                ("sound", "Sound", "Sound design, Foley and soundscapes."),
                ("broadcast", "Broadcast", "Restoration and mixes to EBU R128."),
                ("music", "Music", "Music, licensing, production and mixing.")],
        fields_link="See all services",
        lang_h="The trilingual studio",
        about_h="Two sound engineers, back from Berlin", about_link="More about us",
        clients_h="Who we work for",
        studio_h="A room in Bolzano's old town", studio_link="See the studio",
    ),
    lang_text="In South Tyrol many productions are released in two or three languages. We record voices in Italian, German and English right here in the studio, direct and edit them, and take care of everything to do with sound.",
    clients=["Cinema", "Theatre", "Advertising", "TV and radio", "Audio publishing", "Museums", "Musicians"],
    services=dict(
        h="Services",
        intro="From the first recording to a broadcast-ready master: sound for film, voice, music and broadcast.",
        groups=[
            ("film", "Film", [
                ("Film audio post", "End to end: dialogue editing, sound design, Foley, premix and final mix, with stems and M&amp;E delivered."),
                ("ADR", "Take and timecode management, edit ready for the mix."),
            ]),
            ("voice", "Voice", [
                ("Voice talent in Italian, German and English", "Native voices for commercials, corporate films, documentaries, radio and TV. Listen to the demos in the {voices} section."),
                ("Voice, audiobooks, podcasts", "Studio sessions with one or more engineers: voice recording, audiobooks and podcasts, editing and delivery to platform specs."),
            ]),
            ("sound", "Sound", [
                ("Sound design and Foley", "Ambiences, effects and Foley for film, shorts, commercials and installations."),
                ("Soundscapes and installations", "Soundscapes and compositions for museums, exhibitions, multimedia and audiovisual projects."),
            ]),
            ("broadcast", "Broadcast", [
                ("Restoration and broadcast mix", "Removal of noise, hiss and clicks, levelling and mixing for TV, radio and web, compliant with EBU R128."),
            ]),
            ("music", "Music", [
                ("Music and licensing", "Scores and bespoke music, exclusive if needed, or tracks from our catalogue under a non-exclusive licence for TV, ads and film."),
                ("Production and mix", "Vocal recording and tuning, multitrack mixing for streaming, CD and broadcast, from editing to the final mix."),
                ("Production support", "Music production alongside artists, and production assistance for anyone without their own room or technical know-how."),
            ]),
            ("teaching", "Teaching", [
                ("Audio and music production courses", "Lessons in audio engineering and music production, right here in the studio."),
            ]),
        ],
        how=[("Delivery", "WAV 24-bit / 48 kHz, stereo and surround mixes (5.1 and 7.1). Stems and M&amp;E; broadcast mixes to EBU R128 on request."),
             ("Music", "The studio keeps the rights to the music; use is set out in a written licence: production, channels, territory, term, exclusivity.")],
    ),
    voices=dict(
        h="Voices",
        intro="Native Italian, German and English voices, recorded and directed in our studio. Listen to the demos and get in touch with us.",
        filter_label="Language filter", all="All",
        list_h="Voices by language",
        for_h="What you can book our voices for",
        for_p="Native voices for commercials, corporate films, documentaries and TV.",
    ),
    studio=dict(
        h="The studio",
        p1="The studio is in Bolzano's old town. The room is acoustically treated and built for voice recording, ADR, sound design, production and mixing.",
        p2="The setup is modular: film, music and voice all work in the same room.",
        p3="Recording and control share one room, so voice, direction and engineering work side by side.",
        uses_h="What the room is built for",
        uses=["Voice recording", "ADR", "Film post-production", "Sound design", "Music production", "Mixing"],
        specs_h="Monitoring",
        specs=[("Main monitors", "Yamaha HS8", ""), ("Secondary monitors", "IK iLoud Micro Monitor", "")],
        book_link="Request a session",
        where_h="Where we are", where_p="Bolzano old town, 39100 Bolzano, South Tyrol, Italy.",
    ),
    contact=dict(
        h="Let's talk about your project",
        email="Email", where="Where", addr="Old town, 39100 Bolzano, Italy", langs="Languages", langs_v="Italian, German, English",
        btn="Get in touch",
    ),
    cta=dict(h="Let's talk about your project", btn="Get in touch"),
    foot=dict(tag="Recording and post-production studio in Bolzano's old town.", pages="Pages", contact="Contact", home="Home",
              addr="Old town, 39100 Bolzano, Italy"),
)

# ---------------------------------------------------------------- Personen (Über uns)
# Bios und Credits je Sprache. Filmtitel bleiben im Original.

FESTIVALS_DANIEL = ["Sweden Film Awards", "Luleå International Film Festival", "Atlanta Documentary Film Festival",
                    "Filmfestival Münster", "99Fire Films", "Clones Film Festival"]
STUDIOS_AARON = ["VSI Berlin", "Iyuno-SDI", "Oxygen Sound Studio", "K13 Studios", "TV Synchron", "RRP Media", "GLS München"]
PLATFORMS_AARON = ["Netflix", "Prime Video", "Disney+", "Crunchyroll", "Sony Pictures", "MUBI"]


def daniel_credits(r):
    """r: Rollenbezeichnungen der jeweiligen Sprache. Neueste zuerst."""
    return [
        ("Threading Pasts", "Thaís Mancini", "2026", r["sdms"], ""),
        ("TSHEGL", "Philipp Silbernagl", "2025", r["sd"], r["muenster"]),
        ("Wolfhaus", "Bocek Visual Storytelling", "2025", r["sd"], r["commercial"]),
    ]


def aaron_credits(t):
    return [
        ("La Grazia", "Paolo Sorrentino", "2025", "MUBI", t["grazia"]),
        (t["conan"], "Katsuya Shigehara", "2025", "Crunchyroll, Sony Pictures", ""),
        ("Bring Her Back", "Danny & Michael Philippou", "2025", "Sony Pictures", ""),
    ]


ABOUT = {}

ABOUT["de"] = dict(
    h="Über uns",
    intro="Hermetic Path entsteht aus Aaron Giaiers Atelier Neun und der Arbeit von Daniel Bovolon. Beide stammen aus Bozen und haben in Berlin Audio studiert und von der Aufnahme, Produktion, Postproduktion, Komposition, bis in die Mischung jährliche Erfahrung gesammelt: Aaron in den großen Synchronstudios, Musiker und Toningenieur, Daniel, Toingenieur, am Filmset, im Tonstudio und auf der Bühne. Zurück in Südtirol betreiben sie ein professionelles Studio für lokale und internationale Produktionen.",
    cols=dict(title="Titel", director="Regie", year="Jahr", role="Rolle", release="Verleih", note="Hinweis"),
    people=[
        dict(key="daniel", name="Daniel Bovolon", initials="DB",
             role="Toningenieur, Production Sound Mixer, Sound Design und Mix, Mixing Engineer, Film Sound Supervisor, Field Recordist, Schlagzeuger, Musikproduzent",
             short="Filmton, Aufnahme, Sounddesign",
             bio=[
                 "Daniel ist in Bozen geboren und lebt dort, nachdem er sich auf Ton spezialisiert hat. In Berlin hat er am Catalyst Institute for Creative Arts and Technology Creative Audio Production & Sound Engineering studiert, ausgebildet im Funkhaus Nalepastraße, und 2026 mit First Class Honours abgeschlossen, nominiert für das beste Abschlussprojekt.",
                 "Derzeit ist sein Schwerpunkt der Filmton, vom Originalton am Set bis zur Mischung. Als Production Sound Mixer, Sound Designer, Mixing Engineer und Supervisor hat er verschiedensten Spiel-, Dokumentar- und Werbefilmen mitgewirkt. Mehrere davon liefen auf internationalen Festivals, darunter die Sweden Film Awards, das Luleå International Film Festival, das Atlanta Documentary Film Festival und das Filmfestival Münster, und im lokalen Rundfunk wie Rai Südtirol.",
                 "Im Funkhaus Berlin hat er Ensembles wie das Exira String Quartet und das Julius Heimann Quartet aufgenommen und mischt sie, an SSL- und Trident-Pulten im Funkhaus. Als Klangkünstler arbeitet er mit der Wahrnehmung, Psychoakustik: Seine 60-minütige Raumkomposition Anything That Moves wurde in der Galerie Zimmer 48 in Berlin uraufgeführt, und erstellt konzeptgebundene Klangarchive für Film und Klangforschung.",
                 "Zurück in Südtirol arbeitet er außerdem als Techniker für Ton, Licht und Bühne, unter anderem für das Transart Festival.",
             ],
             lists=[("Festivals", FESTIVALS_DANIEL),
                    ("Aufnahme und Mischung", ["Exira String Quartet", "Julius Heimann Quartet", "Funkhaus Berlin"]),
                    ("Klangkunst", ["Anything That Moves, Zimmer 48", "Ida, Hosek Contemporary", "Mudral Liveset"])],
             credits_h="Zuletzt:",
             credits=daniel_credits(dict(sd="Sound Design", sdm="Sound Design, Mischung", sdms="Sound Design, Mischung, Supervision",
                                         pssdm="Originalton, Sound Design, Mischung", ps="Originalton",
                                         muenster="Filmfestival Münster 2025, nominiert", commercial="Werbefilm"))),
        dict(key="aaron", name="Aaron Giaier", initials="AG",
             role="Synchronschnitt, ADR, Filmpostproduktion, Record Label Owner, Music Producer, Live Performer",
             short="Synchronschnitt, ADR, Postproduktion",
             bio=[
                 "Aaron Giaier ist in Bozen geboren und hat am Catalyst Institute for Creative Arts and Technology in Berlin Audio- und Medienproduktion studiert. Seit 2019 arbeitet er als Cutter in der deutschen Synchronbranche, im Schnitt, beim Taken und im Feinschnitt: dort, wo Bild, Stimme und Timecode bis aufs Frame zusammenpassen müssen.",
                 "Er war für einige der wichtigsten Synchronstudios Deutschlands tätig, darunter VSI Berlin, Iyuno-SDI, Oxygen Sound Studio, K13 Studios und TV Synchron. Begonnen hat er mit Anime-Serien für Crunchyroll, es folgten Produktionen für Netflix, Prime Video, Disney+ und Sony. Insgesamt sind es 126 internationale Streaming-, TV- und Kinoproduktionen.",
                 "Heute liegt sein Schwerpunkt auf der großen Leinwand. Zu seinen jüngsten Kinoarbeiten gehört La Grazia von Paolo Sorrentino, der Eröffnungsfilm der Filmfestspiele von Venedig 2025, für den Toni Servillo die Coppa Volpi als bester Darsteller erhielt.",
                 "Als Produzent und Gründer des Labels The Nine Records bringt er dieselbe Genauigkeit in die Musik: Aufnahme und Mischung, mit Hardware-Synthesizern, Drum Machines und analogem Outboard.",
             ],
             lists=[("Synchronstudios", STUDIOS_AARON), ("Plattformen und Verleiher", PLATFORMS_AARON),
                    ("Musik", ["The Nine Records"])],
             credits_h="Kinoproduktionen, zuletzt",
             credits=aaron_credits(dict(conan="Detektiv Conan: Der Flashback des Einäugigen",
                                        grazia="Eröffnungsfilm Venedig 2025, Coppa Volpi für Toni Servillo"))),
    ],
)

ABOUT["it"] = dict(
    h="Chi siamo",
    intro="Hermetic Path nasce dall'unione dell'Atelier Neun di Aaron Giaier con il lavoro di Daniel Bovolon. Entrambi vengono da Bolzano, hanno studiato audio a Berlino e lì hanno maturato anni di esperienza, dalla registrazione alla produzione, dalla post-produzione e composizione fino al mix: Aaron nei grandi studi di doppiaggio, come musicista e tecnico del suono; Daniel come tecnico del suono, sul set, in studio e sul palco. Tornati in Alto Adige, gestiscono uno studio professionale al servizio delle produzioni locali e internazionali.",
    cols=dict(title="Titolo", director="Regia", year="Anno", role="Ruolo", release="Distribuzione", note="Nota"),
    people=[
        dict(key="daniel", name="Daniel Bovolon", initials="DB",
             role="Tecnico del suono, fonico di presa diretta, sound design e mix, mixing engineer, film sound supervisor, field recordist, batterista, produttore musicale",
             short="Suono per il cinema, registrazione, sound design",
             bio=[
                 "Daniel è nato a Bolzano, dove vive dopo essersi specializzato nel suono. A Berlino ha studiato Creative Audio Production & Sound Engineering al Catalyst Institute for Creative Arts and Technology, formandosi al Funkhaus Nalepastraße, e nel 2026 si è laureato con First Class Honours e una nomination per il miglior progetto finale.",
                 "Attualmente il suo campo principale è il suono per il cinema, dalla presa diretta al mix. Come fonico di presa diretta, sound designer, mixing engineer e supervisore ha lavorato a numerosi film di finzione, documentari e spot. Diversi sono stati presentati in festival internazionali, tra cui Sweden Film Awards, Luleå International Film Festival, Atlanta Documentary Film Festival e Filmfestival Münster, e trasmessi da emittenti locali come Rai Südtirol.",
                 "Al Funkhaus di Berlino ha registrato ensemble come l'Exira String Quartet e il Julius Heimann Quartet e li mixa su banchi SSL e Trident. Come artista sonoro lavora con la percezione e la psicoacustica: la sua composizione spaziale di 60 minuti Anything That Moves è stata presentata in prima alla Galerie Zimmer 48 di Berlino, e crea archivi sonori legati a un concetto per il cinema e la ricerca sonora.",
                 "Tornato in Alto Adige, lavora anche come tecnico audio, luci e palco, tra l'altro per Transart Festival.",
             ],
             lists=[("Festival", FESTIVALS_DANIEL),
                    ("Registrazione e mix", ["Exira String Quartet", "Julius Heimann Quartet", "Funkhaus Berlin"]),
                    ("Arte sonora", ["Anything That Moves, Zimmer 48", "Ida, Hosek Contemporary", "Mudral Liveset"])],
             credits_h="Lavori recenti:",
             credits=daniel_credits(dict(sd="Sound design", sdm="Sound design, mix", sdms="Sound design, mix, supervisione",
                                         pssdm="Presa diretta, sound design, mix", ps="Presa diretta",
                                         muenster="Filmfestival Münster 2025, nomination", commercial="Spot"))),
        dict(key="aaron", name="Aaron Giaier", initials="AG",
             role="Montaggio per il doppiaggio, ADR, post-produzione film, titolare di etichetta discografica, produttore musicale, live performer",
             short="Montaggio doppiaggio, ADR, post-produzione",
             bio=[
                 "Aaron Giaier è nato a Bolzano e ha studiato produzione audio e media al Catalyst Institute for Creative Arts and Technology di Berlino. Dal 2019 lavora come montatore nel doppiaggio tedesco, tra montaggio, taking e rifinitura: là dove immagine, voce e timecode devono combaciare al fotogramma.",
                 "Ha lavorato per alcuni dei principali studi di doppiaggio in Germania, tra cui VSI Berlin, Iyuno-SDI, Oxygen Sound Studio, K13 Studios e TV Synchron. Ha iniziato con le serie anime per Crunchyroll; sono seguite produzioni per Netflix, Prime Video, Disney+ e Sony. In tutto sono 126 produzioni internazionali per streaming, TV e cinema.",
                 "Oggi il suo lavoro si concentra sul grande schermo. Tra i suoi lavori più recenti per il cinema c'è La Grazia di Paolo Sorrentino, film d'apertura della Mostra di Venezia 2025, che è valso a Toni Servillo la Coppa Volpi come miglior attore.",
                 "Come produttore e fondatore dell'etichetta The Nine Records porta la stessa precisione nella musica: registrazione e mix, con sintetizzatori hardware, drum machine e outboard analogico.",
             ],
             lists=[("Studi di doppiaggio", STUDIOS_AARON), ("Piattaforme e distributori", PLATFORMS_AARON),
                    ("Musica", ["The Nine Records"])],
             credits_h="Cinema, lavori recenti",
             credits=aaron_credits(dict(conan="Detective Conan: One-Eyed Flashback",
                                        grazia="Film d'apertura Venezia 2025, Coppa Volpi a Toni Servillo"))),
    ],
)

ABOUT["en"] = dict(
    h="About us",
    intro="Hermetic Path brings together Aaron Giaier's Atelier Neun and the work of Daniel Bovolon. Both are from Bolzano, studied audio in Berlin and gained years of experience there, from recording, production, post-production and composition through to mixing: Aaron in the major dubbing studios, as a musician and sound engineer; Daniel as a sound engineer, on set, in the studio and on the stage. Back in South Tyrol, they run a professional studio for local and international productions.",
    cols=dict(title="Title", director="Director", year="Year", role="Role", release="Distributor", note="Note"),
    people=[
        dict(key="daniel", name="Daniel Bovolon", initials="DB",
             role="Sound engineer, production sound mixer, sound design and mix, mixing engineer, film sound supervisor, field recordist, drummer, music producer",
             short="Film sound, recording, sound design",
             bio=[
                 "Daniel was born and lives in Bolzano after specializing in sound. In Berlin he studied Creative Audio Production & Sound Engineering at the Catalyst Institute for Creative Arts and Technology, trained at Funkhaus Nalepastraße, and graduated in 2026 with First Class Honours and a nomination for best final project.",
                 "Currently, his main field is film sound, from location recording to the final mix. As production sound mixer, sound designer, mixing engineer and supervisor he has worked on a wide range of fiction films, documentaries and commercials. Several of them screened at international festivals, including the Sweden Film Awards, Luleå International Film Festival, Atlanta Documentary Film Festival and Filmfestival Münster, and were broadcast by local outlets such as Rai Südtirol.",
                 "At Funkhaus Berlin he has recorded ensembles such as the Exira String Quartet and the Julius Heimann Quartet and mixes them on SSL and Trident consoles. As a sound artist he works with perception and psychoacoustics: his 60-minute spatial composition Anything That Moves premiered at Galerie Zimmer 48 in Berlin, and he creates concept-based sound archives for film and sound research.",
                 "Back in South Tyrol he also works as a sound, lighting and stage technician, including for Transart Festival.",
             ],
             lists=[("Festivals", FESTIVALS_DANIEL),
                    ("Recording and mixing", ["Exira String Quartet", "Julius Heimann Quartet", "Funkhaus Berlin"]),
                    ("Sound art", ["Anything That Moves, Zimmer 48", "Ida, Hosek Contemporary", "Mudral Liveset"])],
             credits_h="Recent work:",
             credits=daniel_credits(dict(sd="Sound design", sdm="Sound design, mix", sdms="Sound design, mix, supervision",
                                         pssdm="Production sound, sound design, mix", ps="Production sound",
                                         muenster="Filmfestival Münster 2025, nominated", commercial="Commercial"))),
        dict(key="aaron", name="Aaron Giaier", initials="AG",
             role="Dubbing editor, ADR, film post-production, record label owner, music producer, live performer",
             short="Dubbing editing, ADR, post-production",
             bio=[
                 "Aaron Giaier was born in Bolzano and studied audio and media production at the Catalyst Institute for Creative Arts and Technology in Berlin. Since 2019 he has worked as an editor in German dubbing, cutting, taking and fine-editing: where picture, voice and timecode have to line up to the frame.",
                 "He has worked for some of Germany's leading dubbing studios, including VSI Berlin, Iyuno-SDI, Oxygen Sound Studio, K13 Studios and TV Synchron. He started with anime series for Crunchyroll, followed by productions for Netflix, Prime Video, Disney+ and Sony: 126 international streaming, TV and cinema productions in all.",
                 "Today his focus is the big screen. His most recent cinema work includes Paolo Sorrentino's La Grazia, the opening film of the 2025 Venice Film Festival, which won Toni Servillo the Volpi Cup for Best Actor.",
                 "As a producer and founder of the label The Nine Records, he brings the same precision to music: recording and mixing with hardware synthesizers, drum machines and analogue outboard.",
             ],
             lists=[("Dubbing studios", STUDIOS_AARON), ("Platforms and distributors", PLATFORMS_AARON),
                    ("Music", ["The Nine Records"])],
             credits_h="Recent cinema work",
             credits=aaron_credits(dict(conan="Detective Conan: One-Eyed Flashback",
                                        grazia="Opening film, Venice 2025; Volpi Cup for Toni Servillo"))),
    ],
)

for _l in ABOUT:
    C[_l]["about"] = ABOUT[_l]
    C[_l]["nav"]["catalog"] = K.LABELS[_l]["nav"]
    C[_l]["meta"]["catalog"] = K.LABELS[_l]["meta"]
    C[_l]["cat"] = K.LABELS[_l]
    C[_l]["about"]["people"].sort(key=lambda p: p["key"] != "aaron")  # Aaron zuerst, dann Daniel
C["de"]["meta"]["about"] = ("Über uns – Hermetic Path Sound Studio, Bozen",
    "Daniel Bovolon und Aaron Giaier: Filmton, Sounddesign, ADR und Postproduktion für Kino, Streaming und Festivals – aus Berlin zurück in Bozen.")
C["it"]["meta"]["about"] = ("Chi siamo – Hermetic Path Sound Studio, Bolzano",
    "Daniel Bovolon e Aaron Giaier: suono per il cinema, sound design, ADR e post-produzione per cinema, streaming e festival, da Berlino a Bolzano.")
C["en"]["meta"]["about"] = ("About – Hermetic Path Sound Studio, Bolzano",
    "Daniel Bovolon and Aaron Giaier: film sound, sound design, ADR and post-production for cinema, streaming and festivals, from Berlin back to Bolzano.")


# ---------------------------------------------------------------- Grafik
def spiral_path(turns=2.3, r0=7.0, r1=44.0, steps=120):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        a = t * turns * 2 * math.pi - math.pi / 2
        r = r0 + (r1 - r0) * t
        pts.append("%.2f,%.2f" % (50 + r * math.cos(a), 50 + r * math.sin(a)))
    return "M" + " L".join(pts)

SPIRAL = spiral_path()

def logo(x, cls="logo"):
    """Schriftzug-Logo als Vektorgrafik (hps-logo-light.svg: für dunklen Grund, hps-logo.svg: Original)."""
    return '<img class="%s" src="%shps-logo-light.svg" alt="Hermetic Path Sound Studio" width="554" height="153">' % (cls, x.root)

TRACE_POS = dict(about=0.16, services=0.32, catalog=0.47, voices=0.6, studio=0.74, contact=0.9)

def trace_svg(page):
    """Signallinie unter dem Seitentitel; der Ausschlag sitzt je Seite an einer anderen Stelle."""
    return '<canvas class="trace" data-scope="burst" data-center="%.2f" aria-hidden="true"></canvas>' % TRACE_POS.get(page, 0.5)

# ---------------------------------------------------------------- Bausteine
class Ctx:
    def __init__(self, mode, lang, page):
        self.mode, self.lang, self.page = mode, lang, page
        self.c = C[lang]
        self.root = "../" if mode == "site" else ""

    def u(self, page, lang=None, anchor=None):
        lang = lang or self.lang
        if self.mode == "preview":
            return "#%s-%s" % (lang, page)
        href = SLUG[lang][page] + ".html"
        if lang != self.lang:
            href = "../%s/%s" % (lang, href)
        return href + ("#" + anchor if anchor else "")

    def anchor(self, name):
        a = ' data-anchor="%s"' % name
        return a + (' id="%s"' % name if self.mode == "site" else "")

    def portrait(self, who, name, initials, cls=""):
        img = ""
        if self.mode == "site" or os.path.exists(os.path.join(HERE, "assets_in", "img", who + ".jpg")):
            img = '<img src="%simg/%s.jpg" alt="%s" width="640" height="800" loading="lazy">' % (self.root, who, name)
        return '<div class="portrait %s"><span class="mono" aria-hidden="true">%s</span>%s</div>' % (cls, initials, img)


def header(x):
    c = x.c
    nav = "".join('<a href="%s"%s>%s</a>' % (x.u(p), ' aria-current="page"' if p == x.page else "", c["nav"][p])
                  for p in PAGES[1:])
    langs = "".join('<a href="%s" data-setlang="%s" lang="%s" hreflang="%s"%s>%s</a>'
                    % (x.u(x.page, l), l, l, l, ' aria-current="true"' if l == x.lang else "", l.upper()) for l in ["it", "de", "en"])
    return f'''<a class="skip" href="#main-{x.lang}-{x.page}">{c["skip"]}</a>
<header class="site-head"><div class="wrap">
  <a class="brand" href="{x.u("home")}">{logo(x)}</a>
  <nav class="nav" aria-label="{c["nav_label"]}">{nav}</nav>
  <div class="langs" role="group" aria-label="{c["lang_label"]}">{langs}</div>
</div></header>'''


def touch(href, text, cls="", attrs=""):
    """Kuratiertes Kontakt-Element: kursiver Schriftzug mit kleiner Signallinie statt Knopf."""
    return ('<a class="touch %s" href="%s"%s><span class="touch-t">%s</span>'
            '<svg class="touch-sig" viewBox="0 0 132 24" aria-hidden="true">'
            '<path d="M1 12H58c3 0 4-8 6.5-8s3.5 16 6 16 3-11 5.5-11 2.5 6 4 6H126"/>'
            '<path class="touch-tip" d="M118 6.5 126 12l-8 5.5"/></svg></a>') % (cls, href, attrs, text)


def closing(x):
    c = x.c["cta"]
    return f'''<section class="closing dark"><div class="wrap">
  <div><h2>{c["h"]}</h2></div>
  <div class="closing-act">{touch(x.u("contact"), c["btn"])}</div>
</div></section>'''


# Steuernummern in der Fußzeile, auf allen Seiten.
# Aaron: deutsche Steuernummer (auf Wunsch von Daniel, 08.12.2026).
VAT = [
    ("Daniel Bovolon", dict(it="P. IVA", de="P. IVA", en="P. IVA"), "IT03362660213"),
    ("Aaron Giaier", dict(it="Steuernummer (DE)", de="Steuernr.", en="German tax no."), "14/307/04907"),
]


def vat_line(x):
    if not VAT:
        return ""
    return '<span class="foot-vat">%s</span>' % '<span class="sep" aria-hidden="true"> / </span>'.join(
        '<span>%s, %s %s</span>' % (n, lab[x.lang], num) for n, lab, num in VAT)


def footer(x):
    c = x.c
    f = c["foot"]
    pages = "".join(
        '<li><a href="%s">%s</a></li>' % (x.u(p), c["nav"][p]) for p in PAGES[1:])
    langs = "".join('<a href="%s" data-setlang="%s" lang="%s" hreflang="%s"%s>%s</a>'
                    % (x.u(x.page, l), l, l, l, ' aria-current="true"' if l == x.lang else "", n)
                    for l, n in [("it", "Italiano"), ("de", "Deutsch"), ("en", "English")])
    return f'''<footer class="site-foot"><div class="wrap">
  <div class="foot-grid">
    <div class="foot-brand">{logo(x, "foot-logo")}<p class="foot-tag">{f["tag"]}</p></div>
    <div><p class="foot-title">{f["pages"]}</p><ul class="foot-list">{pages}</ul></div>
    <div><p class="foot-title">{f["contact"]}</p><ul class="foot-list">
      <li><a href="{x.u("contact")}" data-email data-email-text>{c["contact"]["email"]}</a></li>
      {"".join("<li>%s</li>" % l for l in phone_links())}
      <li><a href="{DANIEL_WEB}" rel="me">danielbovolon.com</a></li>
      <li>{f["addr"]}</li>
      <li>{c["contact"]["langs_v"]}</li>
    </ul></div>
  </div>
  <div class="foot-base"><span>© {YEAR} Hermetic Path Sound Studio</span>{vat_line(x)}<span class="foot-langs">{langs}</span></div>
</div></footer>'''


LANG_COLS = [("it", "Italiano"), ("de", "Deutsch"), ("en", "English")]


def languages_band(x, heading=None):
    cols = "".join('<li lang="%s"><span class="name">%s</span></li>' % (l, n) for l, n in LANG_COLS)
    head = '<h2 class="langs-h">%s</h2>' % heading if heading else ""
    text = '<p class="statement">%s</p>' % x.c["lang_text"] if heading else ""
    return f'''<section class="section dark langs-band"><div class="wrap">
  {head}
  <ul class="tongues">{cols}</ul>
  <canvas class="tri" data-scope="tri" aria-hidden="true"></canvas>
  {text}
</div></section>'''


def clients(x):
    return '<ul class="clients">' + "".join("<li>%s</li>" % t for t in x.c["clients"]) + "</ul>"


def page_head(x, title, lede, extra=""):
    return f'''<section class="page-head dark"><div class="wrap"><h1 class="h1">{title}</h1><p class="lede">{lede}</p>{extra}</div>
{trace_svg(x.page)}</section>'''


# ---------------------------------------------------------------- Seiten
def page_home(x):
    c, h, hero, ab = x.c, x.c["home"], x.c["hero"], x.c["about"]
    fields = "".join('<a href="%s"><span class="name">%s</span><span class="what">%s</span></a>'
                     % (x.u("services", anchor=key), name, what) for key, name, what in h["fields"])
    return f'''
<section class="hero dark">
  <div class="wrap">
    <p class="hero-kicker">{hero["kicker"]}</p>
    <h1 class="hero-title">{logo(x, "hero-logo")}</h1>
  </div>
  <canvas class="scope" data-scope="full" aria-hidden="true"></canvas>
  <div class="wrap hero-foot">
    <p class="hero-lede">{hero["lede"]}</p>
    <div class="hero-act">{touch(x.u("contact"), hero["cta1"], "touch-sm")}<a class="quiet-link" href="{x.u("voices")}">{hero["cta2"]}</a></div>
  </div>
</section>

<section class="section"><div class="wrap">
  <div class="sec-head"><h2 class="h2">{h["fields_h"]}</h2><a class="link" href="{x.u("services")}">{h["fields_link"]}</a></div>
  <div class="index">{fields}</div>
</div></section>

{languages_band(x, h["lang_h"])}

<section class="section"><div class="wrap split">
  <div class="side stack-lg"><h2 class="h2">{h["about_h"]}</h2><p><a class="link" href="{x.u("about")}">{h["about_link"]}</a></p></div>
  <div class="stack-lg">
    <p class="lede">{ab["intro"]}</p>
    <div class="duo">{"".join('<a href="%s">%s<span class="who">%s<span class="role">%s</span></span></a>' % (x.u("about", anchor=p["key"]), x.portrait(p["key"], p["name"], p["initials"]), p["name"], p["role"]) for p in ab["people"])}</div>
  </div>
</div></section>

{home_picks(x)}

<section class="section stone"><div class="wrap split">
  <div class="side"><h2 class="h2">{h["clients_h"]}</h2></div>
  <div>{clients(x)}</div>
</div></section>

{music_section(x)}

<section class="section"><div class="wrap split">
  <div class="side"><h2 class="h2">{h["studio_h"]}</h2></div>
  <div class="stack-lg"><p class="lede">{c["studio"]["p1"]}</p><p><a class="link" href="{x.u("studio")}">{h["studio_link"]}</a></p></div>
</div></section>
'''


def page_about(x):
    c, a, h = x.c, x.c["about"], x.c["home"]
    cols = a["cols"]
    out = page_head(x, a["h"], a["intro"])
    for i, p in enumerate(a["people"]):
        bio = "".join('<p%s>%s</p>' % (' class="lede"' if k == 0 else "", t) for k, t in enumerate(p["bio"]))
        lists = "".join('<div class="namelist"><h3>%s</h3><ul>%s</ul></div>' % (lab, "".join("<li>%s</li>" % n for n in items))
                        for lab, items in p["lists"])
        if p["key"] == "aaron":
            head = (cols["title"], cols["director"], cols["year"], cols["release"])
        else:
            head = (cols["title"], cols["director"], cols["year"], cols["role"])
        rows = ""
        for title, who, year, third, note in p["credits"]:
            rows += ('<tr><th scope="row"><span class="ct">%s</span>%s</th><td class="cw">%s</td><td class="cy">%s</td><td class="cr">%s</td></tr>'
                     % (title, "<span class=\"cn\">%s</span>" % note if note else "", who, year, third))
        table = ('<table class="credits"><caption class="sr">%s</caption><thead><tr>%s</tr></thead><tbody>%s</tbody></table>'
                 % (p["credits_h"], "".join('<th scope="col">%s</th>' % t for t in head), rows))
        tone = ""
        out += f'''
<section class="section person-sec{tone}"{x.anchor(p["key"])}><div class="wrap">
  <div class="person">
    <div class="person-side">{x.portrait(p["key"], p["name"], p["initials"])}</div>
    <div class="person-main">
      <h2 class="person-name">{p["name"]}</h2>
      <p class="person-role">{p["role"]}</p>{'<p class="person-web"><a class="link" href="%s" rel="me">danielbovolon.com</a></p>' % DANIEL_WEB if p["key"] == "daniel" else ""}
      <div class="bio">{bio}</div>
      <div class="namelists">{lists}</div>
      <h3 class="credits-h">{p["credits_h"]}</h3>
      {table}
    </div>
  </div>
</div></section>'''
    out += f'''
{music_section(x)}

<section class="section stone"><div class="wrap split">
  <div class="side"><h2 class="h2">{h["clients_h"]}</h2></div>
  <div>{clients(x)}</div>
</div></section>

{languages_band(x, h["lang_h"])}
'''
    return out


def page_services(x):
    s = x.c["services"]
    voices_link = '<a href="%s">%s</a>' % (x.u("voices"), x.c["nav"]["voices"])
    jump = "".join('<button type="button" data-jump="%s">%s</button>' % (key, name) for key, name, _ in s["groups"])
    groups = ""
    for key, name, items in s["groups"]:
        inner = "".join('<div class="service"><h3 class="h3">%s</h3><p>%s</p></div>' % (t, p.replace("{voices}", voices_link)) for t, p in items)
        groups += '<section class="group"%s><h2 class="group-name">%s</h2><div class="group-items">%s</div></section>' % (x.anchor(key), name, inner)
    how = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (t, p) for t, p in s["how"])
    return f'''
{page_head(x, s["h"], s["intro"], '<div class="subnav">%s</div>' % jump)}

<section class="section"><div class="wrap">{groups}</div></section>

<section class="section stone"><div class="wrap split split-57">
  <div class="side"></div>
  <dl class="terms">{how}</dl>
</div></section>
'''


def page_voices(x):
    c, v = x.c, x.c["voices"]
    filters = '<button type="button" data-filter="all" aria-pressed="true">%s</button>' % v["all"] + "".join(
        '<button type="button" data-filter="%s" aria-pressed="false">%s</button>' % (l, l.upper()) for l in ["it", "de", "en"])
    return f'''
{page_head(x, v["h"], v["intro"])}

<section class="section"><div class="wrap">
  <h2 class="sr">{v["list_h"]}</h2>
  <div class="filters" role="group" aria-label="{v["filter_label"]}">{filters}</div>
  <div class="voices" data-voices data-contact="{x.u("contact")}"></div>
</div></section>

<section class="section stone"><div class="wrap split">
  <div class="side"><h2 class="h2">{v["for_h"]}</h2></div>
  <div><p class="lede">{v["for_p"]}</p></div>
</div></section>

{languages_band(x)}
'''


def page_studio(x):
    s = x.c["studio"]
    rows = "".join('<tr><th scope="row">%s</th><td>%s%s</td></tr>' % (k, val, '<span class="wip">%s</span>' % wip if wip else "") for k, val, wip in s["specs"])
    uses = "".join("<li>%s</li>" % u for u in s["uses"])
    return f'''
{page_head(x, s["h"], s["p1"])}

<section class="section"><div class="wrap split">
  <div class="side"><h2 class="h2">{s["uses_h"]}</h2></div>
  <div class="stack-lg"><ul class="uses">{uses}</ul><div class="stack measure muted"><p>{s["p2"]}</p><p>{s["p3"]}</p></div></div>
</div></section>

<section class="section stone"><div class="wrap split">
  <div class="side"><h2 class="h2">{s["specs_h"]}</h2></div>
  <div><table class="specs"><tbody>{rows}</tbody></table></div>
</div></section>

<section class="section"><div class="wrap split">
  <div class="side"></div>
  <div class="stack-lg"><p class="lede">{s["where_p"]}</p><p><a class="link" href="{x.u("contact")}">{s["book_link"]}</a></p></div>
</div></section>
'''


def page_contact(x):
    k = x.c["contact"]
    return f'''
<section class="page-head dark contact-head"><div class="wrap">
  <h1 class="h1">{k["h"]}</h1>
  <p class="contact-cta">{touch(x.u("contact"), k["btn"], "", " data-mailto")}</p>
  <a class="mail unset" href="{x.u("contact")}" data-email data-email-text></a>
  <div class="contact-row">
    {"".join('<div><p class="label">%s</p><p><a href="tel:%s">%s</a></p></div>' % (name, tel, shown) for name, shown, tel in PHONES)}
  </div>
  <div class="contact-row">
    <div><p class="label">{k["where"]}</p><p>{k["addr"]}</p></div>
    <div><p class="label">{k["langs"]}</p><p>{k["langs_v"]}</p></div>
  </div>
</div>
{trace_svg("contact")}</section>
'''


# ---------------------------------------------------------------- Katalog
TONES = {  # Grund, Schrift, Signal
    "ink": ("#1c1a17", "#f1ece2", "#3f9b77"),
    "coal": ("#2b2723", "#f1ece2", "#d0493f"),
    "emerald": ("#15372c", "#eee8db", "#9ccfb5"),
    "oxblood": ("#3a1715", "#f3e9e1", "#e3887d"),
    "stone": ("#d2cbbd", "#161412", "#a8322f"),
    "paper": ("#eee9df", "#161412", "#1d6a4f"),
}
WHO_NAME = {"daniel": "Daniel Bovolon", "aaron": "Aaron Giaier"}

# Telefon und Website (sichtbar in Fußzeile und Kontaktseite). Die Straßenadresse bleibt bewusst unveröffentlicht.
PHONES = [("Daniel", "+39 333 847 7443", "+393338477443")]
DANIEL_WEB = "https://danielbovolon.com"
OG_IMAGE = "/img/og-hermetic-path.png"


def phone_links(sep=" "):
    return ['<a href="tel:%s">%s%s%s</a>' % (tel, name, sep, shown) for name, shown, tel in PHONES]


def tx(v, lang):
    return v.get(lang, v.get("de", "")) if isinstance(v, dict) else (v or "")


def esc(t):
    return (t or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def whos(e):
    return e["who"] if isinstance(e["who"], list) else [e["who"]]


def has_img(e):
    return os.path.exists(os.path.join(HERE, "assets_in", "img", "katalog", e["slug"] + ".jpg"))


def wrap_words(title, width=13):
    lines, cur = [], ""
    for w in title.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


def cover_svg(e, n):
    """Typografisches Cover: Grundfarbe, Signallinie mit eigenem Ausschlag, Titel kursiv."""
    rnd = random.Random(e["slug"])
    bg, fg, ac = TONES[e.get("tone", "ink")]
    bursts = [(rnd.uniform(.18, .82), rnd.uniform(.07, .14), rnd.uniform(.65, 1.0))]
    if rnd.random() < .65:
        bursts.append((rnd.uniform(.12, .88), rnd.uniform(.04, .09), rnd.uniform(.3, .6)))
    f1, f2, ph = rnd.uniform(.16, .26), rnd.uniform(.05, .09), rnd.uniform(0, 6.28)
    pts = []
    for i in range(0, 261):
        x = 40 + i * 2
        u = (x - 40) / 520.0
        env = sum(a * math.exp(-((u - c) / w) ** 2) for c, w, a in bursts)
        y = 250 - 62 * env * (0.72 * math.sin(x * f1 + ph) + 0.28 * math.sin(x * f2 + ph * 1.7))
        pts.append("%d %.1f" % (x, y))
    lines = wrap_words(e["title"])
    longest = max(len(l) for l in lines)
    size = min(84, 510 / (0.47 * max(longest, 5)), 215 / len(lines))
    y_last = 522
    tspans = "".join('<tspan x="40" y="%.0f">%s</tspan>' % (y_last - (len(lines) - 1 - i) * size, esc(l))
                     for i, l in enumerate(lines))
    who = " / ".join(WHO_NAME[w] for w in whos(e))
    return ('<svg class="gen" viewBox="0 0 600 600" role="img" aria-label="%s">'
            '<rect width="600" height="600" fill="%s"/>'
            '<text x="40" y="66" fill="%s" opacity=".62" font-family="Hanken Grotesk,sans-serif" font-size="15" letter-spacing="1.2">N° %02d</text>'
            '<text x="560" y="70" fill="%s" text-anchor="end" font-family="Cormorant,serif" font-size="26">%s</text>'
            '<path d="M%s" fill="none" stroke="%s" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"/>'
            '<text fill="%s" font-family="Cormorant,serif" font-style="italic" font-size="%.0f" letter-spacing="-.5">%s</text>'
            '<text x="40" y="566" fill="%s" opacity=".62" font-family="Hanken Grotesk,sans-serif" font-size="15" letter-spacing=".3">%s</text>'
            '</svg>') % (esc(e["title"]), bg, fg, n, fg, esc(e["year"]), " L".join(pts), ac, fg, size, tspans, fg, esc(who))


def cover(x, e, n):
    if has_img(e):
        return ('<img src="%simg/katalog/%s.jpg" alt="%s" width="1200" height="1200" loading="lazy" decoding="async">'
                % (x.root, e["slug"], esc(e["title"])))
    return cover_svg(e, n)


def rec_more(x, e):
    L, lang = x.c["cat"], x.lang
    facts = [(L["f_year"], e["year"]), (L["f_role"], tx(e.get("role"), lang)), (L["f_dir"], e.get("director", "")),
             (L["f_prod"], e.get("prod", "")), (L["f_place"], tx(e.get("place"), lang)),
             (L["f_who"], ", ".join(WHO_NAME[w] for w in whos(e)))]
    dl = "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (k, esc(v)) for k, v in facts if v)
    out = ['<p class="d-kind">%s</p>' % esc(tx(e["kind"], lang)),
           '<h2 class="d-title">%s</h2>' % esc(e["title"]),
           '<p class="d-desc">%s</p>' % esc(tx(e["desc"], lang)) if e.get("desc") else "",
           '<dl class="d-facts">%s</dl>' % dl]
    if e.get("recog"):
        out.append('<div class="d-block"><h3>%s</h3><ul class="d-recog">%s</ul></div>'
                   % (L["recog"], "".join("<li>%s</li>" % esc(tx(r, lang)) for r in e["recog"])))
    if e.get("team"):
        out.append('<div class="d-block"><h3>%s</h3><ul class="d-team">%s</ul></div>'
                   % (L["team"], "".join('<li><span>%s</span>%s</li>' % (esc(tx(k, lang)), esc(v)) for k, v in e["team"])))
    if e.get("thanks"):
        out.append('<div class="d-block"><h3>%s</h3><p>%s</p></div>' % (L["thanks"], esc(tx(e["thanks"], lang))))
    if e.get("links"):
        out.append('<p class="d-links">%s</p>' % "".join(
            '<a href="%s" target="_blank" rel="noopener">%s</a>' % (esc(u), esc(tx(t, lang))) for t, u in e["links"]))
    return "".join(out)


def sorted_catalog():
    rank = {slug: i for i, slug in enumerate(K.ORDER)}
    return sorted(K.CATALOG, key=lambda e: (rank.get(e["slug"], 999), -e["sort"]))


ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CROSS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>'


def page_catalog(x):
    L, lang = x.c["cat"], x.lang
    items = sorted_catalog()
    years = [int(e["year"][:4]) for e in items] + [int(e["year"][-4:]) for e in items]
    recs = []
    for n, e in enumerate(items, 1):
        sid = ' id="k-%s"' % e["slug"] if x.mode == "site" else ""
        recs.append(
            '<li class="rec tone-%s"%s data-slug="%s" data-cat="%s" data-who="%s">'
            '<button class="sleeve" type="button" aria-haspopup="dialog" aria-label="%s %s">'
            '<span class="disc" aria-hidden="true"></span><span class="cover">%s</span></button>'
            '<h3 class="rec-t">%s</h3><p class="rec-m"><span>%s</span> %s</p>'
            '<div class="rec-more" hidden>%s</div></li>'
            % (e.get("tone", "ink"), sid, e["slug"], e["cat"], " ".join(whos(e)), L["open"], esc(e["title"]),
               cover(x, e, n), esc(e["title"]), esc(e["year"]), esc(tx(e["role"], lang)), rec_more(x, e)))
    segs_cat = "".join('<button type="button" data-f-cat="%s" aria-pressed="%s">%s</button>'
                       % (k, "true" if k == "all" else "false", v) for k, v in L["cats"].items())
    segs_who = "".join('<button type="button" data-f-who="%s" aria-pressed="%s">%s</button>'
                       % (k, "true" if k == "all" else "false", v) for k, v in L["whos"].items())
    count = L["count"].format(n=len(items))
    num = {e["slug"]: n for n, e in enumerate(items, 1)}
    by = {e["slug"]: e for e in items}
    fan = "".join('<span class="fan-i">%s</span>' % cover(x, by[s], num[s]) for s in K.FAN)
    return f'''
<section class="page-head dark cat-head"><div class="cat-fan" aria-hidden="true">{fan}</div><div class="wrap">
  <h1 class="h1">{L["h"]}</h1>
  <p class="lede">{L["lede"]}</p>
  <p class="cat-sum">{L["sum"].format(f=film_count(), n=len(items))}</p>
</div>
{trace_svg(x.page)}</section>

<section class="section dark cat" data-count="{esc(L["count"])}" data-count1="{esc(L["count1"])}"><div class="wrap">
  {filmography(x, "aaron")}
  {filmography(x, "daniel")}
  <div class="cards-block" id="arbeiten">
  <h2 class="h2 cards-h">{L["cards_h"]}</h2>
  <div class="cat-bar">
    <div class="seg" role="group" aria-label="{L["cat_label"]}">{segs_cat}</div>
    <div class="seg seg-who" role="group" aria-label="{L["who_label"]}">{segs_who}</div>
    <p class="cat-count" aria-live="polite">{count}</p>
  </div>
  <ul class="crate">{"".join(recs)}</ul>
  <p class="cat-note">{L["note"]}</p>
  </div>
</div>
<dialog class="cat-dlg" aria-label="{L["h"]}">
  <div class="dlg-bar">
    <button type="button" class="dlg-prev" aria-label="{L["prev"]}">{ARROW}</button>
    <span class="dlg-pos"></span>
    <button type="button" class="dlg-next" aria-label="{L["next"]}">{ARROW}</button>
    <button type="button" class="dlg-close" aria-label="{L["close"]}" autofocus>{CROSS}</button>
  </div>
  <div class="dlg-in">
    <div class="dlg-art"></div>
    <div class="dlg-txt"></div>
  </div>
</dialog>
</section>
'''


def filmography(x, who):
    lang = x.lang
    if who == "aaron":
        T_, groups_src, meta_names = K.CREDITS_TEXT[lang], K.CREDITS, K.CREDITS_STUDIOS
    else:
        T_, groups_src, meta_names = K.DANIEL_TEXT[lang], K.DANIEL_CREDITS, K.DANIEL_PLACES
    n = sum(len(t) for _, t in groups_src)
    groups = []
    for label, titles in groups_src:
        lis = []
        for t in titles:
            if isinstance(t, dict):
                name, url = t["t"], t.get("url")
                sub = '<span class="cr-r">%s, %s</span>' % (esc(t["y"]), esc(tx(t["role"], lang)))
            else:
                name, sub = t, ""
                url = "https://www.imdb.com/title/%s/" % K.IMDB[t] if t in K.IMDB else None
            if url:
                lis.append('<li><a class="ext" href="%s" target="_blank" rel="noopener">%s</a>%s</li>' % (esc(url), esc(name), sub))
            else:
                lis.append('<li><span class="cr-n">%s</span>%s</li>' % (esc(name), sub))
        groups.append('<div class="cr-g"><h3>%s <span>%d</span></h3><ul>%s</ul></div>'
                      % (esc(tx(label, lang)), len(titles), "".join(lis)))
    return f'''<div class="credits cr-{who}" id="filmografie-{who}">
  <div class="cr-head">
    <h2 class="h2">{T_["h"]}</h2>
    <p class="cr-lede">{T_["lede"]}</p>
    <p class="cr-meta">{T_["count"].format(n=n)}. {T_["studios"]}: {meta_names}</p>
  </div>
  <div class="cr-cols">{"".join(groups)}</div>
  <p class="cat-note">{T_["link_note"]}</p>
</div>'''


def film_count():
    return sum(len(t) for _, t in K.CREDITS) + sum(len(t) for _, t in K.DANIEL_CREDITS)


def home_picks(x):
    L, lang = x.c["cat"], x.lang
    order = {e["slug"]: n for n, e in enumerate(sorted_catalog(), 1)}
    by = {e["slug"]: e for e in K.CATALOG}
    cards = "".join(
        '<li><a class="pick tone-%s" href="%s"><span class="sleeve"><span class="disc" aria-hidden="true"></span>'
        '<span class="cover">%s</span></span><span class="rec-t">%s</span>'
        '<span class="rec-m"><span>%s</span> %s</span></a></li>'
        % (by[s].get("tone", "ink"), x.u("catalog", anchor="k-" + s), cover(x, by[s], order[s]), esc(by[s]["title"]),
           esc(by[s]["year"]), esc(tx(by[s]["role"], lang))) for s in K.HOME_PICKS)
    return f'''<section class="section dark picks"><div class="wrap">
  <div class="sec-head"><h2 class="h2">{L["home_h"]}</h2><a class="link" href="{x.u("catalog")}">{L["home_link"]}</a></div>
  <ul class="crate crate-4">{cards}</ul>
</div></section>'''


# ---------------------------------------------------------------- Musik (eigene Projekte)
MUSIC = dict(
    de=dict(h="Unsere Musik", lede="Neben der Arbeit für andere machen wir eigene Musik: ein Label und ein Live-Projekt.",
            listen="Anhören auf"),
    it=dict(h="La nostra musica", lede="Accanto al lavoro per gli altri, facciamo musica nostra: un'etichetta e un progetto live.",
            listen="Ascolta su"),
    en=dict(h="Our music", lede="Alongside our work for others, we make our own music: a label and a live project.",
            listen="Listen on"),
)
MUSIC_PROJECTS = [
    dict(
        key="nine", name="The Nine Records", tone="em",
        by=dict(de="Label von Aaron Giaier, Berlin", it="Etichetta di Aaron Giaier, Berlino", en="Label by Aaron Giaier, Berlin"),
        text=dict(de="Elektronik, filmische Klangräume und improvisierte Musik. Zuletzt erschienen: ENNEAD – EP Nr. 1 und Cycle 3: Portal to Vox Nova (2025).",
                  it="Elettronica, paesaggi sonori cinematografici e musica improvvisata. Ultime uscite: ENNEAD – EP Nr. 1 e Cycle 3: Portal to Vox Nova (2025).",
                  en="Electronics, cinematic soundscapes and improvised music. Latest releases: ENNEAD – EP Nr. 1 and Cycle 3: Portal to Vox Nova (2025)."),
        links=[("Bandcamp", "https://theninerecords.bandcamp.com"),
               ("SoundCloud", "https://soundcloud.com/schwarzbild_condition")],
    ),
    dict(
        key="mudral", name="Mudral", tone="red",
        by=dict(de="Live-Elektronik von Daniel Bovolon", it="Elettronica live di Daniel Bovolon", en="Live electronics by Daniel Bovolon"),
        text=dict(de="Elektroakustische Live-Sets zwischen Feldaufnahme, Rhythmus und Raum, Debüt im Festsaal Kreuzberg. 2026 erscheint die EP „Dance of Fire“ bei Heidrun Records.",
                  it="Live set elettroacustici tra registrazioni sul campo, ritmo e spazio, debutto al Festsaal Kreuzberg. Nel 2026 esce l'EP «Dance of Fire» per Heidrun Records.",
                  en="Electroacoustic live sets between field recording, rhythm and space, debut at Festsaal Kreuzberg. The EP “Dance of Fire” is out on Heidrun Records in 2026."),
        links=[("SoundCloud", "https://soundcloud.com/mudral_music"),
               ("Bandcamp", "https://danielbovolon.bandcamp.com")],
    ),
]


def music_section(x):
    m = MUSIC[x.lang]
    cards = ""
    for i, p in enumerate(MUSIC_PROJECTS):
        rnd = random.Random("music-" + p["key"])
        pts = []
        c, w = rnd.uniform(.35, .7), rnd.uniform(.08, .13)
        f, ph = rnd.uniform(.2, .3), rnd.uniform(0, 6.28)
        for k in range(0, 241):
            xx = k * 2.5
            u = xx / 600.0
            env = math.exp(-((u - c) / w) ** 2)
            pts.append("%.1f %.1f" % (xx, 20 - 16 * env * math.sin(xx * f + ph)))
        links = "".join('<a href="%s" target="_blank" rel="noopener" aria-label="%s %s">%s</a>' % (u, m["listen"], t, t)
                        for t, u in p["links"])
        cards += f'''<article class="mus mus-{p["tone"]}"{x.anchor("music-" + p["key"])}>
    <svg class="mus-sig" viewBox="0 0 600 40" preserveAspectRatio="none" aria-hidden="true"><path d="M{" L".join(pts)}"/></svg>
    <h3 class="mus-name">{p["name"]}</h3>
    <p class="mus-by">{p["by"][x.lang]}</p>
    <p class="mus-text">{p["text"][x.lang]}</p>
    <p class="mus-links">{links}</p>
  </article>'''
    return f'''<section class="section dark music"><div class="wrap">
  <div class="sec-head"><h2 class="h2">{m["h"]}</h2><p class="mus-lede">{m["lede"]}</p></div>
  <div class="mus-grid">{cards}</div>
</div></section>'''


RENDER = dict(home=page_home, catalog=page_catalog, about=page_about, services=page_services, voices=page_voices, studio=page_studio, contact=page_contact)


def body(x):
    main = RENDER[x.page](x)
    band = "" if x.page == "contact" else closing(x)
    return f'''<div class="page" lang="{x.lang}" data-root="{x.root}">
{header(x)}
<main id="main-{x.lang}-{x.page}">{main}{band}</main>
{footer(x)}
</div>'''


# ---------------------------------------------------------------- Ausgabe
def font_path(rel):
    local = os.path.join(LOCAL_FONTS, os.path.basename(rel))
    return local if os.path.exists(local) else os.path.join(FONT_DIR, rel)


def font_css(inline):
    out = []
    for fam, style, weight, stretch, rel in FONTS:
        path = font_path(rel)
        if inline:
            src = "data:font/woff2;base64," + base64.b64encode(open(path, "rb").read()).decode()
        else:
            src = "fonts/" + os.path.basename(rel)
        out.append('@font-face{font-family:"%s";font-style:%s;font-weight:%s;font-stretch:%s;font-display:swap;src:url(%s) format("woff2")}' % (fam, style, weight, stretch, src))
    return "\n".join(out)


def abs_url(lang, page):
    return "%s/%s/%s" % (BASE_URL, lang, "" if page == "home" else SLUG[lang][page] + ".html")


def favicon_svg():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="18" fill="#141311"/>'
            '<g transform="translate(14 14) scale(.72)"><path d="%s" fill="none" stroke="#22b282" stroke-width="9" stroke-linecap="round"/></g></svg>') % SPIRAL


def site_page(lang, page):
    x = Ctx("site", lang, page)
    title, desc = x.c["meta"][page]
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s">\n' % (l, abs_url(l, page)) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s">\n' % abs_url("it", page)
    ld = ""
    if page == "home":
        ld = '<script type="application/ld+json">%s</script>\n' % json.dumps({
            "@context": "https://schema.org", "@type": "ProfessionalService", "name": "Hermetic Path Sound Studio",
            "alternateName": ["Hermetic Path", "Hermetic Path Studio"],
            "url": BASE_URL + "/", "description": desc, "knowsLanguage": ["it", "de", "en"],
            "logo": BASE_URL + "/icon-512.png", "image": BASE_URL + OG_IMAGE,
            "email": "hermeticpathsoundstudio@gmail.com", "telephone": PHONES[0][1],
            "contactPoint": [{"@type": "ContactPoint", "contactType": "customer service", "name": n, "telephone": t,
                              "availableLanguage": ["Italian", "German", "English"]} for n, t, _ in PHONES],
            "areaServed": [{"@type": "AdministrativeArea", "name": "Südtirol / Alto Adige"}, {"@type": "Country", "name": "Italia"},
                           {"@type": "Country", "name": "Deutschland"}, {"@type": "Country", "name": "Österreich"}, {"@type": "Country", "name": "Schweiz"}],
            "serviceType": ["Audio-Postproduktion", "Post-produzione audio", "Audio post-production", "ADR", "Sprachaufnahmen",
                            "Registrazione voci", "Voice recording", "Sounddesign", "Mischung", "Mixing", "Mastering", "Musikproduktion", "Produzione musicale"],
            "address": {"@type": "PostalAddress", "addressLocality": "Bolzano", "postalCode": "39100", "addressRegion": "BZ", "addressCountry": "IT"},
            "founder": [{"@type": "Person", "name": "Daniel Bovolon", "url": DANIEL_WEB, "telephone": PHONES[0][1],
                         "jobTitle": "Sound Engineer, Sound Designer",
                         "sameAs": [DANIEL_WEB, "https://www.instagram.com/danielbovolon.audio", "https://www.linkedin.com/in/daniel-bovolon-236628415",
                                    "https://soundbetter.com/profiles/728139-daniel-bovolon", "https://soundcloud.com/mudral_music", "https://danielbovolon.bandcamp.com"]},
                        {"@type": "Person", "name": "Aaron Giaier",
                         "sameAs": ["https://theninerecords.bandcamp.com", "https://soundcloud.com/schwarzbild_condition"]}],
            "sameAs": [DANIEL_WEB],
        }, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{abs_url(lang, page)}">
{alts}<meta property="og:type" content="website">
<meta property="og:site_name" content="Hermetic Path Sound Studio">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{abs_url(lang, page)}">
<meta property="og:locale" content="{dict(de="de_DE", it="it_IT", en="en_GB")[lang]}">
<meta property="og:image" content="{BASE_URL + OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Hermetic Path Sound Studio, Bolzano · Bozen">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#141311">
<link rel="icon" href="../favicon.ico" sizes="any">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="icon" href="../favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="manifest" href="../site.webmanifest">
<link rel="preload" href="../assets/fonts/cormorant-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../assets/fonts/hanken-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/site.css">
{ld}</head>
<body>
{body(x)}
<script src="../studio-config.js"></script>
<script src="../speakers.js"></script>
<script src="../assets/site.js"></script>
</body>
</html>
'''


ROOT_INDEX = '''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hermetic Path Sound Studio – Bolzano · Bozen</title>
<meta name="description" content="Hermetic Path Sound Studio, Bolzano · Bozen. Post-produzione audio, voci e musica. Audio-Postproduktion, Sprecher und Musik. Audio post-production, voices and music.">
<link rel="canonical" href="%(base)s/it/">
<link rel="alternate" hreflang="it" href="%(base)s/it/">
<link rel="alternate" hreflang="de" href="%(base)s/de/">
<link rel="alternate" hreflang="en" href="%(base)s/en/">
<link rel="alternate" hreflang="x-default" href="%(base)s/it/">
<meta name="theme-color" content="#141311">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<script>
/* Sprache: ?lang=… → gespeicherte Wahl → Browsersprache → Italienisch */
(function(){
  var ok = ["it","de","en"], l = null;
  try { l = new URLSearchParams(location.search).get("lang"); } catch(e){}
  if (ok.indexOf(l) < 0) { try { l = localStorage.getItem("hp-lang"); } catch(e){} }
  if (ok.indexOf(l) < 0) { l = (navigator.language || "it").slice(0,2).toLowerCase(); }
  if (ok.indexOf(l) < 0) l = "it";
  location.replace(l + "/index.html");
})();
</script>
<style>
body{margin:0;min-height:100vh;display:grid;place-items:center;background:#141311;color:#f4f1eb;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;text-align:center}
h1{font-weight:600;letter-spacing:-.03em;font-size:clamp(2rem,6vw,3.5rem);margin:0 0 24px}
a{color:#22b282;margin:0 12px;font-size:1.2rem}
</style>
</head>
<body>
<main><h1>Hermetic Path Sound Studio</h1>
<p><a href="it/index.html" lang="it">Italiano</a><a href="de/index.html" lang="de">Deutsch</a><a href="en/index.html" lang="en">English</a></p></main>
</body>
</html>
''' % {"base": BASE_URL}

STUDIO_CONFIG = '''/* ============================================================
   STUDIO-DATEN — hier eintragen, dann erscheinen sie auf allen Seiten
   DATI DELLO STUDIO — da compilare prima di andare online
   ============================================================ */
window.STUDIO = {
  email: "hermeticpathsoundstudio@gmail.com",
  piva:  "IT03362660213"   // Daniel Bovolon; Fußzeile: _quelle/build.py, Liste VAT
};
'''

SPEAKERS = '''/*
  ELENCO SPEAKER — Hermetic Path Sound Studio
  ===========================================
  Per aggiungere uno speaker:
    1. Metti la foto in   speakers/foto/   (JPG, formato verticale 4:5, es. 800×1000 px)
    2. Metti i demo in    speakers/audio/  (MP3, 128–192 kbps)
    3. Copia il blocco di esempio qui sotto, togli i "//" davanti alle righe e compila i campi.

  Campi:
    name   : nome e cognome
    lang   : "it", "de" o "en" — oppure più lingue: ["de", "it"]
    photo  : percorso della foto (se manca, si vedono le iniziali)
    voice  : breve descrizione della voce, nelle tre lingue del sito
    demos  : uno o più demo, ognuno con titolo (nelle tre lingue) e file audio

  Finché per una lingua non c'è nessuno speaker, il sito mostra una scheda "in arrivo".
*/

window.SPEAKERS = [

  // {
  //   name: "Nome Cognome",
  //   lang: "de",
  //   photo: "speakers/foto/nome-cognome.jpg",
  //   voice: {
  //     it: "Voce femminile, calda e chiara",
  //     de: "Weibliche Stimme, warm und klar",
  //     en: "Female voice, warm and clear"
  //   },
  //   demos: [
  //     { title: { it: "Spot pubblicitario", de: "Werbespot", en: "Commercial" },  file: "speakers/audio/nome-cognome-spot.mp3" },
  //     { title: { it: "Documentario",       de: "Dokumentarfilm", en: "Documentary" }, file: "speakers/audio/nome-cognome-doku.mp3" }
  //   ]
  // },

];
'''

PREVIEW_ROUTER = '''
(function(){
  var views = {};
  Array.prototype.forEach.call(document.querySelectorAll(".view"), function(v){ views[v.getAttribute("data-view")] = v; });
  function start(){
    var l = null;
    try { l = localStorage.getItem("hp-lang"); } catch(e){}
    if (["it","de","en"].indexOf(l) < 0) l = (navigator.language || "it").slice(0,2).toLowerCase();
    if (["it","de","en"].indexOf(l) < 0) l = "it";
    return l + "-home";
  }
  function show(){
    var k = location.hash.slice(1);
    if (!views[k]) k = start();
    for (var name in views) views[name].hidden = name !== k;
    document.documentElement.lang = k.slice(0,2);
    document.title = views[k].getAttribute("data-title");
    if (window.__hpStopAudio) window.__hpStopAudio();
    window.scrollTo(0, 0);
  }
  window.addEventListener("hashchange", show);
  show();
})();
'''


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def build():
    css = open(os.path.join(SRC, "site.css"), encoding="utf-8").read()
    js = open(os.path.join(SRC, "site.js"), encoding="utf-8").read()

    # ----- Website
    dist = os.path.join(HERE, "dist")
    shutil.rmtree(dist, ignore_errors=True)
    write(os.path.join(dist, "assets", "site.css"), css.replace("/*FONTS*/", font_css(False)))
    write(os.path.join(dist, "assets", "site.js"), js)
    for _, _, _, _, rel in FONTS:
        os.makedirs(os.path.join(dist, "assets", "fonts"), exist_ok=True)
        shutil.copy(font_path(rel), os.path.join(dist, "assets", "fonts", os.path.basename(rel)))
    write(os.path.join(dist, "index.html"), ROOT_INDEX)
    brand = os.path.join(HERE, "assets_in", "brand")
    if os.path.isdir(brand):
        for f in os.listdir(brand):
            shutil.copy(os.path.join(brand, f), os.path.join(dist, f))
    write(os.path.join(dist, "studio-config.js"), STUDIO_CONFIG)
    write(os.path.join(dist, "speakers.js"), SPEAKERS)
    urls = []
    for lang in LANGS:
        for page in PAGES:
            write(os.path.join(dist, lang, SLUG[lang][page] + ".html"), site_page(lang, page))
            alts = "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, abs_url(l, page)) for l in LANGS)
            urls.append("<url><loc>%s</loc>%s</url>" % (abs_url(lang, page), alts))
    write(os.path.join(dist, "sitemap.xml"),
          '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(urls) + "\n</urlset>\n")
    img_in = os.path.join(HERE, "assets_in", "img")
    if os.path.isdir(img_in):
        shutil.copytree(img_in, os.path.join(dist, "img"))

    # ----- Vorschau (eine Datei, alle Seiten als Ansichten)
    views = ""
    for lang in LANGS:
        for page in PAGES:
            x = Ctx("preview", lang, page)
            views += '<div class="view" data-view="%s-%s" data-title="%s" hidden>\n%s\n</div>\n' % (lang, page, x.c["meta"][page][0], body(x))
    preview = f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hermetic Path Sound Studio – Website</title>
<style>
{css.replace("/*FONTS*/", font_css(True))}
</style>
</head>
<body>
{views}
<script>
window.STUDIO = {{ email: "hermeticpathsoundstudio@gmail.com", piva: "IT03362660213" }};
window.SPEAKERS = [];
</script>
<script>
{js}
</script>
<script>{PREVIEW_ROUTER}</script>
</body>
</html>
'''
    write(os.path.join(HERE, "preview", "index.html"), preview)
    print("dist:", sum(len(f) for _, _, f in os.walk(dist)), "Dateien; preview: %.0f KB" % (len(preview.encode()) / 1024))


if __name__ == "__main__":
    build()
