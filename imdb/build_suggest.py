#!/usr/bin/env python3
"""Generate suggest-1.md from imdb-watchlist.csv.

Usage:  python3 build_suggest.py            (run from this folder)
Re-run after exporting a fresh watchlist; categories are rebuilt automatically.
Titles listed by name below that are no longer in the CSV are skipped (and reported).
"""
import csv
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "imdb-watchlist.csv")
OUT_PATH = os.path.join(HERE, "suggest-1.md")

SERIES_TYPES = {"TV Series", "TV Mini Series"}
MOVIE_TYPES = {"Movie", "TV Movie", "Video"}
SHORT_TYPES = {"Short", "TV Short"}

# Usual episode length for series where IMDb lists no runtime
APPROX_RUNTIME = {
    "Solo Leveling": 24, "Orb: On the Movements of the Earth": 24,
    "Alternatino with Arturo Castro": 22, "Golgo 13": 24, "Spicy City": 22,
    "Dark Matter": 50, "Midnight Suns: Prequel Shorts": 5,
}

# Nicer display names
ALIAS = {
    "Kumare": "Kumaré",
    "Falling Leaves": "Falling Leaves (Giorgobistve)",
    "Pastorale": "Pastorale (Pastorali)",
    "The Human Condition I: No Greater Love": "The Human Condition I",
    "Nausicaä of the Valley of the Wind": "Nausicaä of the Valley of the Wind",
    "Jamon Jamon": "Jamón Jamón",
    "Tetri bairagebi": "Tetri bairagebi (White Flags)",
    "Didi mtsvane veli": "Didi mtsvane veli (The Great Green Valley)",
    "Maradisobis kanoni": "Maradisobis kanoni (The Law of Eternity)",
    "Dakarguli samotkhe": "Dakarguli samotkhe (Lost Paradise)",
    "Martokhela monadire": "Martokhela monadire (The Lonely Hunter)",
    "Kagemusha: The Shadow Warrior": "Kagemusha",
    "Interstella 5555: The 5tory of the 5ecret 5tar 5ystem": "Interstella 5555",
    "The Internet's Own Boy: The Story of Aaron Swartz": "The Internet's Own Boy (Aaron Swartz)",
    "Bardo: False Chronicle of a Handful of Truths": "Bardo",
}

NOTES = {
    "Kumare": "Fake guru experiment, funny and moving",
    "Legend of the Galactic Heroes": "Epic space opera, 110 eps",
    "Rurouni Kenshin: Trust & Betrayal": "4 OVAs, finishable",
    "Paranoia Agent": "Satoshi Kon, 13 eps",
    "Twilight Q": "2 eps, about 1 hour total",
    "Uzumaki": "Junji Ito horror, 4 eps",
    "Golden Boy": "Comedy, 6 eps",
    "Cyber City Oedo 808": "90s cyberpunk OVA, 3 eps",
    "Orb: On the Movements of the Earth": "Astronomy and heresy, 15th c.",
    "Castlevania": "Western studio, anime-style",
    "Staged": "David Tennant & Michael Sheen",
    "The Audition": "Scorsese, De Niro, DiCaprio, Pitt",
    "Ancient Apocalypse": "Lost-civilization theories (disputed by archaeologists)",
    "The Laws of the Sun": "Made by a religious movement (Happy Science)",
    "Ramayana: The Legend of Prince Rama": "Indo-Japanese co-production",
    "Rezo": "Animated documentary about Rezo Gabriadze",
    "Maradisobis kanoni": "Based on Nodar Dumbadze",
    "The Color of Pomegranates": "Armenian film by Tbilisi-born Sergei Parajanov",
    "Cosmos": "Carl Sagan, 1980",
    "For All Mankind": "Alternate-history space race",
    "Monster": "Naoki Urasawa thriller, 74 eps",
    "Belladonna of Sadness": "Psychedelic 1973 art anime (adult themes)",
    "Cowboy Bebop: The Movie": "Space-western noir (Shin'ichirō Watanabe)",
    "Nausicaä of the Valley of the Wind": "Hayao Miyazaki, the film before Ghibli",
    "The Human Condition I: No Greater Love": "Part 1 of Kobayashi's 9-hour war trilogy",
    "Falling Leaves": "Otar Iosseliani's debut feature",
    "Pastorale": "Otar Iosseliani",
    "This Is Spinal Tap": "Rock mockumentary (Rob Reiner)",
    "The Rutles: All You Need Is Cash": "Beatles mockumentary (Eric Idle)",
    "CB4": "Hip-hop parody (Chris Rock)",
    "Black Dynamite": "Blaxploitation parody",
    "MacGruber": "MacGyver parody",
    "Alien Gods": "Ancient-aliens documentary",
    "Loki": "Marvel",
    "First Man": "Neil Armstrong biopic",
    "Into the West": "Spielberg-produced frontier saga",
    "The Gunfighter": "Gregory Peck classic",
    "El Topo": "Jodorowsky's surreal 'acid western'",
    "Trigun": "Space western",
    "Lone Wolf and Cub: Sword of Vengeance": "Classic chanbara, spaghetti-western feel",
    "El Mariachi": "Neo-western action",
    "Once Upon a Time in Mexico": "Neo-western action",
    "Yellowstone": "Modern ranch western",
    "Rashomon": "A samurai's murder told four ways",
    "Kwaidan": "Ghost stories, incl. the Heike samurai tale",
    "Mishima: A Life in Four Chapters": "The writer and the samurai ideal",
    "Kubo and the Two Strings": "Samurai fantasy (Laika)",
    "Shigurui: Death Frenzy": "Brutal and realistic",
    "Age of Samurai: Battle for Japan": "Docudrama, the history behind it all",
    "Samurai Fiction": "Stylish samurai comedy",
    "Ninja Kamui": "Modern-day ninja",
    "The Ballad of Narayama": "Shōhei Imamura (Palme d'Or)",
    "Barefoot Gen": "Hiroshima",
    "Robot Dreams": "No dialogue",
    "Network": "TV news satire",
    "Wag the Dog": "Political spin",
    "Triangle of Sadness": "The super-rich",
    "Vice": "Dick Cheney",
    "The King of Comedy": "Celebrity obsession",
}

# Titles you asked to include that aren't in the IMDb export yet.
# Skipped automatically once the same IMDb ID (Const) shows up in the CSV.
EXTRA_ROWS = [
    {"Const": "tt2802850", "Title": "Fargo", "Original Title": "Fargo", "Title Type": "TV Series",
     "IMDb Rating": "8.9", "Runtime (mins)": "60", "Year": "2014", "Genres": "Crime, Drama, Thriller",
     "Num Votes": "430000", "Directors": "",
     "note": "Anthology: each season is a standalone story (2014–2024) · added manually"},
]

# My collection: titles to remember/keep, listed by IMDb ID. Titles that are in the
# CSV use its data. Titles that aren't need their details written here, and they
# appear only in this section, not in the watchlist categories.
COLLECTION = [
    {"Const": "tt0244244"},  # Swordfish
    {"Const": "tt0107302"},  # Kalifornia
    {"Const": "tt0272207"},  # Narc
    {"Const": "tt0095765"},  # Cinema Paradiso
    {"Const": "tt0423731", "Title": "Samurai Champloo", "Original Title": "Samurai Champloo",
     "Title Type": "TV Series", "IMDb Rating": "8.5", "Runtime (mins)": "24", "Year": "2004",
     "Genres": "Animation, Action, Adventure", "Num Votes": "130000", "Directors": "",
     "note": "Shinichirō Watanabe (Cowboy Bebop) · 26 episodes, 2004–2005"},
]

# ---------------------------------------------------------------- load
rows = list(csv.DictReader(open(CSV_PATH, encoding="utf-8")))
_consts = {r["Const"] for r in rows}
for extra in EXTRA_ROWS:
    if extra["Const"] not in _consts:
        rows.append(dict(extra))
        if extra.get("note"):
            NOTES.setdefault(extra["Title"], extra["note"])
# Real documentaries that IMDb doesn't tag as Documentary (by IMDb ID)
DOC_EXTRA = {
    "tt0104706",  # Lessons of Darkness (Herzog, 1992): IMDb tags it only "War"
}

def prep(r):
    r["genres"] = [g.strip() for g in r["Genres"].split(",") if g.strip()]
    if r["Const"] in DOC_EXTRA and "Documentary" not in r["genres"]:
        r["genres"].append("Documentary")
    r["rt"] = int(r["Runtime (mins)"]) if r["Runtime (mins)"] else APPROX_RUNTIME.get(r["Title"])
    r["approx"] = not r["Runtime (mins)"] and r["Title"] in APPROX_RUNTIME
    r["rating"] = float(r["IMDb Rating"]) if r["IMDb Rating"] else None
    r["votes"] = int(r["Num Votes"] or 0)
    r["year"] = int(r["Year"]) if r["Year"] else 0
    r["series"] = r["Title Type"] in SERIES_TYPES
    r["movie"] = r["Title Type"] in MOVIE_TYPES and not (r["rt"] and r["rt"] <= 40)
    r["short"] = not r["series"] and not r["movie"]
    r["sections"] = []


for r in rows:
    prep(r)

missing = []


def find(key):
    title, _, year = key.partition("|")
    for r in rows:
        if r["Title"] == title and (not year or r["Year"] == year):
            return r
    missing.append(key)
    return None


def pick(keys):
    return [r for r in (find(k) for k in keys) if r]


def has(r, *gs):
    return any(g in r["genres"] for g in gs)


def name(r):
    n = ALIAS.get(r["Title"], r["Title"])
    if r["series"]:
        n += " (S)"
    if "Animation" in r["genres"]:
        n += " (A)"
    if "Documentary" in r["genres"]:
        n += " (D)"
    return n


def mins(r):
    if r["rt"] is None:
        return "—"
    s = f"~{r['rt']}" if r["approx"] else str(r["rt"])
    return s + "/ep" if r["series"] else s


def imdb_id(r):
    """IMDb ID in small text, e.g. <sub>tt0069293</sub>."""
    return f"<sub>{r['Const']}</sub>" if r.get("Const") else ""


def rating(r):
    return f"{r['rating']:.1f}" if r["rating"] else "—"


def note(r):
    n = NOTES.get(r["Title"])
    if not n:
        n = r["Directors"] if r["Directors"] else ", ".join(r["genres"][:3])
    if r["rating"] and r["votes"] < 1000:
        n += " · few votes"
    return n


def by_rating(items):
    return sorted(items, key=lambda r: (-(r["rating"] or 0), -r["votes"], r["Title"]))


# ---------------------------------------------------------------- output helpers
out = []
TAG = {}


def h(text):
    out.append(text)


def table(tag, items, sort=True, keep_order=False):
    items = list(dict.fromkeys(id(r) for r in items))  # dedupe keeps order
    items = [next(x for x in rows if id(x) == i) for i in items]
    if sort and not keep_order:
        items = by_rating(items)
    if not items:
        out.append("_Nothing on the watchlist right now._\n")
        return
    out.append("| Rating | Title | Year | Min | Notes |")
    out.append("|---|---|---|---|---|")
    for r in items:
        out.append(f"| {rating(r)} | **{name(r)}** {imdb_id(r)} | {r['Year']} | {mins(r)} | {note(r)} |"
                   if r["rating"] and r["rating"] >= 8.0 else
                   f"| {rating(r)} | {name(r)} {imdb_id(r)} | {r['Year']} | {mins(r)} | {note(r)} |")
        if tag and tag not in r["sections"]:
            r["sections"].append(tag)
    out.append("")


def section(heading, tag, items, intro=None, **kw):
    h(f"## {heading}\n")
    if intro:
        h(intro + "\n")
    table(tag, items, **kw)


# ---------------------------------------------------------------- manual sets
ANIME = set(map(id, pick([
    "Bleach: Thousand-Year Blood War", "Legend of the Galactic Heroes", "Berserk",
    "Rurouni Kenshin: Trust & Betrayal", "Solo Leveling", "Rurouni Kenshin",
    "Orb: On the Movements of the Earth", "Trigun", "Kaiju No. 8", "Pluto", "Golden Boy",
    "Paranoia Agent", "Ergo Proxy", "Shigurui: Death Frenzy", "Cyber City Oedo 808",
    "Record of the Lodoss War", "Golgo 13", "Ninja Kamui", "Twilight Q", "Uzumaki",
    "Blood Reign: Curse of the Yoma", "Kizumonogatari Part 1: Tekketsu", "Neo Tokyo",
    "Grave of the Fireflies", "Perfect Blue", "Castle in the Sky",
    "The Tale of The Princess Kaguya", "Barefoot Gen", "The Wind Rises",
    "Interstella 5555: The 5tory of the 5ecret 5tar 5ystem", "Paprika", "Ponyo", "Memories",
    "Redline", "Angel's Egg", "Jin-Roh: The Wolf Brigade", "Metropolis|2001", "The Cat Returns",
    "Patlabor: The Movie", "Genius Party Beyond", "The Girl from the Other Side",
    "Demon City Shinjuku", "The Laws of the Sun", "Ramayana: The Legend of Prince Rama",
    "Puparia", "Monster", "Belladonna of Sadness", "Cowboy Bebop: The Movie",
    "Nausicaä of the Valley of the Wind",
])))
is_anime = lambda r: id(r) in ANIME

SPACE = set(map(id, pick([
    "Cosmos", "Legend of the Galactic Heroes", "Battlestar Galactica", "Andor", "Final Space",
    "Trigun", "For All Mankind", "The Orville", "Foundation", "3 Body Problem", "Nightflyers",
    "Orb: On the Movements of the Earth", "Project Hail Mary", "First Man", "Solaris",
    "Armageddon", "Star Trek", "Event Horizon", "High Life", "Fantastic Planet",
    "Interstella 5555: The 5tory of the 5ecret 5tar 5ystem", "On the Silver Globe", "Stargate",
    "Independence Day", "Arrival", "District 9", "Planet of the Apes", "Alien: Earth",
    "Cowboy Bebop: The Movie", "Space Station 76", "Alien Gods",
    "The Day the Earth Stood Still", "Mickey 17", "Last Sentinel",
])))
is_space = lambda r: id(r) in SPACE

HIST_EXTRA_SHORT = set(map(id, pick([
    "Black Sails", "Alaverdoba", "Lessons of Darkness", "The Man in the High Castle",
    "Shigurui: Death Frenzy", "Halston", "The Playlist", "The Billion Dollar Code",
])))
HIST_EXTRA_MOVIE = set(map(id, pick([
    "Lawrence of Arabia", "Ben-Hur", "War and Peace", "The Count of Monte Cristo", "The Eagle",
    "Crime and Punishment", "Immortal Beloved", "Lust for Life", "The Elephant Man",
    "Mishima: A Life in Four Chapters", "Paths of Glory", "Twelve O'Clock High", "Into the West",
    "Moses the Lawgiver", "Kwaidan", "Lone Wolf and Cub: Sword of Vengeance", "Samurai Fiction",
])))

TECH = pick([
    "Citizenfour", "The Internet's Own Boy: The Story of Aaron Swartz", "WarGames", "Antitrust",
    "Swordfish", "Pirates of Silicon Valley", "Steve Jobs", "The Billion Dollar Code",
    "The Playlist", "The Lawnmower Man", "Brainstorm", "Zero Day", "Pantheon", "Pi", "Upload",
    "The Man Who Knew Infinity", "Alternative Math", "Videodrome",
])

CULT = pick([
    "Begotten", "Tetsuo: The Iron Man", "The Holy Mountain", "El Topo", "A Serbian Film",
    "Vampire's Kiss", "Hardware", "Pi", "Videodrome", "Possum", "Steppenwolf", "The Pillow Book",
    "Pastoral: To Die in the Country", "The Lawnmower Man", "Brainstorm", "Masters of the Universe",
    "Heavy Metal", "Wizards", "Fire and Ice", "Under the Silver Lake", "Where the Buffalo Roam",
    "The Endless", "The Fourth Dimension", "Dante's Inferno", "A Page of Madness", "Spicy City",
    "Superjail!", "Redline", "MFKZ", "Demon City Shinjuku", "On the Silver Globe", "Irreversible",
    "Faust|1994", "THX 1138", "Belladonna of Sadness", "Black Dynamite", "The Man from Earth", "Tonite Let's All Make Love in London",
    "One + One", "More",
])

# 18+: IMDb's genre column has no adult/erotic tag, so these are picked by hand.
ADULT_EROTIC = pick([
    "In the Realm of the Senses", "Jamon Jamon", "Henry & June", "Damage", "Stealing Beauty",
    "The Unbearable Lightness of Being", "Belladonna of Sadness", "The Pillow Book",
    "Carnal Knowledge", "The Hot Spot", "Spicy City", "Golden Boy",
])

EASY = pick([
    "Parks and Recreation", "What We Do in the Shadows", "Staged", "The Studio", "Upload",
    "Airplane!", "Monty Python and the Holy Grail", "The Breakfast Club", "Stand by Me",
    "Roman Holiday", "The Secret Life of Walter Mitty", "That Thing You Do!", "Independence Day",
    "Armageddon", "Star Trek", "Project Hail Mary", "This Is Spinal Tap", "Loki", "Glass Onion", "Stripes", "¡Three Amigos!",
    "Vacation Friends", "Isle of Dogs", "Ponyo", "Castle in the Sky", "Robot Dreams", "Flow",
    "Kubo and the Two Strings", "Coraline", "Blade", "Face/Off", "A Night at the Roxbury",
    "A Series of Unfortunate Events", "The Darjeeling Limited", "Stargate", "The Cat Returns",
    "Black Cat, White Cat", "The Little Prince", "Song of the Sea",
])

GEORGIAN = pick([
    "8 Minutes", "Tetri bairagebi", "Alaverdoba", "Rezo", "Mediator", "Didi mtsvane veli",
    "Maradisobis kanoni", "Dakarguli samotkhe", "Martokhela monadire", "Falling Leaves",
    "Pastorale",
])
GEORGIAN_RELATED = pick(["The Color of Pomegranates"])

JAPAN_LIVE = pick([
    "Ikiru", "Rashomon", "Kagemusha: The Shadow Warrior", "The Bad Sleep Well", "Kwaidan",
    "The Ballad of Narayama", "Pastoral: To Die in the Country",
    "Lone Wolf and Cub: Sword of Vengeance", "Battle Royale", "A Page of Madness",
    "Samurai Fiction", "Tetsuo: The Iron Man", "In the Realm of the Senses",
    "The Human Condition I: No Greater Love",
])
JAPAN_ABOUT = pick([
    "Mishima: A Life in Four Chapters", "Hiroshima Mon Amour", "Kubo and the Two Strings",
    "Isle of Dogs", "Shutter",
])

SAMURAI = pick([
    "Rurouni Kenshin: Trust & Betrayal", "Rurouni Kenshin", "Rashomon",
    "Kagemusha: The Shadow Warrior", "Kwaidan", "Mishima: A Life in Four Chapters",
    "Kubo and the Two Strings", "Lone Wolf and Cub: Sword of Vengeance", "Shigurui: Death Frenzy",
    "Age of Samurai: Battle for Japan", "Samurai Fiction", "Ninja Kamui",
])

WESTERN_EXTRA = pick([
    "Trigun", "Lone Wolf and Cub: Sword of Vengeance", "El Mariachi", "Once Upon a Time in Mexico",
])

EUROPE = {
    "🇫🇷 French": ["The Trial", "La Jetée", "The Blood of a Poet", "The City of Lost Children",
                  "Fantastic Planet", "Love Lasts Three Years", "The Science of Sleep",
                  "The Count of Monte Cristo", "The Red Turtle", "The Summit of the Gods",
                  "Alphaville", "Pierrot le fou", "Contempt", "The 400 Blows",
                  "Diary of a Country Priest", "Hiroshima Mon Amour", "Irreversible",
                  "The Little Prince", "More", "The Artist", "High Life", "MFKZ"],
    "🇮🇹 Italian": ["Cinema Paradiso", "La Dolce Vita", "8½", "La Strada", "Dante's Inferno",
                   "Blow-Up"],
    "🇸🇪🇩🇰 Scandinavian": ["Autumn Sonata", "Fanny and Alexander", "Wild Strawberries", "Persona",
                         "Cries & Whispers", "The Sacrifice", "Triangle of Sadness",
                         "Sex, Drugs & Taxation", "Peace on Earth", "Dogville", "Melancholia",
                         "Metropia"],
    "🇩🇪 German": ["Metropolis|1927", "Faust|1926", "The Lives of Others",
                  "All Quiet on the Western Front", "Wings of Desire", "Lessons of Darkness",
                  "Ring of the Nibelungs", "Babylon Berlin"],
    "🇷🇺 Soviet and Russian": ["Solaris", "Stalker", "The Mirror", "War and Peace",
                              "Crime and Punishment", "Russian Ark", "There Will Come Soft Rains",
                              "The Color of Pomegranates"],
    "🇪🇸 Spanish": ["Talk to Her", "Jamon Jamon", "Birdboy: The Forgotten Children", "Errementari",
                   "The Platform 2", "Robot Dreams", "The Devil's Backbone"],
    "🇪🇺 Central, Eastern and other Europe": ["Black Cat, White Cat", "A Serbian Film",
                   "On the Silver Globe", "Faust|1994", "The Crabs", "Bartakiáda",
                   "The Tragedy of Man", "Heroic Times", "Four Souls of Coyote", "Flow",
                   "De vliegende Hollander", "Black Book", "Sammas", "Song of the Sea",
                   "The Secret of Kells", "Vesper", "Estória do Gato e da Lua"],
}

MASTERS = [
    "Andrei Tarkovsky", "Federico Fellini", "Ingmar Bergman", "Akira Kurosawa", "David Lynch",
    "Alfred Hitchcock", "Wim Wenders", "Hayao Miyazaki", "Isao Takahata", "Satoshi Kon",
    "Terry Gilliam", "Jean-Luc Godard", "Martin Scorsese", "Alejandro Jodorowsky",
    "Denis Villeneuve", "Guillermo del Toro", "David Cronenberg", "Wes Anderson", "Spike Lee",
    "Sidney Lumet", "William Wyler", "Stanley Kubrick", "Lars von Trier", "Tomm Moore",
    "Mamoru Oshii", "Ralph Bakshi", "Roland Emmerich", "Otar Iosseliani", "Masaki Kobayashi",
    "Ridley Scott", "Rob Reiner",
]

COMEDY_GROUPS = [
    ("🏆 Classic and cult comedies", "Comedy: classic", [
        "Monty Python and the Holy Grail", "Black Cat, White Cat", "Roman Holiday", "La Dolce Vita",
        "The Breakfast Club", "The Artist", "Airplane!", "O Lucky Man!", "Dakarguli samotkhe",
        "Stripes", "¡Three Amigos!", "Short Cuts", "This Is Spinal Tap"]),
    ("🗞 Satire and parody", "Comedy: satire", [
        "This Is Spinal Tap", "The Rutles: All You Need Is Cash", "Black Dynamite", "CB4", "MacGruber",
        "Network", "The King of Comedy", "Kumare", "Triangle of Sadness", "Vice", "Wag the Dog",
        "Eddington", "The Onion Movie", "Bardo: False Chronicle of a Handful of Truths"]),
    ("🌀 Absurd, surreal and quirky", "Comedy: absurd", [
        "Everything Everywhere All at Once", "Rosencrantz & Guildenstern Are Dead", "Faust|1994",
        "The Science of Sleep", "The Darjeeling Limited", "De vliegende Hollander", "Samurai Fiction",
        "The Adventures of Baron Munchausen", "Bottle Rocket", "Frank", "Slaughterhouse-Five",
        "Mickey 17", "Vampire's Kiss", "The Fourth Dimension", "Where the Buffalo Roam",
        "Alphaville", "The Brothers Grimm", "Space Station 76"]),
    ("🔪 Dark and crime comedies", "Comedy: dark", [
        "Do the Right Thing", "Go", "Glass Onion", "To Die For", "Bon Cop Bad Cop",
        "The Death of Dick Long", "Jamon Jamon", "Burke and Hare", "Carnal Knowledge",
        "Dark Shadows"]),
    ("☀️ Feel-good and light", "Comedy: feel-good", [
        "Project Hail Mary", "The Secret Life of Walter Mitty", "Shakespeare in Love",
        "That Thing You Do!", "Vacation Friends", "A Night at the Roxbury", "This Is 40",
        "Fools Rush In", "Love Lasts Three Years", "Aloha", "Sleep with Me", "Driver's Ed",
        "Rolling Loud", "A Series of Unfortunate Events", "Rock of Ages"]),
    ("🎨 Animated comedies", "Comedy: animated", [
        "Isle of Dogs", "Robot Dreams", "The Little Prince", "Ponyo", "Entergalactic",
        "The Cat Returns", "MFKZ"]),
]

# ---------------------------------------------------------------- build
movies = [r for r in rows if r["movie"]]
series = [r for r in rows if r["series"]]
shorts = [r for r in rows if r["short"]]
short_watch = [r for r in rows if (r["rt"] is not None and r["rt"] <= 65)
               or (r["series"] and r["rt"] is None)]

h("# IMDb Watchlist: What to Watch\n")
h(f"Built from `imdb-watchlist.csv` on {date.today().isoformat()}: **{len(rows)} titles** "
  f"({len(movies)} movies, {len(series)} series, {len(shorts)} shorts and short TV specials).\n")
h("- **(S)** after a title means it's a **series** (or mini-series). Its length is **per episode**.")
h("- **(A)** means it's **animated** (anime or any other animation). No (A) means live action.")
h("- **(D)** means it's a **documentary**.")
h("- \"~\" means IMDb lists no runtime; the value is the usual episode length.")
h("- **Bold** titles are rated 8.0 or higher. \"Few votes\" means under 1,000 IMDb votes, so the rating is less reliable.")
h("- A title can appear in several sections. The **📋 A–Z index** at the end lists every title once.")
h("- To refresh after a new export: `python3 build_suggest.py`\n")

h('<a id="contents"></a>\n\n## Contents\n')
h("{{TOC}}")

def pick_line(label, titles, joiner=" or ", suffix=""):
    """One bullet of picks, using only titles that are still on the watchlist."""
    present = [r for r in (next((x for x in rows if x["Title"] == t), None) for t in titles) if r]
    if not present:
        return
    names = [f"{name(r)} ({rating(r)}, {mins(r)})" for r in present]
    text = names[0] if len(names) == 1 else ", ".join(names[:-1]) + joiner + names[-1]
    h(f"- **{label}:** {text}.{suffix}")


# ---- Part 0: my collection
h("---\n\n# 💾 Part 0: My collection\n")
h("Titles I want to remember and keep. Not sorted, just in the order I added them.\n")
by_const = {r["Const"]: r for r in rows}
h("| Rating | Title | Year | Min | Notes |")
h("|---|---|---|---|---|")
for c in COLLECTION:
    r = by_const.get(c["Const"])
    if r is None:
        if "Title" not in c:
            print(f"Collection: {c['Const']} is not in the CSV and has no details, skipped", file=sys.stderr)
            continue
        r = dict(c); prep(r)
        if c.get("note"):
            NOTES.setdefault(r["Title"], c["note"])
    elif "My collection" not in r["sections"]:
        r["sections"].append("My collection")
    t = f"**{name(r)}**" if r["rating"] and r["rating"] >= 8.0 else name(r)
    h(f"| {rating(r)} | {t} {imdb_id(r)} | {r['Year']} | {mins(r)} | {note(r)} |")
h("")

# ---- Part 1
h("---\n\n# ⏱ Part 1: Under an hour\n")
section("🎯 Short-episode series (20–30 min, so 2 episodes ≈ 1 hour)", "Short episodes",
        [r for r in series if r["rt"] and 20 <= r["rt"] <= 30])
section("🐇 Very short series (under 20 min per episode)", "Very short series",
        [r for r in series if r["rt"] and r["rt"] < 20])
section("🎬 Short films (under 40 min)", "Short films", shorts)
section("🎥 Features of about an hour or less (41–65 min)", "Under-1h features",
        [r for r in rows if not r["series"] and r["rt"] and 40 < r["rt"] <= 65])
section("⏱ One episode fits your hour (31–62 min per episode)", "One episode",
        [r for r in series if r["rt"] and 30 < r["rt"] <= 62])
section("⚡ Quick bites (under 15 min)", "Quick bites",
        [r for r in rows if r["rt"] and r["rt"] < 15])

h("## ✅ Mini-series you can finish in 1–2 sittings\n")
h("| Title | Total |\n|---|---|")
for t, total in [("Twilight Q", "2 eps × 30 min ≈ 1 hour"),
                 ("Rurouni Kenshin: Trust & Betrayal", "4 × 30 min ≈ 2 hours"),
                 ("Uzumaki", "4 × 25 min ≈ 1 h 40"),
                 ("Cyber City Oedo 808", "3 OVAs ≈ 2 hours"),
                 ("Golden Boy", "6 × 28 min ≈ 3 hours"),
                 ("Baby Reindeer", "7 × ~30 min ≈ 3.5 hours")]:
    r = find(t)
    if r:
        h(f"| {name(r)} | {total} |")
        r["sections"].append("Finishable")
h("")
section("➕ Bonus: just over an hour (66–80 min)", "66–80 min",
        [r for r in rows if not r["series"] and r["rt"] and 65 < r["rt"] <= 80])

# ---- Part 2
h("---\n\n# 🗂 Part 2: Series and shorts by genre (all fit one hour)\n")
h("Everything here is under about an hour per sitting (per episode for series).\n")
sw = short_watch
section("😂 Comedy", "Comedy (short)", [r for r in sw if has(r, "Comedy")])
section("🗺 Adventure", "Adventure (short)", [r for r in sw if has(r, "Adventure")])
section("🇯🇵 Anime only", "Anime", [r for r in sw if is_anime(r)])
section("🎨 Animation (not anime)", "Animation (short)",
        [r for r in sw if has(r, "Animation") and not is_anime(r)])
section("🏛 Historical", "Historical (short)",
        [r for r in sw if has(r, "History") or id(r) in HIST_EXTRA_SHORT])
section("🤖 Futuristic (sci-fi on Earth: dystopia, AI, tech)", "Futuristic (short)",
        [r for r in sw if has(r, "Sci-Fi") and not is_space(r)])
section("🌌 Cosmos and space", "Space (short)", [r for r in sw if is_space(r)])
section("🔪 Crime and thriller", "Crime (short)",
        [r for r in sw if has(r, "Crime") or (has(r, "Thriller") and not has(r, "Sci-Fi", "Animation"))])
section("👻 Horror and dark", "Horror (short)", [r for r in sw if has(r, "Horror")])
section("📚 Documentary", "Documentary (short)", [r for r in sw if has(r, "Documentary")])
PART2 = {"Comedy (short)", "Adventure (short)", "Anime", "Animation (short)", "Historical (short)",
         "Futuristic (short)", "Space (short)", "Crime (short)", "Horror (short)",
         "Documentary (short)", "Arthouse (short)"}
section("🎞 Arthouse and classics", "Arthouse (short)",
        pick(["La Jetée", "Alaverdoba", "Lessons of Darkness", "Destino", "The Blood of a Poet",
              "Rezo", "Orpheus and Eurydice"]))
section("🌍 Everything else under an hour", "Other (short)",
        [r for r in sw if not set(r["sections"]) & PART2],
        intro="Short titles that don't fit any genre above.")

# ---- Part 3
h("---\n\n# 🏆 Part 3: Great movies (longer, for a free evening)\n")
med = sorted(r["rt"] for r in movies if r["rt"])
h(f"The strongest feature films on the watchlist ({len(movies)} movies, median length {med[len(med)//2]} min).\n")
section("⭐ Top IMDb-rated movies (8.0 and higher)", "Top rated",
        [r for r in movies if r["rating"] and r["rating"] >= 8.0])

h("## 🎬 The masters (directors with several films on your list)\n")
h("| Director | Films (rating, minutes) |\n|---|---|")
for d in MASTERS:
    films = by_rating([r for r in movies if d in [x.strip() for x in r["Directors"].split(",")]])
    if len(films) < 2:
        continue
    h(f"| **{d}** | " + " · ".join(f"{name(r)} ({rating(r)}, {r['rt']})" for r in films) + " |")
    for r in films:
        if "Masters" not in r["sections"]:
            r["sections"].append("Masters")
h("")
section("⏳ Masterpieces under 100 minutes (7.7 and higher)", "Under 100 min",
        [r for r in movies if r["rating"] and r["rating"] >= 7.7 and r["rt"] and 65 < r["rt"] <= 100])
section("🏔 Epics (3 hours or more, for a weekend)", "Epics",
        [r for r in rows if r["rt"] and r["rt"] >= 180])

# ---- Part 4
h("---\n\n# 🎞 Part 4: All movies by genre\n")
h("Together with **Part 5 (comedies)** and **Part 6 (westerns, Georgian films)**, every feature film on the watchlist appears in at least one genre section.\n")
section("🚀 Sci-fi", "Sci-fi", [r for r in movies if has(r, "Sci-Fi")])
section("🌌 Space and aliens", "Space", [r for r in rows if is_space(r) and not r["short"]])
section("💥 Action and blockbusters", "Action",
        [r for r in movies if has(r, "Action") and not has(r, "Animation")])
section("🔪 Crime and thriller", "Crime",
        [r for r in movies if (has(r, "Crime", "Thriller")) and not has(r, "Animation", "Horror")])
section("🧠 Mystery and mind-bending", "Mystery",
        [r for r in movies if has(r, "Mystery") and not has(r, "Animation")])
section("👻 Horror", "Horror", [r for r in movies if has(r, "Horror")])
section("⚔️ War", "War", [r for r in movies if has(r, "War")])
section("🏛 Historical and period", "Historical",
        [r for r in movies if has(r, "History") or id(r) in HIST_EXTRA_MOVIE]
        + [r for r in series if id(r) in HIST_EXTRA_MOVIE])
section("👤 Biopics and true stories", "Biopic", [r for r in movies if has(r, "Biography")])
section("🎸 Music films", "Music", [r for r in movies if has(r, "Music", "Musical")])
section("💻 Hackers, tech and math", "Tech", TECH)
section("❤️ Drama and romance", "Drama",
        [r for r in movies if has(r, "Romance") or (r["genres"] and set(r["genres"]) <= {"Drama", "Family", "Adventure"})])
section("🧚 Fantasy and myth", "Fantasy",
        [r for r in movies if has(r, "Fantasy") and not has(r, "Animation")])
section("🎨 Animated films (non-Japanese)", "Animated film",
        [r for r in movies if has(r, "Animation") and not is_anime(r)])
section("🇯🇵 Anime films", "Anime film", [r for r in movies if is_anime(r)])
section("📚 Documentaries", "Documentary", [r for r in movies if has(r, "Documentary")])

# ---- Part 5 comedy
h("---\n\n# 😂 Part 5: Comedy movies (full length)\n")
h("Short comedy series are in Part 2.\n")
k = find("Kumare")
if k:
    h("## 🌟 Featured: Kumaré (2011)\n")
    h(f"| Rating | Min | Type |\n|---|---|---|\n| {rating(k)} | {k['rt']} | Documentary / social experiment |\n")
    h("Vikram Gandhi, a New Jersey filmmaker, grows a beard, puts on a fake accent and poses as an "
      "Indian guru. He builds a real following in Arizona. Then he has to reveal the truth to his "
      "disciples. It's funny and surprisingly moving, and at 84 minutes it's close to your one-hour limit.\n")
    k["sections"].append("Featured")
grouped = set()
for heading, tag, keys in COMEDY_GROUPS:
    items = pick(keys)
    grouped |= set(map(id, items))
    section(heading, tag, items)
section("➕ More comedies", "Comedy: more",
        [r for r in movies if has(r, "Comedy") and id(r) not in grouped])
h("## 🎯 Comedy picks by mood\n")
pick_line("You want to laugh out loud", ["Airplane!", "Monty Python and the Holy Grail", "This Is Spinal Tap"])
pick_line("You want something clever", ["Kumare", "Wag the Dog", "The King of Comedy"])
pick_line("You want a parody", ["Black Dynamite", "The Rutles: All You Need Is Cash", "CB4"])
pick_line("You want something warm", ["Roman Holiday", "Robot Dreams", "The Secret Life of Walter Mitty"])
pick_line("You have only an hour", ["Staged", "The Studio", "What We Do in the Shadows", "Parks and Recreation"],
          suffix=" Two episodes fit.")
h("")

# ---- Part 6 country/style
h("---\n\n# 🌍 Part 6: By country and style\n")
section("🇬🇪 Georgian films", "Georgian", GEORGIAN)
h("**Related:** " + ", ".join(f"{name(r)} ({rating(r)}, {r['rt']} min): {note(r)}" for r in GEORGIAN_RELATED) + "\n")
h("**Under an hour:** 8 Minutes, Alaverdoba and Rezo.\n")
section("🇯🇵 Japanese films: live action", "Japanese", JAPAN_LIVE)
section("🇯🇵 About Japan, made elsewhere", "About Japan", JAPAN_ABOUT)
h("Japanese anime films are in **🇯🇵 Anime films** (Part 4), and anime series in **🇯🇵 Anime only** (Part 2).\n")
section("⚔️ Samurai", "Samurai", SAMURAI)
section("🤠 Westerns", "Western",
        [r for r in rows if has(r, "Western")] + WESTERN_EXTRA)
h("## 🇪🇺 European cinema\n")
for country, keys in EUROPE.items():
    h(f"### {country}\n")
    table("European", pick(keys))
section("🎞 Silent and early classics (before 1960)", "Early classic",
        [r for r in rows if r["year"] and r["year"] < 1960 and not r["series"]])
section("🤯 Cult and weird", "Cult", CULT)
section("🔞 Adults only (18+): erotic and sensual", "18+ erotic", ADULT_EROTIC,
        intro="Films and series with explicit or central erotic content. IMDb has no adult tag, "
              "so this list is picked by hand. Viewer discretion.")

# ---- Part 7
h("---\n\n# 🧰 Part 7: Practical lists\n")
section("🍿 Easy watch for a tired evening", "Easy watch", EASY,
        intro="Light, popular and nothing heavy.")
section("🆕 New releases (2024–2026)", "New", [r for r in rows if r["year"] >= 2024])
section("📼 All mini-series (a complete story with an ending)", "Mini-series",
        [r for r in rows if r["Title Type"] == "TV Mini Series"],
        intro="Mini-series have a planned ending, so you won't get stuck in a show that runs for years. "
              "Lengths are per episode. The shortest ones to finish are listed in **✅ Mini-series you can finish in 1–2 sittings** (Part 1).")
section("📺 Long-episode series (over an hour per episode)", "Long episodes",
        [r for r in series if r["rt"] and r["rt"] > 62])
section("⚠️ Low-rated (under 6.0): probably skip", "Low-rated",
        [r for r in rows if r["rating"] and r["rating"] < 6.0])

# ---- coverage catch-all (should normally be empty)
leftover = [r for r in rows if not r["sections"]]
if leftover:
    section("🧩 Uncategorized", "Uncategorized", leftover)

# ---- Part 8 index
h("---\n\n# 📋 Part 8: A–Z index of all titles\n")
h(f"All {len(rows)} titles with the sections they appear in.\n")
h("| Title | Type | Year | Min | Rating | Sections |\n|---|---|---|---|---|---|")
for r in sorted(rows, key=lambda r: ALIAS.get(r["Title"], r["Title"]).lower().lstrip("¡")):
    h(f"| {name(r)} {imdb_id(r)} | {r['Title Type']} | {r['Year']} | {mins(r)} | {rating(r)} | {', '.join(r['sections'])} |")
h("")

# ---- Part 9
h("---\n\n# 💡 Part 9: Top picks\n")
pick_line("Comedy, under an hour", ["Staged", "The Studio", "What We Do in the Shadows", "Parks and Recreation"],
          suffix=" Two episodes fit in an hour.")
pick_line("Dark and intense, under an hour", ["Monster", "Berserk", "Castlevania"])
pick_line("Something you can finish completely", ["Rurouni Kenshin: Trust & Betrayal", "Paranoia Agent"])
pick_line("Short films in one hour", ["La Jetée", "8 Minutes", "Room 8"], joiner=" and ")
pick_line("Newly added, for a free evening", ["Good Will Hunting", "Dog Day Afternoon",
          "Tokyo Godfathers", "Walk the Line"])
pick_line("A great film under 100 minutes", ["Grave of the Fireflies", "Paths of Glory", "Persona", "Falling Leaves"])
pick_line("A masterpiece when you have 3 hours", ["Solaris", "Stalker", "La Dolce Vita", "The Human Condition I: No Greater Love"])

# ---------------------------------------------------------------- clickable contents
# Every heading gets an explicit HTML anchor, so links work in GitHub, VS Code and most viewers.
import re


def slugify(text):
    s = re.sub(r"[^0-9a-z]+", "-", text.lower()).strip("-")
    return s or "section"


lines = "\n".join(out).split("\n")
final, toc, used = [], [], set()
for line in lines:
    m = re.match(r"^(#{1,3}) (.+)$", line)
    if m and line != lines[0] and m.group(2) != "Contents":
        level, text = len(m.group(1)), m.group(2)
        slug = base = slugify(text)
        n = 2
        while slug in used:
            slug, n = f"{base}-{n}", n + 1
        used.add(slug)
        count = ""
        toc.append((level, text, slug))
        final.append(f'<a id="{slug}"></a>\n')
        final.append(line)
        if level == 1:
            final.append("\n[↑ Back to contents](#contents)")
        continue
    final.append(line)

toc_lines = []
for level, text, slug in toc:
    indent = "  " * (level - 1)
    label = f"**{text}**" if level == 1 else text
    toc_lines.append(f"{indent}- [{label}](#{slug})")
text = "\n".join(final).replace("{{TOC}}", "\n".join(toc_lines) + "\n")
open(OUT_PATH, "w", encoding="utf-8").write(text + "\n")

PART4 = {"Sci-fi", "Space", "Action", "Crime", "Mystery", "Horror", "War", "Historical", "Biopic",
         "Music", "Tech", "Drama", "Fantasy", "Animated film", "Anime film", "Documentary",
         "Comedy: classic", "Comedy: satire", "Comedy: absurd", "Comedy: dark", "Comedy: feel-good",
         "Comedy: animated", "Comedy: more", "Western", "Georgian"}
for r in movies:
    if not set(r["sections"]) & PART4:
        print("  MOVIE NOT IN PART 4:", r["Title"], r["Year"], r["Genres"])
print(f"Wrote {OUT_PATH}")
print("titles:", len(rows), "| uncategorized:", len(leftover))
for r in leftover:
    print("  UNCATEGORIZED:", r["Title"], r["Title Type"], r["Genres"])
if missing:
    print("Named in script but not in CSV (skipped):", sorted(set(missing)), file=sys.stderr)


# ---------------------------------------------------------------- HTML version
# Same content as the .md, but as a web page: contents links always work in a browser.
import html as _html

HTML_PATH = os.path.splitext(OUT_PATH)[0] + ".html"


def inline(s):
    s = _html.escape(s, quote=False)
    s = re.sub(r"&lt;sub&gt;(tt\d+)&lt;/sub&gt;", r'<sub class="id">\1</sub>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    s = re.sub(r"(?<![\w])_(.+?)_(?![\w])", r"<em>\1</em>", s)
    s = re.sub(r"\[(.+?)\]\((#[^)]+)\)", r'<a href="\2">\1</a>', s)
    return s


def md_to_html(md):
    body, lines, i = [], md.split("\n"), 0
    pending_id = None
    while i < len(lines):
        line = lines[i]
        m_anchor = re.match(r'^<a id="([^"]+)"></a>$', line)
        m_head = re.match(r"^(#{1,3}) (.+)$", line)
        if m_anchor:
            pending_id = m_anchor.group(1)
        elif m_head:
            lvl = len(m_head.group(1))
            ident = f' id="{pending_id}"' if pending_id else ""
            if m_head.group(2) == "Contents":
                ident = ' id="contents"'
            body.append(f"<h{lvl}{ident}>{inline(m_head.group(2))}</h{lvl}>")
            pending_id = None
        elif line.strip() == "---":
            body.append("<hr>")
        elif line.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append(lines[i]); i += 1
            cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
            body.append('<div class="tw"><table><thead><tr>'
                        + "".join(f"<th>{inline(c)}</th>" for c in cells(block[0])) + "</tr></thead><tbody>")
            for l in block[2:]:
                body.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells(l)) + "</tr>")
            body.append("</tbody></table></div>")
            continue
        elif re.match(r"^\s*- ", line):
            depth = 0
            body.append("<ul>")
            while i < len(lines) and re.match(r"^\s*- ", lines[i]):
                d = (len(lines[i]) - len(lines[i].lstrip())) // 2
                while d > depth:
                    body.append("<ul>"); depth += 1
                while d < depth:
                    body.append("</ul>"); depth -= 1
                body.append(f"<li>{inline(lines[i].strip()[2:])}</li>")
                i += 1
            body.append("</ul>" * (depth + 1))
            continue
        elif line.strip():
            body.append(f"<p>{inline(line)}</p>")
        i += 1
    return "\n".join(body)


PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>IMDb Watchlist</title>
<style>
:root { --bg:#fbfaf7; --fg:#1d1d1f; --muted:#6b6b70; --line:#e4e2dc; --accent:#b4541a; --row:#f3f1ec; }
@media (prefers-color-scheme: dark) {
  :root { --bg:#16161a; --fg:#ececf0; --muted:#9a9aa3; --line:#2c2c33; --accent:#f0a060; --row:#1e1e24; }
}
* { box-sizing:border-box }
body { margin:0; background:var(--bg); color:var(--fg);
  font:16px/1.55 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }
main { max-width:1000px; margin:0 auto; padding:24px 16px 80px; }
h1 { font-size:1.7rem; margin:2.2rem 0 .6rem; } h2 { font-size:1.3rem; margin:2rem 0 .5rem; }
h3 { font-size:1.1rem; margin:1.4rem 0 .4rem; } h1,h2,h3 { scroll-margin-top:12px; }
a { color:var(--accent); } hr { border:0; border-top:1px solid var(--line); margin:2rem 0; }
.tw { overflow-x:auto; } table { border-collapse:collapse; width:100%; font-size:.93rem; }
th,td { text-align:left; padding:6px 10px; border-bottom:1px solid var(--line); vertical-align:top; }
th { color:var(--muted); font-weight:600; } tbody tr:nth-child(even) { background:var(--row); }
sub.id { font-size:.7em; color:var(--muted); vertical-align:baseline; margin-left:4px; }
code { background:var(--row); padding:1px 5px; border-radius:4px; }
#contents + ul { columns:2; column-gap:32px; } #contents + ul > li { break-inside:avoid; margin-bottom:6px; }
@media (max-width:700px) { #contents + ul { columns:1; } }
#search { position:sticky; top:0; z-index:5; width:100%; padding:10px 12px; margin:8px 0 16px;
  font:inherit; color:var(--fg); background:var(--bg); border:1px solid var(--line); border-radius:8px; }
#top { position:fixed; right:16px; bottom:16px; padding:8px 12px; border-radius:20px;
  background:var(--accent); color:var(--bg); text-decoration:none; font-weight:600; }
</style></head><body><main>
<input id="search" type="search" placeholder="Filter rows by title, director, genre…">
{{BODY}}
</main><a id="top" href="#contents">↑ Contents</a>
<script>
const q = document.getElementById('search');
q.addEventListener('input', () => {
  const t = q.value.trim().toLowerCase();
  document.querySelectorAll('tbody tr').forEach(tr => {
    tr.style.display = !t || tr.textContent.toLowerCase().includes(t) ? '' : 'none';
  });
});
</script></body></html>
"""

if "--html" in sys.argv:  # optional web version: python3 build_suggest.py --html
    open(HTML_PATH, "w", encoding="utf-8").write(PAGE.replace("{{BODY}}", md_to_html(text)))
    print(f"Wrote {HTML_PATH}")
