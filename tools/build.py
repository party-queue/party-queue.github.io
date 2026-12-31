#!/usr/bin/env python3
"""Builds en/index.html and pl/index.html (and the root redirect) from the text below. Run: python3 tools/build.py"""
import hashlib
import html
import os
import json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "https://github.com/party-queue/party-queue"
APK = REPO + "/releases/latest/download/party-queue.apk"
SHA = REPO + "/releases/latest/download/party-queue.apk.sha256"
SITE = "https://party-queue.github.io"
SUPPORT = "https://suppi.pl/mleczakm"
STORY = "https://mleczakm.github.io/blog/party-queue-jukebox-na-35-urodziny/"


def versioned(path):
    with open(os.path.join(ROOT, path), "rb") as asset:
        version = hashlib.sha256(asset.read()).hexdigest()[:10]
    return f"{path}?v={version}"


STYLE = versioned("assets/style.css")
SCRIPT = versioned("assets/site.js")

# -------------------------------------------------------------------------------------------------------------- text
T = {}

T["en"] = dict(
    lang="en", other="pl", other_name="Polski", locale="en_GB",
    title="Party Queue – Free YouTube party jukebox for Android",
    desc="Turn your Android phone into a free party jukebox. Guests scan a QR code to request YouTube songs in their browser. You approve the queue and play music ad-free.",
    image_alt="Party Queue for Android. One phone. One queue. Everyone’s songs. The app beside a vinyl record.",
    nav=[("how", "How it works"), ("screens", "Screenshots"), ("faq", "FAQ"), ("features", "Features")],
    download="Download",
    nav_label="Page sections", skip="Skip to content",
    theme_label="Color theme", theme=("Auto", "Light", "Dark"),
    eyebrow="Party jukebox for Android",
    h1="One phone.<br>One queue.<br><span>Everyone’s songs.</span>",
    lead="Guests scan a QR code to request YouTube songs from their phones. You pick what plays next, without ads.",
    hero_dl="Get the Android app", hero_how="How it works",
    video_label="Party Queue in action — promo video",
    video_expand="Enlarge video",
    req="Android 10+ (arm64)", free="Free and open source",
    dl_h="Get Party Queue",
    dl_sub="Download the APK on the Android phone or tablet that will play the music.",
    dl_btn="Download APK", qr_main="Scan with the host phone to download the APK.",
    latest="Version {v} · {date} · {mb} MB", latest_no_size="Version {v} · {date}",
    latest_fallback="APK · about 225 MB",
    dl_links=[("Installation guide", "#install"), ("Updates", "#update"), ("Troubleshooting", "#help"),
              ("Release notes", REPO + "/releases"), ("SHA-256 checksum", SHA)],
    why_h="Why I built Party Queue",
    pains=["Pass the phone around and someone skips a song halfway through.",
           "An ad cuts in at the best moment of the evening.",
           "Everyone has a song in mind, but nobody wants to install an app or create an account for one night."],
    story=["For my 35th birthday I wanted anyone to be able to walk up, add a song and see when it would play.",
           "I wanted guests to join without installing an app or creating an account, and the music to play without ads. So I built Party Queue in six days, from 7 to 12 October 2026."],
    story_by="Michał Mleczko, author of Party Queue",
    story_link=("Read how it was made (in Polish)", STORY),
    reasons_h="Why Party Queue?",
    reasons=[("Guests install nothing", "Scan the QR code, enter a name and request songs in any browser."),
             ("You control the queue", "Approve each song, change the order or let a friend co-host."),
             ("Ad-free YouTube", "The next track loads while the current one plays, even with the screen off.")],
    how_h="How it works",
    how_sub="The host plays the music. Guests only need a browser and the same Wi-Fi network.",
    how=[("Set up the host phone", "Install Party Queue, connect the phone to your speakers, and join Wi-Fi or turn on its hotspot."),
         ("Start the queue", "Open a YouTube playlist or search for songs in the app. Add tracks and choose what plays next."),
         ("Invite your guests", "Show the QR code in <i>Zaproś</i> (Invite). Guests on the same network scan it, enter a name, and suggest songs from their browser.")],
    feat_h="Explore the features",
    groups=[
        ("Plays YouTube – without ads", [
            "<b>Ad-free playback</b> in an embedded Firefox engine (GeckoView) with uBlock Origin built in. No Google account, no API key.",
            "<b>Keeps playing with the screen off</b> (foreground service and notification). CPU and Wi-Fi locks are held only while they are needed.",
            "<b>Instant song changes:</b> the next song is already loaded in a hidden second player. YouTube makes people who block ads wait 5–13 s for a video to start; this hides that wait.",
            "<b>Smooth hand-over:</b> when you skip, go back or play a song now, the old song fades out (2 s) while the new one fades in. A song that ends on its own switches instantly.",
            "<b>Good sound:</b> the best audio stream YouTube offers (Opus, about 160 kb/s). The picture is tiny (144p) and hidden by default to save power; one button cycles hidden → small → full screen.",
            "<b>A pause stays a pause.</b> After 10 minutes the players are released to save the battery; <i>play</i> continues at the same position.",
            "<b>Volume slider</b> for the phone's media volume (it follows the volume keys); tap the speaker to mute.",
            "<b>Tells you what is wrong:</b> if a song has not started after 20 s the app says why – no internet, a network without access, Data Saver, Android's sleep mode, battery saver, or just a slow start. Songs that cannot be played are skipped after 45 s.",
            "Cookie banners are rejected automatically; the queue survives restarts (it comes back paused).",
        ]),
        ("A queue you control", [
            "<b>Playlists:</b> open any public or unlisted YouTube playlist and press <i>Ustaw jako aktualną playlistę</i> (Set as current playlist). Songs keep YouTube's order (shuffle is a switch); the first ~100 songs are loaded. YouTube Mixes can be imported from a video page. Private playlists work after signing in (experimental – setting the list to <i>Unlisted</i> is the easy way).",
            "<b>Search in the app:</b> <i>Szukaj piosenki do dodania</i> opens a full-screen search (title, artist or a pasted link). Every result has two icon buttons – an arrow to the top of a list (<b>play next</b>) and an arrow to the bottom (<b>end of the queue</b>). The search stays open so you can add several songs in a row.",
            "<b>YouTube tab:</b> the real mobile YouTube with an <b>address bar</b> (type a search or paste a video or playlist link). The page fills the screen – the app's bars scroll away with it. The round <b>+</b> button is grey while the page has nothing to add; on a playlist or video it slides up a panel (playlist: shuffle and <i>set as current</i>; video: <i>next</i> / <i>end of the queue</i>) that goes away again.",
            "<b>Gestures on the queue:</b> tap a song to move it to the top, swipe right to play it now, swipe left to remove it, hold and drag to reorder (the list scrolls at the edges). A gentle hint wiggles the first row now and then. <i>Wyczyść</i> clears the queue (after asking); <i>Powtarzaj</i> (repeat) refills it from the playlist.",
            "<b>Proposals</b> from guests wait in the <i>Propozycje</i> tab. Approve each as <b>next</b> or <b>at the end</b>, or reject it.",
            "Thumbnails everywhere; long titles scroll slowly so you can read them (they stand still if you turned animations off in Android).",
        ]),
        ("Guests join with a link, not an app", [
            "The phone serves a <b>web page on the local network</b> (<code>http://192.168.x.x:8080/</code>). The <i>Zaproś</i> tab shows its <b>QR code</b>, the address, <i>Udostępnij link</i> (share) and <i>Kopiuj</i> (copy), and lets you choose the network if the phone has several.",
            "A guest types a <b>name</b> and is in – no code, no account, nothing to install. Works on phones, tablets and computers.",
            "Guests see the <b>live queue</b> and what is playing, <b>search YouTube</b>, <b>propose songs</b> (up to 5 waiting, no duplicates), follow their proposals and can <b>ask for host rights</b>.",
            "You can close the door (<i>Przyjmuj nowych gości</i>), see who is online, remove anyone, and <b>make any guest a co-host</b> with one tap – no request needed. Their page reloads into host mode; take it back whenever you like.",
            "If your router isolates Wi-Fi clients, use the phone's hotspot.",
        ]),
        ("Run it from a laptop or another phone", [
            "A <b>co-host has the same powers as the host</b>: play/pause, seek (click the progress bar), previous/next, repeat, volume; move, play now, remove and clear queue items; approve proposals and other co-hosts; load a playlist from a link; search and add songs as next or at the end.",
            "The page is <b>responsive</b>: a phone layout and a two-column desktop layout, light/dark/auto theme, a banner when the connection drops and automatic reconnecting.",
            "<b>Keyboard:</b> <kbd>Space</kbd> play/pause · <kbd>N</kbd> / <kbd>P</kbd> next / previous · <kbd>R</kbd> repeat · <kbd>+</kbd> <kbd>−</kbd> volume · <kbd>M</kbd> mute · <kbd>↑</kbd> <kbd>↓</kbd> or <kbd>J</kbd> <kbd>K</kbd> select a song · <kbd>Enter</kbd> play it · <kbd>T</kbd> move to top · <kbd>Alt</kbd>+<kbd>↑</kbd>/<kbd>↓</kbd> move · <kbd>Delete</kbd> remove · <kbd>/</kbd> search · <kbd>1</kbd>–<kbd>5</kbd> tabs · <kbd>D</kbd> theme · <kbd>?</kbd> help.",
            "<b>Mouse:</b> drag and drop to reorder, double-click to play, icon buttons with tooltips that show their shortcut.",
        ]),
        ("Themes and battery use", [
            "Light, dark or automatic theme; gradients, an animated equalizer and a slowly flowing now-playing card; portrait and landscape layouts; an adaptive launcher icon (with a themed variant).",
            "The title bar hides after a few seconds; pull down or tap its handle to bring it back. In the YouTube tab the bars scroll away so the page gets the whole screen.",
            "<b>Battery:</b> the screen is not kept on unless you switch <i>Nie wygaszaj ekranu</i> on; locks are held only while needed; the network updates to guests are calm; animations run only while music plays.",
        ]),
        ("Private by design", [
            "<b>No account, no tracking, no analytics, no ads.</b> The queue lives on the phone. The only traffic is YouTube's own and the local web page.",
            "The page is plain HTTP on your local network (no TLS): use a network you trust. Guests get random tokens; the host approves every proposal.",
            "<b>Open source</b> (AGPL-3.0). Components used: GeckoView, uBlock Origin, Ktor, Jetpack Compose and others, listed in the repository.",
        ]),
    ],
    shots_h="Party Queue in action", shots_sub="Select a screenshot to enlarge it. The app interface is in Polish.",
    shots_app="More Android screenshots", shots_web="More browser screenshots",
    shot_close="Close", shot_previous="Previous", shot_next="Next",
    cap=dict(
        queue=("The queue", "Now playing with volume, the queue and the search button."),
        search=("Search", "Two arrow buttons: play next or add to the end."),
        proposals=("Proposals", "Approve a guest's song as next or at the end."),
        invite=("Invite", "The QR code opens the guest page; promote guests to co-hosts."),
        youtube=("YouTube tab", "The real YouTube, an address bar, and the grey + button with its hint."),
        panel=("The + panel: a playlist or Mix", "Shuffle and set it as the current playlist."),
        panel_video=("The + panel: a video", "Play it next or add it to the end of the queue."),
        landscape=("Landscape", "The player on the left, the tabs on the right."),
        light=("Light theme", "Light, dark or automatic."),
        web_queue_dark=("Host page on a computer – dark", "Control playback and the queue side by side with a keyboard and mouse."),
        web_queue_light=("Host page – light", "Same page in the light theme."),
        web_search=("Search on the host page", "Next / end of the queue as icon buttons."),
        web_proposals=("Proposals on the host page", "Approve as next or at the end, or reject."),
        web_guests=("Guests", "Who is online; promote, demote or remove."),
        web_guest_queue=("The guest queue", "The live queue and what is playing."),
        web_guest_search=("A guest proposes a song", "The host decides."),
        web_mobile=("On phones", "The same page, in a phone layout."),
    ),
    inst_h="Install the APK",
    inst_sub="Party Queue is distributed directly on GitHub.",
    inst_steps=[
        ("Download the APK on the phone", f"Use the QR code above or <a href=\"{APK}\">download the APK</a> in the phone’s browser. Check that the download comes from the official GitHub release."),
        ("Allow the installation", "Open the downloaded <code>party-queue.apk</code>. If asked, go to <i>Settings → Apps → Special access → Install unknown apps</i> and allow installation from your browser or file manager. Only continue if you trust the source. You can revoke this permission afterwards."),
        ("Allow background playback", "Allow notifications on Android 13 and newer, then tap <i>Pozwól</i> (Allow) when the app asks to run in the background."),
        ("Connect and start the party", "Join the phone to Wi-Fi (or switch on its hotspot). Open the <i>YouTube</i> tab, pick a playlist, then show the QR code from the <i>Zaproś</i> tab. Guests must be on the same network."),
    ],
    verify_h="Check the download (optional)",
    copy="Copy commands", copied="Commands copied", copy_error="Select and copy the commands manually.",
    verify_p="Every release carries a checksum file. Put both files in one folder and run:",
    verify_cmds="# macOS / Linux\nshasum -a 256 -c party-queue.apk.sha256\n\n# Windows (PowerShell)\n(Get-FileHash party-queue.apk -Algorithm SHA256).Hash.ToLower()   # compare with the .sha256 file\n\n# or install from a computer\nadb install -r party-queue.apk",
    upd_h="Update",
    upd_sub="Install the latest APK over your current version to keep your queue and settings.",
    upd_steps=[
        ("Check which version you have", "<i>Settings → Apps → Party Queue</i> shows the version at the bottom. Find the latest version in the <a href=\"#download\">download section</a> or on the <a href=\"" + REPO + "/releases\">releases page</a>."),
        ("Download the new APK and open it", "Use the same QR code or link. Android installs it <b>over the old version</b>; your queue, guests and settings stay."),
        ("Get told about new versions", "On GitHub press <i>Watch → Custom → Releases</i> on the <a href=\"" + REPO + "\">repository</a>, or subscribe to the <a href=\"" + REPO + "/releases.atom\">releases feed</a> in any feed reader."),
    ],
    support_h="Free – and it stays that way",
    support_p="Party Queue is, and always will be, <b>completely free</b>: no ads, no paid features, no subscriptions, no accounts. I make it in my spare time. If you like what I do, you can buy me a coffee.",
    support_btn="☕ Buy me a coffee",
    support_note="Entirely optional – the app works the same for everyone.",
    faq_h="Frequently asked questions",
    faq=[
        ("Does it cost anything?", "No. There are no ads, paid features or subscriptions, and it will stay that way."),
        ("Can I use an iPhone as the host?", "No – the host must be an Android phone (Android 10+, 64-bit). Guests can use any phone, tablet or computer with a browser."),
        ("Can I trust an APK from outside the store?", "The <a href=\"" + REPO + "\">source code is open</a> (AGPL-3.0) and every release has a SHA-256 checksum you can compare. The app has no accounts, tracking or analytics. Android will still show a warning, because the file does not come from Google Play."),
        ("Do I need a Google account or an API key?", "No. The app reads the same public pages a browser does."),
        ("Can I use my private playlists?", "Public and unlisted playlists work without signing in. For a private one, sign in on the <i>YouTube</i> tab (experimental) – or set the playlist to <i>Unlisted</i> on YouTube, which is the easiest way."),
        ("Are there ads?", "No, uBlock Origin is built in. If one ever slips through, please report it on GitHub."),
        ("Is it legal?", "It is not affiliated with YouTube, Google or Mozilla. Using it may conflict with YouTube's Terms of Service; use it at your own risk and for private events."),
    ],
    help_h="If something goes wrong",
    help=[
        ("Guests cannot open the page.", "Check that they are on the same Wi-Fi as the host phone, and use the address shown in the <i>Zaproś</i> tab – the phone's address can change after it reconnects. Some routers and guest networks isolate devices from each other; switch on the host phone's hotspot and join it instead."),
        ("The music stops when the screen turns off.", "Allow notifications and press <i>Pozwól</i> on the banner (battery optimisation off for the app). On some phones also set the app to <i>Unrestricted</i> battery use in the system settings."),
        ("A song does not start.", "Wait 20 seconds: the app then shows why under the player (no internet, Data Saver, sleep mode…). YouTube itself sometimes delays the start of a video; songs that cannot be played are skipped after 45 seconds."),
    ],
    foot_l="Party Queue is free software (AGPL-3.0). Not affiliated with YouTube, Google or Mozilla.",
    foot_r=[("☕ Buy me a coffee", SUPPORT), ("Source", REPO), ("Report a problem", REPO + "/issues"), ("Changelog", REPO + "/blob/main/CHANGELOG.md"), ("Organisation", "https://github.com/party-queue")],
    top="Back to top",
)

T["pl"] = dict(
    lang="pl", other="en", other_name="English", locale="pl_PL",
    title="Party Queue – Jukebox na Androida z YouTube bez reklam",
    desc="Zamień telefon z Androidem w darmową szafę grającą. Goście skanują kod QR i proponują utwory z YouTube w przeglądarce. Ty wybierasz, co zagra. Bez reklam.",
    image_alt="Party Queue na Androida. Jeden telefon. Jedna kolejka. Wasze piosenki. Ekran aplikacji obok płyty winylowej.",
    nav=[("how", "Jak to działa"), ("screens", "Zrzuty ekranu"), ("faq", "Pytania"), ("features", "Funkcje")],
    download="Pobierz",
    nav_label="Sekcje strony", skip="Przejdź do treści",
    theme_label="Motyw kolorystyczny", theme=("Auto", "Jasny", "Ciemny"),
    eyebrow="Imprezowy jukebox na Androida",
    h1="Jeden telefon.<br>Jedna kolejka.<br><span>Wasze piosenki.</span>",
    lead="Goście skanują kod QR i proponują utwory z YouTube na swoich telefonach. Ty wybierasz, co zagra dalej. Bez reklam.",
    hero_dl="Pobierz na Androida", hero_how="Jak to działa",
    video_label="Party Queue w akcji — film promocyjny",
    video_expand="Powiększ film",
    req="Android 10+ (arm64)", free="Za darmo i z otwartym kodem",
    dl_h="Pobierz Party Queue",
    dl_sub="Pobierz plik APK na telefon lub tablet z Androidem, z którego będziesz odtwarzać muzykę.",
    dl_btn="Pobierz APK", qr_main="Zeskanuj kod telefonem gospodarza, aby pobrać APK.",
    latest="Wersja {v} · {date} · {mb} MB", latest_no_size="Wersja {v} · {date}",
    latest_fallback="APK · ok. 225 MB",
    dl_links=[("Instalacja", "#install"), ("Aktualizacja", "#update"), ("Pomoc", "#help"),
              ("Informacje o wydaniach", REPO + "/releases"), ("Suma kontrolna SHA-256", SHA)],
    why_h="Dlaczego stworzyłem Party Queue",
    pains=["Ktoś przełącza piosenkę w połowie, bo telefon leżał pod ręką.",
           "Reklama wchodzi w najlepszym momencie wieczoru.",
           "Każdy ma swoją propozycję, ale nikt nie chce instalować aplikacji i zakładać konta na jedną noc."],
    story=["Na swoje 35. urodziny chciałem, żeby każdy mógł podejść, dorzucić piosenkę i zobaczyć, kiedy zagra.",
           "Zależało mi, żeby goście nie musieli nic instalować ani zakładać kont, a muzyka grała bez reklam. Dlatego w sześć dni, od 7 do 12 października 2026, napisałem Party Queue."],
    story_by="Michał Mleczko, autor Party Queue",
    story_link=("Przeczytaj, jak powstało", STORY),
    reasons_h="Dlaczego Party Queue?",
    reasons=[("Goście nic nie instalują", "Wystarczy zeskanować kod QR, wpisać imię i wybrać utwór w przeglądarce."),
             ("Ty układasz kolejkę", "Zatwierdzaj utwory, zmieniaj ich kolejność lub zaproś kogoś do współprowadzenia."),
             ("YouTube bez reklam", "Kolejny utwór wczytuje się, gdy gra poprzedni, nawet przy wyłączonym ekranie.")],
    how_h="Jak to działa",
    how_sub="Gościom wystarczy przeglądarka i dostęp do tej samej sieci Wi-Fi.",
    how=[("Przygotuj telefon gospodarza", "Zainstaluj Party Queue, podłącz telefon do głośników i połącz się z Wi-Fi lub włącz hotspot."),
         ("Ułóż kolejkę", "Otwórz playlistę z YouTube lub wyszukaj piosenki w aplikacji. Dodaj utwory i wybierz, co zagra dalej."),
         ("Zaproś gości", "Pokaż kod QR z karty <i>Zaproś</i>. Goście w tej samej sieci skanują kod, wpisują imię i proponują piosenki z przeglądarki.")],
    feat_h="Poznaj funkcje",
    groups=[
        ("Gra YouTube – bez reklam", [
            "<b>Odtwarzanie bez reklam</b> w osadzonym silniku Firefoksa (GeckoView) z wbudowanym uBlock Origin. Bez konta Google i bez klucza API.",
            "<b>Gra przy wyłączonym ekranie</b> (usługa na pierwszym planie i powiadomienie). Blokady procesora i Wi-Fi są trzymane tylko wtedy, gdy są potrzebne.",
            "<b>Natychmiastowa zmiana piosenki:</b> następna jest już wczytana w ukrytym, drugim odtwarzaczu. YouTube każe osobom z blokadą reklam czekać 5–13 s na start filmu; w ten sposób to czekanie znika.",
            "<b>Płynne przejścia:</b> gdy przeskakujesz, wracasz albo włączasz piosenkę od razu, stara cichnie (2 s), a nowa narasta. Piosenka, która skończy się sama, przełącza się natychmiast.",
            "<b>Dobry dźwięk:</b> najlepszy strumień audio, jaki daje YouTube (Opus, ok. 160 kb/s). Obraz jest maleńki (144p) i domyślnie ukryty, żeby oszczędzać energię; jeden przycisk przełącza: ukryty → mały → pełny ekran.",
            "<b>Pauza zostaje pauzą.</b> Po 10 minutach odtwarzacze są zwalniane, żeby oszczędzać baterię; <i>play</i> wznawia od tego samego miejsca.",
            "<b>Suwak głośności</b> głośności multimediów telefonu (idzie za przyciskami głośności); stuknięcie głośnika wycisza.",
            "<b>Mówi, co jest nie tak:</b> jeśli piosenka nie ruszyła po 20 s, aplikacja podaje powód – brak internetu, sieć bez dostępu, Oszczędzanie danych, uśpienie Androida, tryb oszczędzania baterii albo po prostu wolny start. Piosenki, których nie da się odtworzyć, są pomijane po 45 s.",
            "Okienka cookies są odrzucane automatycznie; kolejka przetrwa restart (wraca zatrzymana).",
        ]),
        ("Kolejka pod Twoją kontrolą", [
            "<b>Playlisty:</b> otwórz dowolną publiczną lub niepubliczną playlistę YouTube i wybierz <i>Ustaw jako aktualną playlistę</i>. Utwory zachowują kolejność z YouTube (losowa kolejność to przełącznik); wczytuje się ok. 100 pierwszych. Miksy YouTube można importować ze strony filmu. Playlisty prywatne działają po zalogowaniu (eksperymentalnie – najłatwiej ustawić je jako <i>Niepubliczne</i>).",
            "<b>Wyszukiwanie w aplikacji:</b> <i>Szukaj piosenki do dodania</i> otwiera pełnoekranowe wyszukiwanie (tytuł, wykonawca albo wklejony link). Każdy wynik ma dwa przyciski z ikonką – strzałka na początek listy (<b>zagraj jako następną</b>) i strzałka na koniec (<b>na koniec kolejki</b>). Wyszukiwanie zostaje otwarte, więc dodasz kilka piosenek pod rząd.",
            "<b>Karta YouTube:</b> prawdziwy mobilny YouTube z <b>paskiem adresu</b> (wpisz wyszukiwanie albo wklej link do filmu lub playlisty). Strona zajmuje cały ekran – paski aplikacji przewijają się razem z nią. Okrągły przycisk <b>+</b> jest szary, gdy na stronie nie ma czego dodać; na playliście lub filmie wysuwa się panel (playlista: losowa kolejność i <i>ustaw jako aktualną</i>; film: <i>następna</i> / <i>na koniec kolejki</i>), który potem znika.",
            "<b>Gesty na kolejce:</b> stuknij piosenkę, by przenieść ją na górę, przesuń w prawo, by zagrać od razu, w lewo, by usunąć; przytrzymaj i przeciągnij, by zmienić kolejność (lista przewija się przy brzegach). Od czasu do czasu pierwszy wiersz delikatnie pokazuje, jak to działa. <i>Wyczyść</i> czyści kolejkę (po zapytaniu); <i>Powtarzaj</i> uzupełnia ją z playlisty.",
            "<b>Propozycje</b> gości czekają w karcie <i>Propozycje</i>. Zatwierdzasz każdą jako <b>następną</b> albo <b>na koniec</b>, albo odrzucasz.",
            "Miniaturki wszędzie; długie tytuły przewijają się powoli, żebyś mógł je przeczytać (stoją w miejscu, jeśli wyłączysz animacje w Androidzie).",
        ]),
        ("Goście wchodzą przez link, nie przez aplikację", [
            "Telefon udostępnia <b>stronę WWW w sieci lokalnej</b> (<code>http://192.168.x.x:8080/</code>). Karta <i>Zaproś</i> pokazuje jej <b>kod QR</b>, adres, <i>Udostępnij link</i> i <i>Kopiuj</i> oraz pozwala wybrać sieć, jeśli telefon ma ich kilka.",
            "Gość wpisuje <b>imię</b> i jest w środku – bez kodu, bez konta, bez instalowania. Działa na telefonach, tabletach i komputerach.",
            "Goście widzą <b>kolejkę na żywo</b> i co gra, <b>szukają na YouTube</b>, <b>proponują piosenki</b> (do 5 oczekujących, bez duplikatów), śledzą swoje propozycje i mogą <b>poprosić o uprawnienia hosta</b>.",
            "Możesz zamknąć drzwi (<i>Przyjmuj nowych gości</i>), zobaczyć, kto jest online, usunąć każdego i <b>zrobić z dowolnego gościa współhosta</b> jednym dotknięciem – bez prośby. Jego strona przeładuje się w tryb hosta; możesz mu to odebrać w każdej chwili.",
            "Jeśli router izoluje urządzenia w Wi-Fi, użyj hotspotu na telefonie.",
        ]),
        ("Prowadź z laptopa albo innego telefonu", [
            "<b>Współhost ma takie same uprawnienia jak host</b>: play/pauza, przewijanie (kliknięcie paska postępu), poprzedni/następny, powtarzanie, głośność; przesuwanie, granie od razu, usuwanie i czyszczenie kolejki; zatwierdzanie propozycji i innych współhostów; wczytanie playlisty z linku; szukanie i dodawanie piosenek jako następnych lub na koniec.",
            "Strona jest <b>responsywna</b>: układ na telefon i dwukolumnowy na komputer, motyw jasny/ciemny/auto, pasek przy utracie połączenia i automatyczne łączenie ponownie.",
            "<b>Klawiatura:</b> <kbd>Spacja</kbd> play/pauza · <kbd>N</kbd> / <kbd>P</kbd> następny / poprzedni · <kbd>R</kbd> powtarzanie · <kbd>+</kbd> <kbd>−</kbd> głośność · <kbd>M</kbd> wyciszenie · <kbd>↑</kbd> <kbd>↓</kbd> albo <kbd>J</kbd> <kbd>K</kbd> wybór piosenki · <kbd>Enter</kbd> zagraj ją · <kbd>T</kbd> na górę · <kbd>Alt</kbd>+<kbd>↑</kbd>/<kbd>↓</kbd> przesuń · <kbd>Delete</kbd> usuń · <kbd>/</kbd> szukaj · <kbd>1</kbd>–<kbd>5</kbd> karty · <kbd>D</kbd> motyw · <kbd>?</kbd> pomoc.",
            "<b>Mysz:</b> przeciąganie do zmiany kolejności, dwuklik odtwarza, przyciski z ikonkami i podpowiedziami ze skrótem.",
        ]),
        ("Wygląd i zużycie baterii", [
            "Motyw jasny, ciemny albo automatyczny; gradienty, animowany equalizer i powoli płynąca karta „teraz gra”; układ pionowy i poziomy; adaptacyjna ikona aplikacji (także w wersji monochromatycznej).",
            "Pasek tytułowy chowa się po kilku sekundach; przeciągnij w dół lub stuknij jego uchwyt, żeby wrócił. W karcie YouTube paski przewijają się ze stroną, więc dostaje ona cały ekran.",
            "<b>Bateria:</b> ekran nie jest trzymany włączony, dopóki nie włączysz <i>Nie wygaszaj ekranu</i>; blokady tylko wtedy, gdy trzeba; spokojne aktualizacje dla gości; animacje tylko podczas grania.",
        ]),
        ("Prywatność od początku", [
            "<b>Bez konta, bez śledzenia, bez analityki, bez reklam.</b> Kolejka mieszka w telefonie. Jedyny ruch to YouTube i lokalna strona WWW.",
            "Strona działa przez zwykłe HTTP w sieci lokalnej (bez TLS): używaj zaufanej sieci. Goście dostają losowe tokeny; host zatwierdza każdą propozycję.",
            "<b>Otwarte oprogramowanie</b> (AGPL-3.0). Użyte składniki: GeckoView, uBlock Origin, Ktor, Jetpack Compose i inne – lista w repozytorium.",
        ]),
    ],
    shots_h="Party Queue w akcji", shots_sub="Wybierz zrzut ekranu, aby zobaczyć go w powiększeniu.",
    shots_app="Więcej zrzutów z Androida", shots_web="Więcej zrzutów z przeglądarki",
    shot_close="Zamknij", shot_previous="Poprzedni", shot_next="Następny",
    cap=dict(
        queue=("Kolejka", "Teraz gra, głośność, kolejka i przycisk wyszukiwania."),
        search=("Wyszukiwanie", "Dwa przyciski ze strzałkami: jako następna albo na koniec."),
        proposals=("Propozycje", "Zatwierdź piosenkę gościa jako następną albo na koniec."),
        invite=("Zaproś", "Kod QR otwiera stronę gości; awansuj gości na współhostów."),
        youtube=("Karta YouTube", "Prawdziwy YouTube, pasek adresu i szary przycisk + z dymkiem."),
        panel=("Panel +: playlista lub Mix", "Losowa kolejność i ustawienie jako aktualnej playlisty."),
        panel_video=("Panel +: film", "Zagraj jako następny albo dodaj na koniec kolejki."),
        landscape=("Widok poziomy", "Odtwarzacz po lewej, karty po prawej."),
        light=("Motyw jasny", "Jasny, ciemny albo automatyczny."),
        web_queue_dark=("Strona hosta na komputerze – ciemna", "Steruj odtwarzaniem i kolejką za pomocą klawiatury i myszy."),
        web_queue_light=("Strona hosta – jasna", "Ta sama strona w jasnym motywie."),
        web_search=("Wyszukiwanie na stronie hosta", "Następna / na koniec kolejki jako przyciski z ikonami."),
        web_proposals=("Propozycje na stronie hosta", "Zatwierdź jako następną lub na koniec albo odrzuć."),
        web_guests=("Goście", "Kto jest online; awansuj, odbierz uprawnienia lub usuń."),
        web_guest_queue=("Widok gościa", "Kolejka na żywo i co aktualnie gra."),
        web_guest_search=("Gość proponuje piosenkę", "Decyduje host."),
        web_mobile=("Na telefonach", "Ta sama strona w układzie na telefon."),
    ),
    inst_h="Zainstaluj plik APK",
    inst_sub="Party Queue pobierasz bezpośrednio z GitHuba.",
    inst_steps=[
        ("Pobierz APK na telefon", f"Użyj kodu QR powyżej lub <a href=\"{APK}\">pobierz APK</a> w przeglądarce telefonu. Sprawdź, czy plik pochodzi z oficjalnego wydania na GitHubie."),
        ("Zezwól na instalację", "Otwórz pobrany <code>party-queue.apk</code>. Jeśli Android poprosi o zgodę, otwórz <i>Ustawienia → Aplikacje → Specjalny dostęp → Instalowanie nieznanych aplikacji</i>. Zezwól na instalację z przeglądarki lub menedżera plików tylko wtedy, gdy ufasz źródłu. Po instalacji możesz cofnąć zgodę."),
        ("Zezwól na odtwarzanie w tle", "W Androidzie 13 lub nowszym zezwól na powiadomienia. Gdy aplikacja poprosi o zgodę na pracę w tle, wybierz <i>Pozwól</i>."),
        ("Połącz i zacznij imprezę", "Połącz telefon z Wi-Fi (albo włącz hotspot). Otwórz kartę <i>YouTube</i>, wybierz playlistę i pokaż kod QR z karty <i>Zaproś</i>. Goście muszą być w tej samej sieci."),
    ],
    verify_h="Sprawdź pobrany plik (opcjonalnie)",
    copy="Kopiuj polecenia", copied="Skopiowano polecenia", copy_error="Zaznacz i skopiuj polecenia ręcznie.",
    verify_p="Każde wydanie ma plik z sumą kontrolną. Połóż oba pliki w jednym folderze i uruchom:",
    verify_cmds="# macOS / Linux\nshasum -a 256 -c party-queue.apk.sha256\n\n# Windows (PowerShell)\n(Get-FileHash party-queue.apk -Algorithm SHA256).Hash.ToLower()   # porównaj z plikiem .sha256\n\n# albo instalacja z komputera\nadb install -r party-queue.apk",
    upd_h="Aktualizacja",
    upd_sub="Zainstaluj najnowszy plik APK na obecnej wersji, aby zachować kolejkę i ustawienia.",
    upd_steps=[
        ("Sprawdź, jaką masz wersję", "<i>Ustawienia → Aplikacje → Party Queue</i> pokazuje wersję na dole. Najnowszą wersję znajdziesz w <a href=\"#download\">sekcji pobierania</a> lub na <a href=\"" + REPO + "/releases\">stronie wydań</a>."),
        ("Pobierz nowy APK i otwórz go", "Użyj tego samego kodu QR lub linku. Android zainstaluje go <b>na starej wersji</b>; kolejka, goście i ustawienia zostają."),
        ("Dowiaduj się o nowych wersjach", "Na GitHubie wybierz <i>Watch → Custom → Releases</i> w <a href=\"" + REPO + "\">repozytorium</a> albo zasubskrybuj <a href=\"" + REPO + "/releases.atom\">kanał wydań</a> w dowolnym czytniku."),
    ],
    support_h="Darmowa – i tak zostanie",
    support_p="Party Queue jest i zawsze będzie <b>w pełni darmowa</b>: bez reklam, bez płatnych funkcji, bez subskrypcji, bez kont. Robię ją w wolnym czasie. Jeśli podoba Ci się to, co robię, możesz postawić mi kawę.",
    support_btn="☕ Postaw mi kawę",
    support_note="Całkowicie dobrowolnie – aplikacja działa tak samo dla wszystkich.",
    faq_h="Najczęstsze pytania",
    faq=[
        ("Czy to coś kosztuje?", "Nie. Nie ma reklam, płatnych funkcji ani subskrypcji i tak zostanie."),
        ("Czy iPhone może być gospodarzem?", "Nie – gospodarzem musi być telefon z Androidem (10+, 64-bitowy). Goście mogą używać dowolnego telefonu, tabletu lub komputera z przeglądarką."),
        ("Czy mogę zaufać plikowi APK spoza sklepu?", "<a href=\"" + REPO + "\">Kod źródłowy jest otwarty</a> (AGPL-3.0), a każde wydanie ma sumę kontrolną SHA-256, którą możesz porównać. Aplikacja nie ma kont, śledzenia ani analityki. Android i tak pokaże ostrzeżenie, bo plik nie pochodzi z Google Play."),
        ("Czy potrzebuję konta Google albo klucza API?", "Nie. Aplikacja czyta te same publiczne strony co przeglądarka."),
        ("Czy mogę używać prywatnych playlist?", "Playlisty publiczne i niepubliczne działają bez logowania. Dla prywatnej zaloguj się w karcie <i>YouTube</i> (eksperymentalnie) – albo ustaw playlistę na YouTube jako <i>Niepubliczną</i>, co jest najłatwiejsze."),
        ("Czy są reklamy?", "Nie, uBlock Origin jest wbudowany. Jeśli któraś się przedrze, zgłoś to na GitHubie."),
        ("Czy to legalne?", "Projekt nie jest powiązany z YouTube, Google ani Mozillą. Korzystanie z niego może naruszać regulamin YouTube; używasz go na własną odpowiedzialność i do prywatnych wydarzeń."),
    ],
    help_h="Gdy coś nie działa",
    help=[
        ("Goście nie mogą otworzyć strony.", "Sprawdź, czy są w tym samym Wi-Fi co telefon gospodarza, i użyj adresu z karty <i>Zaproś</i> – adres telefonu może się zmienić po ponownym połączeniu. Niektóre routery i sieci dla gości izolują urządzenia od siebie; włącz hotspot na telefonie gospodarza i połącz się z nim."),
        ("Muzyka przestaje grać po wygaszeniu ekranu.", "Zezwól na powiadomienia i naciśnij <i>Pozwól</i> na pasku (wyłączona optymalizacja baterii dla aplikacji). Na niektórych telefonach ustaw też w ustawieniach systemu zużycie baterii aplikacji na <i>Bez ograniczeń</i>."),
        ("Piosenka nie startuje.", "Poczekaj 20 sekund: aplikacja pokaże wtedy pod odtwarzaczem powód (brak internetu, Oszczędzanie danych, tryb uśpienia…). YouTube sam czasem opóźnia start filmu; piosenki, których nie da się odtworzyć, są pomijane po 45 sekundach."),
    ],
    foot_l="Party Queue to wolne oprogramowanie (AGPL-3.0). Niepowiązane z YouTube, Google ani Mozillą.",
    foot_r=[("☕ Postaw mi kawę", SUPPORT), ("Kod źródłowy", REPO), ("Zgłoś problem", REPO + "/issues"), ("Lista zmian", REPO + "/blob/main/CHANGELOG.md"), ("Organizacja", "https://github.com/party-queue")],
    top="Do góry",
)

FEATURED = ["queue", "invite", "web_guest_queue"]
APP_ORDER = ["search", "proposals", "youtube", "panel", "panel_video", "light", "landscape"]
WEB_ORDER = ["web_queue_dark", "web_queue_light", "web_search", "web_proposals", "web_guests", "web_guest_search", "web_mobile"]


def screen_path(key):
    return f"assets/img/screens/{('app-' + key if not key.startswith('web_') else key).replace('_', '-')}.jpg"


def screenshots(t, keys):
    figures = []
    for key in keys:
        path = screen_path(key)
        if not os.path.exists(os.path.join(ROOT, path)):
            continue
        title, description = map(html.escape, t["cap"][key])
        shape = "wide" if key.startswith("web_") or key == "landscape" else "portrait"
        figures.append(f'''
<figure class="{shape}">
  <a class="shot" href="../{path}">
    <span class="shot-media"><img loading="lazy" decoding="async" src="../{path}" alt="{description}"></span>
    <span class="shot-title">{title}</span>
  </a>
  <figcaption>{description}</figcaption>
</figure>''')
    return "".join(figures)


def gallery(t):
    out = [f'<div class="gallery featured">{screenshots(t, FEATURED)}</div>']
    for keys, label in ((APP_ORDER, t["shots_app"]), (WEB_ORDER, t["shots_web"])):
        figures = screenshots(t, keys)
        if figures:
            out.append(f'<details class="more-shots"><summary>{label}</summary><div class="gallery">{figures}</div></details>')
    return "\n".join(out)


def steps(items, heading="h3"):
    return "\n".join(f"<li><{heading}>{title}</{heading}><p>{description}</p></li>" for title, description in items)


PICKER = dict(
    lang="", title="Party Queue – Android jukebox / Szafa grająca na Androida",
    desc="One phone. One queue. Everyone’s songs. / Jeden telefon. Jedna kolejka. Wasze piosenki.",
    image_alt="Party Queue – Android jukebox / Szafa grająca na Androida",
)


def preview(t):
    return f'{SITE}/assets/img/party-queue-{t["lang"] or "home"}.jpg'


def metadata(t):
    lang = t["lang"]
    url = f"{SITE}/{lang}/" if lang else SITE + "/"
    title, desc, alt = (html.escape(t[k]) for k in ("title", "desc", "image_alt"))
    locales = ""
    if lang:
        locales = f'''<meta property="og:locale" content="{t["locale"]}">
<meta property="og:locale:alternate" content="{T[t["other"]]["locale"]}">'''
    return f'''<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="max-image-preview:large">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="pl" href="{SITE}/pl/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Party Queue">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
{locales}
<meta property="og:image" content="{preview(t)}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{alt}">
<meta property="og:video" content="{SITE}/assets/video/promo-{L}.mp4">
<meta property="og:video:type" content="video/mp4">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{preview(t)}">
<meta name="twitter:image:alt" content="{alt}">'''


def app_schema(t):
    return json.dumps({
        "@context": "https://schema.org", "@type": "MobileApplication",
        "name": "Party Queue", "description": t["desc"],
        "url": f'{SITE}/{t["lang"]}/', "image": preview(t),
        "screenshot": f'{SITE}/{screen_path("queue")}',
        "applicationCategory": "MultimediaApplication", "operatingSystem": "Android 10+",
        "downloadUrl": APK, "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": 0, "priceCurrency": "PLN"},
    }, ensure_ascii=False, indent=2)


def icon(name):
    return f'<svg class="icon" width="20" height="20" aria-hidden="true"><use href="../assets/icons.svg#{name}"/></svg>'


def page(t):
    L, O = t["lang"], t["other"]
    nav = "".join(f'<a href="#{anchor}">{label}</a>' for anchor, label in t["nav"])
    pains = "".join(f"<li>{item}</li>" for item in t["pains"])
    story = "".join(f"<p>{item}</p>" for item in t["story"])
    reasons = "".join(f"<li>{icon(symbol)}<div><h3>{title}</h3><p>{text}</p></div></li>"
                      for symbol, (title, text) in zip(("qr", "list", "music"), t["reasons"]))
    themes = "".join(f'<option value="{value}">{label}</option>' for value, label in zip(("auto", "light", "dark"), t["theme"]))
    feats = "".join(
        f'<details><summary>{title}</summary><ul>' + "".join(f"<li>{item}</li>" for item in items) + "</ul></details>"
        for title, items in t["groups"])
    links = "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in t["dl_links"])
    faq, trouble = ("".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t[key]) for key in ("faq", "help"))
    foot = "".join(f'<a href="{u}">{n}</a>' for n, u in t["foot_r"])
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{metadata(t)}
<link rel="icon" type="image/svg+xml" href="../assets/img/icon.svg">
<link rel="preload" href="../assets/fonts/plus-jakarta-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">{app_schema(t)}</script>
<script>
  try {{
    const theme = localStorage.getItem('pqTheme');
    if (theme === 'light' || theme === 'dark') document.documentElement.dataset.theme = theme;
  }} catch {{}}
</script>
<link rel="stylesheet" href="../{STYLE}">
<script src="../{SCRIPT}" defer></script>
</head>
<body>
<a class="skip" href="#top">{t["skip"]}</a>
<header class="top"><div class="wrap header-inner">
  <a class="brand" href="#top"><img src="../assets/img/icon.svg" alt="" width="36" height="36">Party Queue</a>
  <div class="preferences">
    <a class="language" href="../{O}/" hreflang="{O}" lang="{O}" aria-label="{O.upper()} – {t["other_name"]}" title="{t["other_name"]}" data-lang="{O}">{icon("globe")}{O.upper()}</a>
    <label class="theme" hidden>{icon("theme")}<select id="theme" aria-label="{t["theme_label"]}" title="{t["theme_label"]}">{themes}</select></label>
    <a class="btn primary nav-cta" href="#download">{icon("download")}{t["download"]}</a>
    <button class="menu" type="button" aria-label="{t["nav_label"]}" aria-controls="navigation" aria-expanded="false" hidden>{icon("menu")}</button>
  </div>
  <nav class="main" id="navigation" aria-label="{t["nav_label"]}">{nav}<a class="mobile-download" href="#download">{t["download"]}</a></nav>
</div></header>

<main id="top" tabindex="-1">
<section class="hero"><div class="wrap hero-grid">
  <div class="hero-copy">
    <p class="eyebrow">{icon("wave")}{t["eyebrow"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <div class="cta">
      <a class="btn primary" href="#download">{icon("android")}{t["hero_dl"]}</a>
      <a class="btn secondary" href="#how">{icon("play")}{t["hero_how"]}</a>
    </div>
    <p class="meta">{t["req"]} <span>·</span> <a href="{REPO}">{t["free"]}</a></p>
  </div>
  <div class="hero-art hero-video">
    <video autoplay muted loop playsinline preload="metadata" poster="../assets/video/poster-{L}.jpg" aria-label="{t["video_label"]}">
      <source src="../assets/video/promo-{L}.mp4" type="video/mp4">
    </video>
    <button class="video-expand" type="button" aria-pressed="false" aria-label="{t["video_expand"]}" title="{t["video_expand"]}" data-expand-label="{t["video_expand"]}" data-close-label="{t["shot_close"]}"><span class="icon-expand">{icon("expand")}</span><span class="icon-close">{icon("close")}</span></button>
  </div>
</div></section>

<section id="reasons"><div class="wrap">
  <h2 class="sr-only">{t["reasons_h"]}</h2>
  <ul class="reasons" role="list">{reasons}</ul>
</div></section>

<section class="section how" id="how"><div class="wrap">
  <h2>{t["how_h"]}</h2>
  <p class="sub">{t["how_sub"]}</p>
  <ol class="steps setup-steps" role="list">{steps(t["how"])}</ol>
</div></section>

<section class="section screenshots" id="screens"><div class="wrap">
  <h2>{t["shots_h"]}</h2>
  <p class="sub">{t["shots_sub"]}</p>
  {gallery(t)}
</div></section>

<section class="section" id="download"><div class="wrap">
  <div class="download-panel">
    <div>
      <h2>{t["dl_h"]}</h2>
      <p class="sub">{t["dl_sub"]}</p>
      <a class="btn primary" href="{APK}">{icon("download")}{t["dl_btn"]}</a>
      <p class="meta" data-latest="{t["latest"]}" data-latest-no-size="{t["latest_no_size"]}">{t["latest_fallback"]}</p>
      <ul class="link-list" role="list">{links}</ul>
    </div>
    <figure class="download-qr">
      <img src="../assets/img/qr-download.svg" alt="" width="164" height="164" loading="lazy">
      <figcaption>{t["qr_main"]}</figcaption>
    </figure>
  </div>

  <div id="install" class="reading install">
    <h3>{t["inst_h"]}</h3>
    <p class="sub">{t["inst_sub"]}</p>
    <ol class="steps guide-steps" role="list">{steps(t["inst_steps"], "h4")}</ol>
    <details class="verify">
      <summary>{t["verify_h"]}</summary>
      <p>{t["verify_p"]}</p>
      <div class="copy-tools">
        <button class="btn secondary" type="button" data-copy data-success="{t["copied"]}" data-error="{t["copy_error"]}" hidden>{t["copy"]}</button>
        <span role="status"></span>
      </div>
      <pre><code>{html.escape(t["verify_cmds"])}</code></pre>
    </details>
  </div>
</div></section>

<section class="section" id="faq"><div class="wrap reading">
  <h2>{t["faq_h"]}</h2>
  <div class="disclosures">{faq}</div>
</div></section>

<section class="section" id="features"><div class="wrap reading">
  <h2>{t["feat_h"]}</h2>
  <div class="disclosures">{feats}</div>
</div></section>

<section class="section" id="update"><div class="wrap reading">
  <h2>{t["upd_h"]}</h2>
  <p class="sub">{t["upd_sub"]}</p>
  <ol class="steps guide-steps" role="list">{steps(t["upd_steps"])}</ol>

  <h2 class="help-h" id="help">{t["help_h"]}</h2>
  <div class="disclosures">{trouble}</div>
</div></section>

<section class="section why" id="why"><div class="wrap why-grid">
  <div>
    <h2>{t["why_h"]}</h2>
    <ul class="pains" role="list">{pains}</ul>
  </div>
  <div class="story">
    {story}
    <p class="story-by">{t["story_by"]}</p>
    <a href="{t["story_link"][1]}">{t["story_link"][0]}</a>
  </div>
</div></section>

<section class="section" id="support"><div class="wrap"><div class="support">
  <h2>{t["support_h"]}</h2>
  <p>{t["support_p"]}</p>
  <a class="btn secondary" href="{SUPPORT}">{t["support_btn"]}</a>
  <p class="meta">{t["support_note"]}</p>
</div></div></section>
</main>

<footer><div class="wrap">
  <p>{t["foot_l"]}</p>
  <div class="footer-links">{foot}<a href="#top">{t["top"]} ↑</a></div>
</div></footer>

<dialog id="shot-viewer" aria-label="{t["shots_h"]}">
  <div class="viewer-toolbar">
    <span class="position"></span>
    <button class="btn secondary" type="button" data-previous>{t["shot_previous"]}</button>
    <button class="btn secondary" type="button" data-next>{t["shot_next"]}</button>
    <form method="dialog"><button class="btn secondary" autofocus>{t["shot_close"]}</button></form>
  </div>
  <figure>
    <img alt="">
    <figcaption aria-live="polite" aria-atomic="true"><strong></strong><span></span></figcaption>
  </figure>
</dialog>

</body>
</html>
'''


for L in ("en", "pl"):
    os.makedirs(os.path.join(ROOT, L), exist_ok=True)
    with open(os.path.join(ROOT, L, "index.html"), "w", encoding="utf-8") as f:
        f.write(page(T[L]))

with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
    f.write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{metadata(PICKER)}
<link rel="icon" type="image/svg+xml" href="assets/img/icon.svg">
<script>
  const query = new URLSearchParams(location.search);
  if (!query.has('choose')) {{
    let saved;
    try {{ saved = localStorage.getItem('pqLang'); }} catch {{}}
    const language = saved === 'pl' || saved === 'en'
      ? saved
      : /^pl(?:-|$)/i.test(navigator.language) ? 'pl' : 'en';
    location.replace(language + '/' + location.search + location.hash);
  }}
</script>
<link rel="stylesheet" href="{STYLE}">
</head>
<body class="language-page">
<main class="language-picker">
  <img src="assets/img/icon.svg" alt="" width="80" height="80">
  <h1>Party Queue</h1>
  <p>One phone. One queue. Everyone’s songs.<br><span lang="pl">Jeden telefon. Jedna kolejka. Wasze piosenki.</span></p>
  <div class="cta">
    <a class="btn secondary" href="en/" hreflang="en" lang="en" data-lang="en">English</a>
    <a class="btn secondary" href="pl/" hreflang="pl" lang="pl" data-lang="pl">Polski</a>
  </div>
</main>
<script src="{SCRIPT}" defer></script>
</body>
</html>
''')

with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as f:
    f.write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>404 – Party Queue</title>'
            '<body style="margin:0;min-height:100vh;display:grid;place-items:center;background:#130a26;color:#f3ecff;font:18px system-ui;text-align:center">'
            '<div><h1>404</h1><p>This page does not exist. / Tej strony nie ma.</p><p><a style="color:#c4a3ff" href="/">Party Queue</a></p></div></body>')

with open(os.path.join(ROOT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
''')
    for t in (PICKER, *T.values()):
        path = t["lang"] + "/" if t["lang"] else ""
        f.write(f'''  <url>
    <loc>{SITE}/{path}</loc>
    <xhtml:link rel="alternate" hreflang="en" href="{SITE}/en/"/>
    <xhtml:link rel="alternate" hreflang="pl" href="{SITE}/pl/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/"/>
    <image:image><image:loc>{preview(t)}</image:loc></image:image>
  </url>
''')
    f.write("</urlset>\n")
print("built")
