# IMDb Watchlist: What to Watch

Built from `imdb-watchlist.csv` on 2026-12-23: **453 titles** (347 movies, 89 series, 17 shorts and short TV specials).

- **(S)** after a title means it's a **series** (or mini-series). Its length is **per episode**.
- **(A)** means it's **animated** (anime or any other animation). No (A) means live action.
- **(D)** means it's a **documentary**.
- "~" means IMDb lists no runtime; the value is the usual episode length.
- **Bold** titles are rated 8.0 or higher. "Few votes" means under 1,000 IMDb votes, so the rating is less reliable.
- A title can appear in several sections. The **📋 A–Z index** at the end lists every title once.
- To refresh after a new export: `python3 build_suggest.py`

<a id="contents"></a>

## Contents

- [**💾 Part 0: My collection**](#part-0-my-collection)
- [**⏱ Part 1: Under an hour**](#part-1-under-an-hour)
  - [🎯 Short-episode series (20–30 min, so 2 episodes ≈ 1 hour)](#short-episode-series-20-30-min-so-2-episodes-1-hour)
  - [🐇 Very short series (under 20 min per episode)](#very-short-series-under-20-min-per-episode)
  - [🎬 Short films (under 40 min)](#short-films-under-40-min)
  - [🎥 Features of about an hour or less (41–65 min)](#features-of-about-an-hour-or-less-41-65-min)
  - [⏱ One episode fits your hour (31–62 min per episode)](#one-episode-fits-your-hour-31-62-min-per-episode)
  - [⚡ Quick bites (under 15 min)](#quick-bites-under-15-min)
  - [✅ Mini-series you can finish in 1–2 sittings](#mini-series-you-can-finish-in-1-2-sittings)
  - [➕ Bonus: just over an hour (66–80 min)](#bonus-just-over-an-hour-66-80-min)
- [**🗂 Part 2: Series and shorts by genre (all fit one hour)**](#part-2-series-and-shorts-by-genre-all-fit-one-hour)
  - [😂 Comedy](#comedy)
  - [🗺 Adventure](#adventure)
  - [🇯🇵 Anime only](#anime-only)
  - [🎨 Animation (not anime)](#animation-not-anime)
  - [🏛 Historical](#historical)
  - [🤖 Futuristic (sci-fi on Earth: dystopia, AI, tech)](#futuristic-sci-fi-on-earth-dystopia-ai-tech)
  - [🌌 Cosmos and space](#cosmos-and-space)
  - [🔪 Crime and thriller](#crime-and-thriller)
  - [👻 Horror and dark](#horror-and-dark)
  - [📚 Documentary](#documentary)
  - [🎞 Arthouse and classics](#arthouse-and-classics)
  - [🌍 Everything else under an hour](#everything-else-under-an-hour)
- [**🏆 Part 3: Great movies (longer, for a free evening)**](#part-3-great-movies-longer-for-a-free-evening)
  - [⭐ Top IMDb-rated movies (8.0 and higher)](#top-imdb-rated-movies-8-0-and-higher)
  - [🎬 The masters (directors with several films on your list)](#the-masters-directors-with-several-films-on-your-list)
  - [⏳ Masterpieces under 100 minutes (7.7 and higher)](#masterpieces-under-100-minutes-7-7-and-higher)
  - [🏔 Epics (3 hours or more, for a weekend)](#epics-3-hours-or-more-for-a-weekend)
- [**🎞 Part 4: All movies by genre**](#part-4-all-movies-by-genre)
  - [🚀 Sci-fi](#sci-fi)
  - [🌌 Space and aliens](#space-and-aliens)
  - [💥 Action and blockbusters](#action-and-blockbusters)
  - [🔪 Crime and thriller](#crime-and-thriller-2)
  - [🧠 Mystery and mind-bending](#mystery-and-mind-bending)
  - [👻 Horror](#horror)
  - [⚔️ War](#war)
  - [🏛 Historical and period](#historical-and-period)
  - [👤 Biopics and true stories](#biopics-and-true-stories)
  - [🎸 Music films](#music-films)
  - [💻 Hackers, tech and math](#hackers-tech-and-math)
  - [❤️ Drama and romance](#drama-and-romance)
  - [🧚 Fantasy and myth](#fantasy-and-myth)
  - [🎨 Animated films (non-Japanese)](#animated-films-non-japanese)
  - [🇯🇵 Anime films](#anime-films)
  - [📚 Documentaries](#documentaries)
- [**😂 Part 5: Comedy movies (full length)**](#part-5-comedy-movies-full-length)
  - [🌟 Featured: Kumaré (2011)](#featured-kumar-2011)
  - [🏆 Classic and cult comedies](#classic-and-cult-comedies)
  - [🗞 Satire and parody](#satire-and-parody)
  - [🌀 Absurd, surreal and quirky](#absurd-surreal-and-quirky)
  - [🔪 Dark and crime comedies](#dark-and-crime-comedies)
  - [☀️ Feel-good and light](#feel-good-and-light)
  - [🎨 Animated comedies](#animated-comedies)
  - [➕ More comedies](#more-comedies)
  - [🎯 Comedy picks by mood](#comedy-picks-by-mood)
- [**🌍 Part 6: By country and style**](#part-6-by-country-and-style)
  - [🇬🇪 Georgian films](#georgian-films)
  - [🇯🇵 Japanese films: live action](#japanese-films-live-action)
  - [🇯🇵 About Japan, made elsewhere](#about-japan-made-elsewhere)
  - [⚔️ Samurai](#samurai)
  - [🤠 Westerns](#westerns)
  - [🇪🇺 European cinema](#european-cinema)
    - [🇫🇷 French](#french)
    - [🇮🇹 Italian](#italian)
    - [🇸🇪🇩🇰 Scandinavian](#scandinavian)
    - [🇩🇪 German](#german)
    - [🇷🇺 Soviet and Russian](#soviet-and-russian)
    - [🇪🇸 Spanish](#spanish)
    - [🇪🇺 Central, Eastern and other Europe](#central-eastern-and-other-europe)
  - [🎞 Silent and early classics (before 1960)](#silent-and-early-classics-before-1960)
  - [🤯 Cult and weird](#cult-and-weird)
  - [🔞 Adults only (18+): erotic and sensual](#adults-only-18-erotic-and-sensual)
- [**🧰 Part 7: Practical lists**](#part-7-practical-lists)
  - [🍿 Easy watch for a tired evening](#easy-watch-for-a-tired-evening)
  - [🆕 New releases (2024–2026)](#new-releases-2024-2026)
  - [📼 All mini-series (a complete story with an ending)](#all-mini-series-a-complete-story-with-an-ending)
  - [📺 Long-episode series (over an hour per episode)](#long-episode-series-over-an-hour-per-episode)
  - [⚠️ Low-rated (under 6.0): probably skip](#low-rated-under-6-0-probably-skip)
- [**📋 Part 8: A–Z index of all titles**](#part-8-a-z-index-of-all-titles)
- [**💡 Part 9: Top picks**](#part-9-top-picks)

---

<a id="part-0-my-collection"></a>

# 💾 Part 0: My collection

[↑ Back to contents](#contents)

Titles I want to remember and keep. Not sorted, just in the order I added them.

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 6.5 | Swordfish <sub>tt0244244</sub> | 2001 | 99 | Dominic Sena |
| 6.7 | Kalifornia <sub>tt0107302</sub> | 1993 | 117 | Dominic Sena |
| 7.1 | Narc <sub>tt0272207</sub> | 2002 | 105 | Joe Carnahan |
| 8.5 | **Cinema Paradiso** <sub>tt0095765</sub> | 1988 | 174 | Giuseppe Tornatore |
| 8.5 | **Samurai Champloo (S) (A)** <sub>tt0423731</sub> | 2004 | 24/ep | Shinichirō Watanabe (Cowboy Bebop) · 26 episodes, 2004–2005 |

---

<a id="part-1-under-an-hour"></a>

# ⏱ Part 1: Under an hour

[↑ Back to contents](#contents)

<a id="short-episode-series-20-30-min-so-2-episodes-1-hour"></a>

## 🎯 Short-episode series (20–30 min, so 2 episodes ≈ 1 hour)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 9.0 | **Bleach: Thousand-Year Blood War (S) (A)** <sub>tt14986406</sub> | 2022 | 24/ep | Animation, Action, Adventure |
| 9.0 | **Legend of the Galactic Heroes (S) (A)** <sub>tt0096633</sub> | 1988 | 25/ep | Epic space opera, 110 eps |
| 8.8 | **Berserk (S) (A)** <sub>tt0318871</sub> | 1997 | 23/ep | Animation, Action, Adventure |
| 8.8 | **Monster (S) (A)** <sub>tt0434706</sub> | 2004 | 24/ep | Naoki Urasawa thriller, 74 eps |
| 8.6 | **Rurouni Kenshin: Trust & Betrayal (S) (A)** <sub>tt0203082</sub> | 1999 | 30/ep | 4 OVAs, finishable |
| 8.5 | **Solo Leveling (S) (A)** <sub>tt21209876</sub> | 2024 | 23/ep | Animation, Action, Adventure |
| 8.5 | **Rurouni Kenshin (S) (A)** <sub>tt0182629</sub> | 1996 | 24/ep | Animation, Action, Adventure |
| 8.5 | **Staged (S)** <sub>tt12369754</sub> | 2020 | 22/ep | David Tennant & Michael Sheen |
| 8.4 | **Orb: On the Movements of the Earth (S) (A)** <sub>tt33044444</sub> | 2024 | ~24/ep | Astronomy and heresy, 15th c. |
| 8.3 | **Castlevania (S) (A)** <sub>tt6517102</sub> | 2017 | 23/ep | Western studio, anime-style |
| 8.2 | **Final Space (S) (A)** <sub>tt6317068</sub> | 2018 | 30/ep | Animation, Action, Adventure |
| 8.2 | **Kaiju No. 8 (S) (A)** <sub>tt21975436</sub> | 2024 | 24/ep | Animation, Action, Adventure |
| 8.2 | **The Midnight Gospel (S) (A)** <sub>tt11639414</sub> | 2020 | 23/ep | Animation, Adventure, Comedy |
| 8.2 | **Undone (S) (A)** <sub>tt8101850</sub> | 2019 | 30/ep | Animation, Drama, Fantasy |
| 8.2 | **Trigun (S) (A)** <sub>tt0251439</sub> | 1998 | 24/ep | Space western |
| 8.0 | **The Studio (S)** <sub>tt23649128</sub> | 2025 | 30/ep | Comedy, Drama |
| 8.0 | **Golden Boy (S) (A)** <sub>tt0159145</sub> | 1995 | 28/ep | Comedy, 6 eps |
| 7.9 | Paranoia Agent (S) (A) <sub>tt0433722</sub> | 2004 | 25/ep | Satoshi Kon, 13 eps |
| 7.9 | Alternatino with Arturo Castro (S) <sub>tt8548866</sub> | 2019 | ~22/ep | Comedy · few votes |
| 7.8 | Creature Commandos (S) (A) <sub>tt26545355</sub> | 2024 | 23/ep | Animation, Action, Adventure |
| 7.8 | Star vs. the Forces of Evil (S) (A) <sub>tt2758770</sub> | 2015 | 22/ep | Animation, Action, Adventure |
| 7.8 | Ergo Proxy (S) (A) <sub>tt0791205</sub> | 2006 | 27/ep | Animation, Action, Adventure |
| 7.8 | Man Seeking Woman (S) <sub>tt4189492</sub> | 2015 | 21/ep | Comedy, Fantasy, Romance |
| 7.7 | Baby Reindeer (S) <sub>tt13649112</sub> | 2024 | 30/ep | Biography, Comedy, Drama |
| 7.7 | Upload (S) <sub>tt7826376</sub> | 2020 | 30/ep | Comedy, Mystery, Sci-Fi |
| 7.6 | Shigurui: Death Frenzy (S) (A) <sub>tt1233119</sub> | 2007 | 24/ep | Brutal and realistic |
| 7.5 | Blood of Zeus (S) (A) <sub>tt10009170</sub> | 2020 | 30/ep | Animation, Action, Adventure |
| 7.5 | Castlevania: Nocturne (S) (A) <sub>tt14833612</sub> | 2023 | 30/ep | Animation, Action, Adventure |
| 7.4 | Record of the Lodoss War (S) (A) <sub>tt0100044</sub> | 1990 | 25/ep | Animation, Action, Adventure |
| 7.4 | Golgo 13 (S) (A) <sub>tt1166871</sub> | 2008 | ~24/ep | Animation, Action, Adventure · few votes |
| 7.3 | Ancient Apocalypse (S) (D) <sub>tt22807484</sub> | 2022 | 30/ep | Lost-civilization theories (disputed by archaeologists) |
| 7.1 | Sex & Drugs & Rock & Roll (S) <sub>tt3594982</sub> | 2015 | 21/ep | Comedy, Music |
| 7.0 | Ninja Kamui (S) (A) <sub>tt28480255</sub> | 2024 | 23/ep | Modern-day ninja |
| 6.8 | Splinter Cell: Deathwatch (S) (A) <sub>tt12809802</sub> | 2025 | 25/ep | Animation, Action, Adventure |
| 6.7 | The Adventures of Papyrus (S) (A) <sub>tt0416401</sub> | 1998 | 22/ep | Animation, Adventure, Family · few votes |
| 6.7 | Twilight Q (S) (A) <sub>tt1262969</sub> | 1987 | 30/ep | 2 eps, about 1 hour total · few votes |
| 6.6 | Spicy City (S) (A) <sub>tt0149524</sub> | 1997 | ~22/ep | Animation, Adventure, Crime |
| 6.4 | Uzumaki (S) (A) <sub>tt10905902</sub> | 2024 | 25/ep | Junji Ito horror, 4 eps |

<a id="very-short-series-under-20-min-per-episode"></a>

## 🐇 Very short series (under 20 min per episode)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.4 | **Lastman (S) (A)** <sub>tt6296094</sub> | 2016 | 11/ep | Animation, Action, Adventure |
| 7.7 | Robot Chicken (S) (A) <sub>tt0437745</sub> | 2005 | 11/ep | Animation, Short, Adventure |
| 7.7 | Superjail! (S) (A) <sub>tt1031283</sub> | 2007 | 10/ep | Animation, Action, Comedy |
| 6.8 | Midnight Suns: Prequel Shorts (S) (A) <sub>tt22040014</sub> | 2022 | ~5/ep | Animation, Action, Fantasy · few votes |

<a id="short-films-under-40-min"></a>

## 🎬 Short films (under 40 min)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.7 | **8 Minutes** <sub>tt7016518</sub> | 2017 | 13 | Giorgi Gogichaishvili · few votes |
| 8.2 | **La Jetée** <sub>tt0056119</sub> | 1962 | 28 | Chris Marker |
| 7.8 | Room 8 <sub>tt2949338</sub> | 2013 | 7 | James W. Griffiths |
| 7.7 | The Amazing Screw-On Head (A) <sub>tt0468445</sub> | 2005 | 22 | Chris Prynoski |
| 7.5 | Destino (A) <sub>tt0377770</sub> | 2003 | 7 | Dominique Monfery |
| 7.5 | There Will Come Soft Rains (A) <sub>tt0982856</sub> | 1984 | 10 | Nazim Tulyahodzhayev |
| 7.5 | Bartakiáda (A) <sub>tt0266305</sub> | 1985 | 9 | Oldrich Haberle · few votes |
| 7.4 | Puparia (A) <sub>tt13680598</sub> | 2020 | 3 | Shingo Tamagawa |
| 7.3 | Zero (A) <sub>tt1549172</sub> | 2010 | 13 | Christopher Kezelos |
| 7.3 | Alternative Math <sub>tt7044478</sub> | 2017 | 9 | David Maddox |
| 7.3 | Orpheus and Eurydice (A) <sub>tt0245336</sub> | 1984 | 6 | Lesley Keen · few votes |
| 7.2 | Estória do Gato e da Lua (A) <sub>tt0109748</sub> | 1996 | 6 | Pedro Serrazina · few votes |
| 7.2 | The Crabs (A) <sub>tt1945126</sub> | 1976 | 12 | Václav Mergl · few votes |
| 6.8 | Sammas (A) <sub>tt1075394</sub> | 1989 | 10 | Heiki Ernits · few votes |
| 6.6 | The Audition <sub>tt4016250</sub> | 2015 | 16 | Scorsese, De Niro, DiCaprio, Pitt |
| 5.0 | Capital One: Mona Lisa <sub>tt9597832</sub> | 2018 | 1 | Tom Hooper · few votes |
| — | Death World <sub>tt20113148</sub> | 2025 | 33 | Joe Manco |

<a id="features-of-about-an-hour-or-less-41-65-min"></a>

## 🎥 Features of about an hour or less (41–65 min)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.0 | **Rezo (A) (D)** <sub>tt7526492</sub> | 2018 | 62 | Animated documentary about Rezo Gabriadze · few votes |
| 8.0 | **Alaverdoba** <sub>tt0174452</sub> | 1962 | 50 | Giorgi Shengelaia · few votes |
| 7.9 | Lessons of Darkness (D) <sub>tt0104706</sub> | 1992 | 54 | Werner Herzog |
| 7.3 | Kizumonogatari Part 1: Tekketsu (A) <sub>tt3138698</sub> | 2016 | 64 | Tatsuya Oishi, Akiyuki Shinbō |
| 7.2 | The Blood of a Poet <sub>tt0021331</sub> | 1932 | 55 | Jean Cocteau |
| 7.0 | Neo Tokyo (A) <sub>tt0185481</sub> | 1987 | 50 | Yoshiaki Kawajiri, Rintarō, Katsuhiro Ōtomo |

<a id="one-episode-fits-your-hour-31-62-min-per-episode"></a>

## ⏱ One episode fits your hour (31–62 min per episode)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 9.3 | **The Wire (S)** <sub>tt0306414</sub> | 2002 | 60/ep | Crime, Drama, Thriller |
| 9.3 | **Cosmos (S) (D)** <sub>tt0081846</sub> | 1980 | 60/ep | Carl Sagan, 1980 |
| 8.8 | **Fargo (S)** <sub>tt2802850</sub> | 2014 | 60/ep | Crime, Drama, Thriller |
| 8.8 | **Succession (S)** <sub>tt7660850</sub> | 2018 | 60/ep | Comedy, Drama |
| 8.7 | **Invincible (S) (A)** <sub>tt6741278</sub> | 2021 | 50/ep | Animation, Action, Adventure |
| 8.7 | **Battlestar Galactica (S)** <sub>tt0407362</sub> | 2004 | 45/ep | Action, Adventure, Drama |
| 8.6 | **Severance (S)** <sub>tt11280740</sub> | 2022 | 50/ep | Drama, Mystery, Sci-Fi |
| 8.6 | **Mindhunter (S)** <sub>tt5290382</sub> | 2017 | 60/ep | Crime, Drama, Mystery |
| 8.6 | **Yellowstone (S)** <sub>tt4236770</sub> | 2018 | 60/ep | Modern ranch western |
| 8.6 | **Andor (S)** <sub>tt9253284</sub> | 2022 | 60/ep | Adventure, Drama, Fantasy |
| 8.6 | **The X-Files (S)** <sub>tt0106179</sub> | 1993 | 45/ep | Adventure, Crime, Drama |
| 8.5 | **Pantheon (S) (A)** <sub>tt11680642</sub> | 2022 | 41/ep | Animation, Action, Adventure |
| 8.4 | **Ozark (S)** <sub>tt5071412</sub> | 2017 | 60/ep | Crime, Drama, Thriller |
| 8.4 | **Babylon Berlin (S)** <sub>tt4378376</sub> | 2017 | 45/ep | Crime, Drama, History |
| 8.3 | **One Piece (S)** <sub>tt11737520</sub> | 2023 | 60/ep | Action, Adventure, Comedy |
| 8.3 | **The Leftovers (S)** <sub>tt2699128</sub> | 2014 | 60/ep | Drama, Fantasy, Mystery |
| 8.3 | **One Hundred Years of Solitude (S)** <sub>tt9892936</sub> | 2024 | 60/ep | Drama, Fantasy, History |
| 8.2 | **Loki (S)** <sub>tt9140554</sub> | 2021 | 50/ep | Marvel |
| 8.2 | **Sense8 (S)** <sub>tt2431438</sub> | 2015 | 60/ep | Drama, Mystery, Sci-Fi |
| 8.2 | **Black Sails (S)** <sub>tt2375692</sub> | 2014 | 60/ep | Action, Adventure, Drama |
| 8.1 | **Silo (S)** <sub>tt14688458</sub> | 2023 | 49/ep | Adventure, Drama, Mystery |
| 8.1 | **For All Mankind (S)** <sub>tt7772588</sub> | 2019 | 60/ep | Alternate-history space race |
| 8.1 | **Pluto (S) (A)** <sub>tt26737616</sub> | 2023 | 62/ep | Animation, Action, Drama |
| 8.0 | **The Orville (S)** <sub>tt5691552</sub> | 2017 | 45/ep | Adventure, Comedy, Sci-Fi |
| 8.0 | **Rise of Empires: Ottoman (S) (D)** <sub>tt9244578</sub> | 2020 | 45/ep | Documentary, Drama, History |
| 7.9 | The Man in the High Castle (S) <sub>tt1740299</sub> | 2015 | 60/ep | Drama, Sci-Fi, Thriller |
| 7.9 | The Spy (S) <sub>tt5952634</sub> | 2019 | 60/ep | Biography, Drama, History |
| 7.9 | The Billion Dollar Code (S) <sub>tt15392100</sub> | 2021 | 60/ep | Biography, Crime, Drama |
| 7.6 | Foundation (S) <sub>tt0804484</sub> | 2021 | 60/ep | Drama, Sci-Fi |
| 7.6 | Dark Matter (S) <sub>tt19231492</sub> | 2024 | ~50/ep | Drama, Sci-Fi, Thriller |
| 7.5 | 3 Body Problem (S) <sub>tt13016388</sub> | 2024 | 60/ep | Adventure, Drama, Fantasy |
| 7.5 | Cyber City Oedo 808 (S) (A) <sub>tt0220218</sub> | 1990 | 40/ep | 90s cyberpunk OVA, 3 eps |
| 7.4 | Halston (S) <sub>tt9569546</sub> | 2021 | 45/ep | Biography, Drama |
| 7.4 | The Playlist (S) <sub>tt11564258</sub> | 2022 | 50/ep | Biography, Drama, Music |
| 7.4 | Age of Samurai: Battle for Japan (S) (D) <sub>tt10551256</sub> | 2021 | 44/ep | Docudrama, the history behind it all |
| 7.3 | Moon Knight (S) <sub>tt10234724</sub> | 2022 | 50/ep | Action, Adventure, Fantasy |
| 7.2 | Electric Dreams (S) <sub>tt5711280</sub> | 2017 | 60/ep | Drama, Sci-Fi |
| 7.1 | Alien: Earth (S) <sub>tt13623632</sub> | 2025 | 55/ep | Drama, Horror, Sci-Fi |
| 7.1 | Frontier (S) <sub>tt4686698</sub> | 2016 | 60/ep | Adventure, Drama, History |
| 7.0 | Obi-Wan Kenobi (S) <sub>tt8466564</sub> | 2022 | 45/ep | Action, Adventure, Sci-Fi |
| 7.0 | Zero Day (S) <sub>tt23872886</sub> | 2025 | 50/ep | Drama, Thriller |
| 5.9 | Nightflyers (S) <sub>tt6903284</sub> | 2018 | 60/ep | Drama, Horror, Mystery |

<a id="quick-bites-under-15-min"></a>

## ⚡ Quick bites (under 15 min)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.7 | **8 Minutes** <sub>tt7016518</sub> | 2017 | 13 | Giorgi Gogichaishvili · few votes |
| 8.4 | **Lastman (S) (A)** <sub>tt6296094</sub> | 2016 | 11/ep | Animation, Action, Adventure |
| 7.8 | Room 8 <sub>tt2949338</sub> | 2013 | 7 | James W. Griffiths |
| 7.7 | Robot Chicken (S) (A) <sub>tt0437745</sub> | 2005 | 11/ep | Animation, Short, Adventure |
| 7.7 | Superjail! (S) (A) <sub>tt1031283</sub> | 2007 | 10/ep | Animation, Action, Comedy |
| 7.5 | Destino (A) <sub>tt0377770</sub> | 2003 | 7 | Dominique Monfery |
| 7.5 | There Will Come Soft Rains (A) <sub>tt0982856</sub> | 1984 | 10 | Nazim Tulyahodzhayev |
| 7.5 | Bartakiáda (A) <sub>tt0266305</sub> | 1985 | 9 | Oldrich Haberle · few votes |
| 7.4 | Puparia (A) <sub>tt13680598</sub> | 2020 | 3 | Shingo Tamagawa |
| 7.3 | Zero (A) <sub>tt1549172</sub> | 2010 | 13 | Christopher Kezelos |
| 7.3 | Alternative Math <sub>tt7044478</sub> | 2017 | 9 | David Maddox |
| 7.3 | Orpheus and Eurydice (A) <sub>tt0245336</sub> | 1984 | 6 | Lesley Keen · few votes |
| 7.2 | Estória do Gato e da Lua (A) <sub>tt0109748</sub> | 1996 | 6 | Pedro Serrazina · few votes |
| 7.2 | The Crabs (A) <sub>tt1945126</sub> | 1976 | 12 | Václav Mergl · few votes |
| 6.8 | Midnight Suns: Prequel Shorts (S) (A) <sub>tt22040014</sub> | 2022 | ~5/ep | Animation, Action, Fantasy · few votes |
| 6.8 | Sammas (A) <sub>tt1075394</sub> | 1989 | 10 | Heiki Ernits · few votes |
| 5.0 | Capital One: Mona Lisa <sub>tt9597832</sub> | 2018 | 1 | Tom Hooper · few votes |

<a id="mini-series-you-can-finish-in-1-2-sittings"></a>

## ✅ Mini-series you can finish in 1–2 sittings

| Title | Total |
|---|---|
| Twilight Q (S) (A) | 2 eps × 30 min ≈ 1 hour |
| Rurouni Kenshin: Trust & Betrayal (S) (A) | 4 × 30 min ≈ 2 hours |
| Uzumaki (S) (A) | 4 × 25 min ≈ 1 h 40 |
| Cyber City Oedo 808 (S) (A) | 3 OVAs ≈ 2 hours |
| Golden Boy (S) (A) | 6 × 28 min ≈ 3 hours |
| Baby Reindeer (S) | 7 × ~30 min ≈ 3.5 hours |

<a id="bonus-just-over-an-hour-66-80-min"></a>

## ➕ Bonus: just over an hour (66–80 min)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 7.8 | Interstella 5555 (A) <sub>tt0368667</sub> | 2003 | 68 | Daisuke Nishio, Hirotoshi Rissen, Kazuhisa Takenouchi |
| 7.8 | Sigur Rós: Inni (D) <sub>tt2011232</sub> | 2011 | 74 | Vincent Morisset · few votes |
| 7.6 | Fantastic Planet (A) <sub>tt0070544</sub> | 1973 | 72 | René Laloux |
| 7.5 | The Red Turtle (A) <sub>tt3666024</sub> | 2016 | 80 | Michael Dudok de Wit |
| 7.5 | The Secret of Kells (A) <sub>tt0485601</sub> | 2009 | 75 | Tomm Moore, Nora Twomey |
| 7.5 | The Color of Pomegranates <sub>tt0063555</sub> | 1969 | 79 | Armenian film by Tbilisi-born Sergei Parajanov |
| 7.4 | Angel's Egg (A) <sub>tt0208502</sub> | 1985 | 71 | Mamoru Oshii |
| 7.3 | The Rutles: All You Need Is Cash <sub>tt0077147</sub> | 1978 | 76 | Beatles mockumentary (Eric Idle) |
| 7.3 | A Page of Madness <sub>tt0017048</sub> | 1926 | 70 | Teinosuke Kinugasa |
| 7.2 | Birdboy: The Forgotten Children (A) <sub>tt5004766</sub> | 2015 | 76 | Pedro Rivero, Alberto Vázquez |
| 7.1 | The Cat Returns (A) <sub>tt0347618</sub> | 2002 | 75 | Hiroyuki Morita |
| 7.1 | Dante's Inferno <sub>tt0002130</sub> | 1911 | 71 | Francesco Bertolini, Adolfo Padovan, Giuseppe de Liguoro |
| 6.9 | Tetsuo: The Iron Man <sub>tt0096251</sub> | 1989 | 67 | Shin'ya Tsukamoto |
| 6.9 | Tonite Let's All Make Love in London (D) <sub>tt0062379</sub> | 1967 | 70 | Peter Whitehead · few votes |
| 6.8 | The Girl from the Other Side (A) <sub>tt14228078</sub> | 2022 | 70 | Yûtarô Kubo |
| 6.6 | Everybody Rides the Carousel (A) <sub>tt0220450</sub> | 1976 | 72 | John Hubley · few votes |
| 6.3 | Wizards (A) <sub>tt0076929</sub> | 1977 | 80 | Ralph Bakshi |
| 5.5 | Begotten <sub>tt0101420</sub> | 1989 | 72 | E. Elias Merhige |
| 4.6 | Alien Gods (D) <sub>tt11672632</sub> | 2019 | 70 | Ancient-aliens documentary · few votes |

---

<a id="part-2-series-and-shorts-by-genre-all-fit-one-hour"></a>

# 🗂 Part 2: Series and shorts by genre (all fit one hour)

[↑ Back to contents](#contents)

Everything here is under about an hour per sitting (per episode for series).

<a id="comedy"></a>

## 😂 Comedy

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.8 | **Succession (S)** <sub>tt7660850</sub> | 2018 | 60/ep | Comedy, Drama |
| 8.5 | **Rurouni Kenshin (S) (A)** <sub>tt0182629</sub> | 1996 | 24/ep | Animation, Action, Adventure |
| 8.5 | **Staged (S)** <sub>tt12369754</sub> | 2020 | 22/ep | David Tennant & Michael Sheen |
| 8.4 | **Lastman (S) (A)** <sub>tt6296094</sub> | 2016 | 11/ep | Animation, Action, Adventure |
| 8.3 | **One Piece (S)** <sub>tt11737520</sub> | 2023 | 60/ep | Action, Adventure, Comedy |
| 8.2 | **Final Space (S) (A)** <sub>tt6317068</sub> | 2018 | 30/ep | Animation, Action, Adventure |
| 8.2 | **The Midnight Gospel (S) (A)** <sub>tt11639414</sub> | 2020 | 23/ep | Animation, Adventure, Comedy |
| 8.2 | **Trigun (S) (A)** <sub>tt0251439</sub> | 1998 | 24/ep | Space western |
| 8.0 | **The Orville (S)** <sub>tt5691552</sub> | 2017 | 45/ep | Adventure, Comedy, Sci-Fi |
| 8.0 | **The Studio (S)** <sub>tt23649128</sub> | 2025 | 30/ep | Comedy, Drama |
| 8.0 | **Golden Boy (S) (A)** <sub>tt0159145</sub> | 1995 | 28/ep | Comedy, 6 eps |
| 8.0 | **Rezo (A) (D)** <sub>tt7526492</sub> | 2018 | 62 | Animated documentary about Rezo Gabriadze · few votes |
| 7.9 | Alternatino with Arturo Castro (S) <sub>tt8548866</sub> | 2019 | ~22/ep | Comedy · few votes |
| 7.8 | Creature Commandos (S) (A) <sub>tt26545355</sub> | 2024 | 23/ep | Animation, Action, Adventure |
| 7.8 | Star vs. the Forces of Evil (S) (A) <sub>tt2758770</sub> | 2015 | 22/ep | Animation, Action, Adventure |
| 7.8 | Man Seeking Woman (S) <sub>tt4189492</sub> | 2015 | 21/ep | Comedy, Fantasy, Romance |
| 7.7 | Baby Reindeer (S) <sub>tt13649112</sub> | 2024 | 30/ep | Biography, Comedy, Drama |
| 7.7 | Upload (S) <sub>tt7826376</sub> | 2020 | 30/ep | Comedy, Mystery, Sci-Fi |
| 7.7 | Robot Chicken (S) (A) <sub>tt0437745</sub> | 2005 | 11/ep | Animation, Short, Adventure |
| 7.7 | Superjail! (S) (A) <sub>tt1031283</sub> | 2007 | 10/ep | Animation, Action, Comedy |
| 7.7 | The Amazing Screw-On Head (A) <sub>tt0468445</sub> | 2005 | 22 | Chris Prynoski |
| 7.5 | Bartakiáda (A) <sub>tt0266305</sub> | 1985 | 9 | Oldrich Haberle · few votes |
| 7.3 | Kizumonogatari Part 1: Tekketsu (A) <sub>tt3138698</sub> | 2016 | 64 | Tatsuya Oishi, Akiyuki Shinbō |
| 7.3 | Alternative Math <sub>tt7044478</sub> | 2017 | 9 | David Maddox |
| 7.1 | Sex & Drugs & Rock & Roll (S) <sub>tt3594982</sub> | 2015 | 21/ep | Comedy, Music |
| 6.8 | Sammas (A) <sub>tt1075394</sub> | 1989 | 10 | Heiki Ernits · few votes |
| 6.6 | The Audition <sub>tt4016250</sub> | 2015 | 16 | Scorsese, De Niro, DiCaprio, Pitt |
| 5.0 | Capital One: Mona Lisa <sub>tt9597832</sub> | 2018 | 1 | Tom Hooper · few votes |

<a id="adventure"></a>

## 🗺 Adventure

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 9.0 | **Bleach: Thousand-Year Blood War (S) (A)** <sub>tt14986406</sub> | 2022 | 24/ep | Animation, Action, Adventure |
| 8.8 | **Berserk (S) (A)** <sub>tt0318871</sub> | 1997 | 23/ep | Animation, Action, Adventure |
| 8.7 | **Invincible (S) (A)** <sub>tt6741278</sub> | 2021 | 50/ep | Animation, Action, Adventure |
| 8.7 | **Battlestar Galactica (S)** <sub>tt0407362</sub> | 2004 | 45/ep | Action, Adventure, Drama |
| 8.6 | **Andor (S)** <sub>tt9253284</sub> | 2022 | 60/ep | Adventure, Drama, Fantasy |
| 8.6 | **The X-Files (S)** <sub>tt0106179</sub> | 1993 | 45/ep | Adventure, Crime, Drama |
| 8.6 | **Rurouni Kenshin: Trust & Betrayal (S) (A)** <sub>tt0203082</sub> | 1999 | 30/ep | 4 OVAs, finishable |
| 8.5 | **Solo Leveling (S) (A)** <sub>tt21209876</sub> | 2024 | 23/ep | Animation, Action, Adventure |
| 8.5 | **Pantheon (S) (A)** <sub>tt11680642</sub> | 2022 | 41/ep | Animation, Action, Adventure |
| 8.5 | **Rurouni Kenshin (S) (A)** <sub>tt0182629</sub> | 1996 | 24/ep | Animation, Action, Adventure |
| 8.4 | **Lastman (S) (A)** <sub>tt6296094</sub> | 2016 | 11/ep | Animation, Action, Adventure |
| 8.3 | **One Piece (S)** <sub>tt11737520</sub> | 2023 | 60/ep | Action, Adventure, Comedy |
| 8.3 | **Castlevania (S) (A)** <sub>tt6517102</sub> | 2017 | 23/ep | Western studio, anime-style |
| 8.2 | **Loki (S)** <sub>tt9140554</sub> | 2021 | 50/ep | Marvel |
| 8.2 | **Black Sails (S)** <sub>tt2375692</sub> | 2014 | 60/ep | Action, Adventure, Drama |
| 8.2 | **Final Space (S) (A)** <sub>tt6317068</sub> | 2018 | 30/ep | Animation, Action, Adventure |
| 8.2 | **Kaiju No. 8 (S) (A)** <sub>tt21975436</sub> | 2024 | 24/ep | Animation, Action, Adventure |
| 8.2 | **The Midnight Gospel (S) (A)** <sub>tt11639414</sub> | 2020 | 23/ep | Animation, Adventure, Comedy |
| 8.2 | **Trigun (S) (A)** <sub>tt0251439</sub> | 1998 | 24/ep | Space western |
| 8.1 | **Silo (S)** <sub>tt14688458</sub> | 2023 | 49/ep | Adventure, Drama, Mystery |
| 8.0 | **The Orville (S)** <sub>tt5691552</sub> | 2017 | 45/ep | Adventure, Comedy, Sci-Fi |
| 7.8 | Creature Commandos (S) (A) <sub>tt26545355</sub> | 2024 | 23/ep | Animation, Action, Adventure |
| 7.8 | Star vs. the Forces of Evil (S) (A) <sub>tt2758770</sub> | 2015 | 22/ep | Animation, Action, Adventure |
| 7.8 | Ergo Proxy (S) (A) <sub>tt0791205</sub> | 2006 | 27/ep | Animation, Action, Adventure |
| 7.7 | Robot Chicken (S) (A) <sub>tt0437745</sub> | 2005 | 11/ep | Animation, Short, Adventure |
| 7.7 | The Amazing Screw-On Head (A) <sub>tt0468445</sub> | 2005 | 22 | Chris Prynoski |
| 7.5 | 3 Body Problem (S) <sub>tt13016388</sub> | 2024 | 60/ep | Adventure, Drama, Fantasy |
| 7.5 | Blood of Zeus (S) (A) <sub>tt10009170</sub> | 2020 | 30/ep | Animation, Action, Adventure |
| 7.5 | Castlevania: Nocturne (S) (A) <sub>tt14833612</sub> | 2023 | 30/ep | Animation, Action, Adventure |
| 7.5 | Cyber City Oedo 808 (S) (A) <sub>tt0220218</sub> | 1990 | 40/ep | 90s cyberpunk OVA, 3 eps |
| 7.4 | Age of Samurai: Battle for Japan (S) (D) <sub>tt10551256</sub> | 2021 | 44/ep | Docudrama, the history behind it all |
| 7.4 | Record of the Lodoss War (S) (A) <sub>tt0100044</sub> | 1990 | 25/ep | Animation, Action, Adventure |
| 7.4 | Golgo 13 (S) (A) <sub>tt1166871</sub> | 2008 | ~24/ep | Animation, Action, Adventure · few votes |
| 7.3 | Moon Knight (S) <sub>tt10234724</sub> | 2022 | 50/ep | Action, Adventure, Fantasy |
| 7.1 | Frontier (S) <sub>tt4686698</sub> | 2016 | 60/ep | Adventure, Drama, History |
| 7.0 | Obi-Wan Kenobi (S) <sub>tt8466564</sub> | 2022 | 45/ep | Action, Adventure, Sci-Fi |
| 7.0 | Neo Tokyo (A) <sub>tt0185481</sub> | 1987 | 50 | Yoshiaki Kawajiri, Rintarō, Katsuhiro Ōtomo |
| 6.8 | Splinter Cell: Deathwatch (S) (A) <sub>tt12809802</sub> | 2025 | 25/ep | Animation, Action, Adventure |
| 6.7 | The Adventures of Papyrus (S) (A) <sub>tt0416401</sub> | 1998 | 22/ep | Animation, Adventure, Family · few votes |
| 6.6 | Spicy City (S) (A) <sub>tt0149524</sub> | 1997 | ~22/ep | Animation, Adventure, Crime |

<a id="anime-only"></a>

## 🇯🇵 Anime only

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 9.0 | **Bleach: Thousand-Year Blood War (S) (A)** <sub>tt14986406</sub> | 2022 | 24/ep | Animation, Action, Adventure |
| 9.0 | **Legend of the Galactic Heroes (S) (A)** <sub>tt0096633</sub> | 1988 | 25/ep | Epic space opera, 110 eps |
| 8.8 | **Berserk (S) (A)** <sub>tt0318871</sub> | 1997 | 23/ep | Animation, Action, Adventure |
| 8.8 | **Monster (S) (A)** <sub>tt0434706</sub> | 2004 | 24/ep | Naoki Urasawa thriller, 74 eps |
| 8.6 | **Rurouni Kenshin: Trust & Betrayal (S) (A)** <sub>tt0203082</sub> | 1999 | 30/ep | 4 OVAs, finishable |
| 8.5 | **Solo Leveling (S) (A)** <sub>tt21209876</sub> | 2024 | 23/ep | Animation, Action, Adventure |
| 8.5 | **Rurouni Kenshin (S) (A)** <sub>tt0182629</sub> | 1996 | 24/ep | Animation, Action, Adventure |
| 8.4 | **Orb: On the Movements of the Earth (S) (A)** <sub>tt33044444</sub> | 2024 | ~24/ep | Astronomy and heresy, 15th c. |
| 8.2 | **Kaiju No. 8 (S) (A)** <sub>tt21975436</sub> | 2024 | 24/ep | Animation, Action, Adventure |
| 8.2 | **Trigun (S) (A)** <sub>tt0251439</sub> | 1998 | 24/ep | Space western |
| 8.1 | **Pluto (S) (A)** <sub>tt26737616</sub> | 2023 | 62/ep | Animation, Action, Drama |
| 8.0 | **Golden Boy (S) (A)** <sub>tt0159145</sub> | 1995 | 28/ep | Comedy, 6 eps |
| 7.9 | Paranoia Agent (S) (A) <sub>tt0433722</sub> | 2004 | 25/ep | Satoshi Kon, 13 eps |
| 7.8 | Ergo Proxy (S) (A) <sub>tt0791205</sub> | 2006 | 27/ep | Animation, Action, Adventure |
| 7.6 | Shigurui: Death Frenzy (S) (A) <sub>tt1233119</sub> | 2007 | 24/ep | Brutal and realistic |
| 7.5 | Cyber City Oedo 808 (S) (A) <sub>tt0220218</sub> | 1990 | 40/ep | 90s cyberpunk OVA, 3 eps |
| 7.4 | Record of the Lodoss War (S) (A) <sub>tt0100044</sub> | 1990 | 25/ep | Animation, Action, Adventure |
| 7.4 | Puparia (A) <sub>tt13680598</sub> | 2020 | 3 | Shingo Tamagawa |
| 7.4 | Golgo 13 (S) (A) <sub>tt1166871</sub> | 2008 | ~24/ep | Animation, Action, Adventure · few votes |
| 7.3 | Kizumonogatari Part 1: Tekketsu (A) <sub>tt3138698</sub> | 2016 | 64 | Tatsuya Oishi, Akiyuki Shinbō |
| 7.0 | Ninja Kamui (S) (A) <sub>tt28480255</sub> | 2024 | 23/ep | Modern-day ninja |
| 7.0 | Neo Tokyo (A) <sub>tt0185481</sub> | 1987 | 50 | Yoshiaki Kawajiri, Rintarō, Katsuhiro Ōtomo |
| 6.7 | Twilight Q (S) (A) <sub>tt1262969</sub> | 1987 | 30/ep | 2 eps, about 1 hour total · few votes |
| 6.4 | Uzumaki (S) (A) <sub>tt10905902</sub> | 2024 | 25/ep | Junji Ito horror, 4 eps |

<a id="animation-not-anime"></a>

## 🎨 Animation (not anime)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.7 | **Invincible (S) (A)** <sub>tt6741278</sub> | 2021 | 50/ep | Animation, Action, Adventure |
| 8.5 | **Pantheon (S) (A)** <sub>tt11680642</sub> | 2022 | 41/ep | Animation, Action, Adventure |
| 8.4 | **Lastman (S) (A)** <sub>tt6296094</sub> | 2016 | 11/ep | Animation, Action, Adventure |
| 8.3 | **Castlevania (S) (A)** <sub>tt6517102</sub> | 2017 | 23/ep | Western studio, anime-style |
| 8.2 | **Final Space (S) (A)** <sub>tt6317068</sub> | 2018 | 30/ep | Animation, Action, Adventure |
| 8.2 | **The Midnight Gospel (S) (A)** <sub>tt11639414</sub> | 2020 | 23/ep | Animation, Adventure, Comedy |
| 8.2 | **Undone (S) (A)** <sub>tt8101850</sub> | 2019 | 30/ep | Animation, Drama, Fantasy |
| 8.0 | **Rezo (A) (D)** <sub>tt7526492</sub> | 2018 | 62 | Animated documentary about Rezo Gabriadze · few votes |
| 7.8 | Creature Commandos (S) (A) <sub>tt26545355</sub> | 2024 | 23/ep | Animation, Action, Adventure |
| 7.8 | Star vs. the Forces of Evil (S) (A) <sub>tt2758770</sub> | 2015 | 22/ep | Animation, Action, Adventure |
| 7.7 | Robot Chicken (S) (A) <sub>tt0437745</sub> | 2005 | 11/ep | Animation, Short, Adventure |
| 7.7 | Superjail! (S) (A) <sub>tt1031283</sub> | 2007 | 10/ep | Animation, Action, Comedy |
| 7.7 | The Amazing Screw-On Head (A) <sub>tt0468445</sub> | 2005 | 22 | Chris Prynoski |
| 7.5 | Blood of Zeus (S) (A) <sub>tt10009170</sub> | 2020 | 30/ep | Animation, Action, Adventure |
| 7.5 | Castlevania: Nocturne (S) (A) <sub>tt14833612</sub> | 2023 | 30/ep | Animation, Action, Adventure |
| 7.5 | Destino (A) <sub>tt0377770</sub> | 2003 | 7 | Dominique Monfery |
| 7.5 | There Will Come Soft Rains (A) <sub>tt0982856</sub> | 1984 | 10 | Nazim Tulyahodzhayev |
| 7.5 | Bartakiáda (A) <sub>tt0266305</sub> | 1985 | 9 | Oldrich Haberle · few votes |
| 7.3 | Zero (A) <sub>tt1549172</sub> | 2010 | 13 | Christopher Kezelos |
| 7.3 | Orpheus and Eurydice (A) <sub>tt0245336</sub> | 1984 | 6 | Lesley Keen · few votes |
| 7.2 | Estória do Gato e da Lua (A) <sub>tt0109748</sub> | 1996 | 6 | Pedro Serrazina · few votes |
| 7.2 | The Crabs (A) <sub>tt1945126</sub> | 1976 | 12 | Václav Mergl · few votes |
| 6.8 | Splinter Cell: Deathwatch (S) (A) <sub>tt12809802</sub> | 2025 | 25/ep | Animation, Action, Adventure |
| 6.8 | Midnight Suns: Prequel Shorts (S) (A) <sub>tt22040014</sub> | 2022 | ~5/ep | Animation, Action, Fantasy · few votes |
| 6.8 | Sammas (A) <sub>tt1075394</sub> | 1989 | 10 | Heiki Ernits · few votes |
| 6.7 | The Adventures of Papyrus (S) (A) <sub>tt0416401</sub> | 1998 | 22/ep | Animation, Adventure, Family · few votes |
| 6.6 | Spicy City (S) (A) <sub>tt0149524</sub> | 1997 | ~22/ep | Animation, Adventure, Crime |

<a id="historical"></a>

## 🏛 Historical

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.6 | **Rurouni Kenshin: Trust & Betrayal (S) (A)** <sub>tt0203082</sub> | 1999 | 30/ep | 4 OVAs, finishable |
| 8.5 | **Rurouni Kenshin (S) (A)** <sub>tt0182629</sub> | 1996 | 24/ep | Animation, Action, Adventure |
| 8.4 | **Babylon Berlin (S)** <sub>tt4378376</sub> | 2017 | 45/ep | Crime, Drama, History |
| 8.4 | **Orb: On the Movements of the Earth (S) (A)** <sub>tt33044444</sub> | 2024 | ~24/ep | Astronomy and heresy, 15th c. |
| 8.3 | **One Hundred Years of Solitude (S)** <sub>tt9892936</sub> | 2024 | 60/ep | Drama, Fantasy, History |
| 8.2 | **Black Sails (S)** <sub>tt2375692</sub> | 2014 | 60/ep | Action, Adventure, Drama |
| 8.0 | **Rise of Empires: Ottoman (S) (D)** <sub>tt9244578</sub> | 2020 | 45/ep | Documentary, Drama, History |
| 8.0 | **Alaverdoba** <sub>tt0174452</sub> | 1962 | 50 | Giorgi Shengelaia · few votes |
| 7.9 | The Man in the High Castle (S) <sub>tt1740299</sub> | 2015 | 60/ep | Drama, Sci-Fi, Thriller |
| 7.9 | The Spy (S) <sub>tt5952634</sub> | 2019 | 60/ep | Biography, Drama, History |
| 7.9 | The Billion Dollar Code (S) <sub>tt15392100</sub> | 2021 | 60/ep | Biography, Crime, Drama |
| 7.9 | Lessons of Darkness (D) <sub>tt0104706</sub> | 1992 | 54 | Werner Herzog |
| 7.6 | Shigurui: Death Frenzy (S) (A) <sub>tt1233119</sub> | 2007 | 24/ep | Brutal and realistic |
| 7.4 | Halston (S) <sub>tt9569546</sub> | 2021 | 45/ep | Biography, Drama |
| 7.4 | The Playlist (S) <sub>tt11564258</sub> | 2022 | 50/ep | Biography, Drama, Music |
| 7.4 | Age of Samurai: Battle for Japan (S) (D) <sub>tt10551256</sub> | 2021 | 44/ep | Docudrama, the history behind it all |
| 7.3 | Ancient Apocalypse (S) (D) <sub>tt22807484</sub> | 2022 | 30/ep | Lost-civilization theories (disputed by archaeologists) |
| 7.1 | Frontier (S) <sub>tt4686698</sub> | 2016 | 60/ep | Adventure, Drama, History |

<a id="futuristic-sci-fi-on-earth-dystopia-ai-tech"></a>

## 🤖 Futuristic (sci-fi on Earth: dystopia, AI, tech)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.7 | **Invincible (S) (A)** <sub>tt6741278</sub> | 2021 | 50/ep | Animation, Action, Adventure |
| 8.7 | **8 Minutes** <sub>tt7016518</sub> | 2017 | 13 | Giorgi Gogichaishvili · few votes |
| 8.6 | **Severance (S)** <sub>tt11280740</sub> | 2022 | 50/ep | Drama, Mystery, Sci-Fi |
| 8.6 | **The X-Files (S)** <sub>tt0106179</sub> | 1993 | 45/ep | Adventure, Crime, Drama |
| 8.5 | **Pantheon (S) (A)** <sub>tt11680642</sub> | 2022 | 41/ep | Animation, Action, Adventure |
| 8.2 | **Loki (S)** <sub>tt9140554</sub> | 2021 | 50/ep | Marvel |
| 8.2 | **Sense8 (S)** <sub>tt2431438</sub> | 2015 | 60/ep | Drama, Mystery, Sci-Fi |
| 8.2 | **La Jetée** <sub>tt0056119</sub> | 1962 | 28 | Chris Marker |
| 8.2 | **Kaiju No. 8 (S) (A)** <sub>tt21975436</sub> | 2024 | 24/ep | Animation, Action, Adventure |
| 8.2 | **The Midnight Gospel (S) (A)** <sub>tt11639414</sub> | 2020 | 23/ep | Animation, Adventure, Comedy |
| 8.2 | **Undone (S) (A)** <sub>tt8101850</sub> | 2019 | 30/ep | Animation, Drama, Fantasy |
| 8.1 | **Silo (S)** <sub>tt14688458</sub> | 2023 | 49/ep | Adventure, Drama, Mystery |
| 8.1 | **Pluto (S) (A)** <sub>tt26737616</sub> | 2023 | 62/ep | Animation, Action, Drama |
| 7.9 | The Man in the High Castle (S) <sub>tt1740299</sub> | 2015 | 60/ep | Drama, Sci-Fi, Thriller |
| 7.8 | Creature Commandos (S) (A) <sub>tt26545355</sub> | 2024 | 23/ep | Animation, Action, Adventure |
| 7.8 | Star vs. the Forces of Evil (S) (A) <sub>tt2758770</sub> | 2015 | 22/ep | Animation, Action, Adventure |
| 7.8 | Ergo Proxy (S) (A) <sub>tt0791205</sub> | 2006 | 27/ep | Animation, Action, Adventure |
| 7.8 | Room 8 <sub>tt2949338</sub> | 2013 | 7 | James W. Griffiths |
| 7.7 | Upload (S) <sub>tt7826376</sub> | 2020 | 30/ep | Comedy, Mystery, Sci-Fi |
| 7.7 | Robot Chicken (S) (A) <sub>tt0437745</sub> | 2005 | 11/ep | Animation, Short, Adventure |
| 7.7 | The Amazing Screw-On Head (A) <sub>tt0468445</sub> | 2005 | 22 | Chris Prynoski |
| 7.6 | Dark Matter (S) <sub>tt19231492</sub> | 2024 | ~50/ep | Drama, Sci-Fi, Thriller |
| 7.5 | Cyber City Oedo 808 (S) (A) <sub>tt0220218</sub> | 1990 | 40/ep | 90s cyberpunk OVA, 3 eps |
| 7.5 | There Will Come Soft Rains (A) <sub>tt0982856</sub> | 1984 | 10 | Nazim Tulyahodzhayev |
| 7.2 | Electric Dreams (S) <sub>tt5711280</sub> | 2017 | 60/ep | Drama, Sci-Fi |
| 7.2 | The Crabs (A) <sub>tt1945126</sub> | 1976 | 12 | Václav Mergl · few votes |
| 7.0 | Obi-Wan Kenobi (S) <sub>tt8466564</sub> | 2022 | 45/ep | Action, Adventure, Sci-Fi |
| 7.0 | Ninja Kamui (S) (A) <sub>tt28480255</sub> | 2024 | 23/ep | Modern-day ninja |
| 7.0 | Neo Tokyo (A) <sub>tt0185481</sub> | 1987 | 50 | Yoshiaki Kawajiri, Rintarō, Katsuhiro Ōtomo |
| 6.8 | Splinter Cell: Deathwatch (S) (A) <sub>tt12809802</sub> | 2025 | 25/ep | Animation, Action, Adventure |
| 6.7 | Twilight Q (S) (A) <sub>tt1262969</sub> | 1987 | 30/ep | 2 eps, about 1 hour total · few votes |
| 6.6 | Spicy City (S) (A) <sub>tt0149524</sub> | 1997 | ~22/ep | Animation, Adventure, Crime |

<a id="cosmos-and-space"></a>

## 🌌 Cosmos and space

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 9.3 | **Cosmos (S) (D)** <sub>tt0081846</sub> | 1980 | 60/ep | Carl Sagan, 1980 |
| 9.0 | **Legend of the Galactic Heroes (S) (A)** <sub>tt0096633</sub> | 1988 | 25/ep | Epic space opera, 110 eps |
| 8.7 | **Battlestar Galactica (S)** <sub>tt0407362</sub> | 2004 | 45/ep | Action, Adventure, Drama |
| 8.6 | **Andor (S)** <sub>tt9253284</sub> | 2022 | 60/ep | Adventure, Drama, Fantasy |
| 8.4 | **Orb: On the Movements of the Earth (S) (A)** <sub>tt33044444</sub> | 2024 | ~24/ep | Astronomy and heresy, 15th c. |
| 8.2 | **Final Space (S) (A)** <sub>tt6317068</sub> | 2018 | 30/ep | Animation, Action, Adventure |
| 8.2 | **Trigun (S) (A)** <sub>tt0251439</sub> | 1998 | 24/ep | Space western |
| 8.1 | **For All Mankind (S)** <sub>tt7772588</sub> | 2019 | 60/ep | Alternate-history space race |
| 8.0 | **The Orville (S)** <sub>tt5691552</sub> | 2017 | 45/ep | Adventure, Comedy, Sci-Fi |
| 7.6 | Foundation (S) <sub>tt0804484</sub> | 2021 | 60/ep | Drama, Sci-Fi |
| 7.5 | 3 Body Problem (S) <sub>tt13016388</sub> | 2024 | 60/ep | Adventure, Drama, Fantasy |
| 7.1 | Alien: Earth (S) <sub>tt13623632</sub> | 2025 | 55/ep | Drama, Horror, Sci-Fi |
| 5.9 | Nightflyers (S) <sub>tt6903284</sub> | 2018 | 60/ep | Drama, Horror, Mystery |

<a id="crime-and-thriller"></a>

## 🔪 Crime and thriller

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 9.3 | **The Wire (S)** <sub>tt0306414</sub> | 2002 | 60/ep | Crime, Drama, Thriller |
| 8.8 | **Fargo (S)** <sub>tt2802850</sub> | 2014 | 60/ep | Crime, Drama, Thriller |
| 8.8 | **Monster (S) (A)** <sub>tt0434706</sub> | 2004 | 24/ep | Naoki Urasawa thriller, 74 eps |
| 8.6 | **Mindhunter (S)** <sub>tt5290382</sub> | 2017 | 60/ep | Crime, Drama, Mystery |
| 8.6 | **The X-Files (S)** <sub>tt0106179</sub> | 1993 | 45/ep | Adventure, Crime, Drama |
| 8.4 | **Ozark (S)** <sub>tt5071412</sub> | 2017 | 60/ep | Crime, Drama, Thriller |
| 8.4 | **Babylon Berlin (S)** <sub>tt4378376</sub> | 2017 | 45/ep | Crime, Drama, History |
| 8.4 | **Lastman (S) (A)** <sub>tt6296094</sub> | 2016 | 11/ep | Animation, Action, Adventure |
| 8.3 | **The Leftovers (S)** <sub>tt2699128</sub> | 2014 | 60/ep | Drama, Fantasy, Mystery |
| 7.9 | The Spy (S) <sub>tt5952634</sub> | 2019 | 60/ep | Biography, Drama, History |
| 7.9 | The Billion Dollar Code (S) <sub>tt15392100</sub> | 2021 | 60/ep | Biography, Crime, Drama |
| 7.8 | Creature Commandos (S) (A) <sub>tt26545355</sub> | 2024 | 23/ep | Animation, Action, Adventure |
| 7.7 | Baby Reindeer (S) <sub>tt13649112</sub> | 2024 | 30/ep | Biography, Comedy, Drama |
| 7.7 | Superjail! (S) (A) <sub>tt1031283</sub> | 2007 | 10/ep | Animation, Action, Comedy |
| 7.5 | Cyber City Oedo 808 (S) (A) <sub>tt0220218</sub> | 1990 | 40/ep | 90s cyberpunk OVA, 3 eps |
| 7.4 | Golgo 13 (S) (A) <sub>tt1166871</sub> | 2008 | ~24/ep | Animation, Action, Adventure · few votes |
| 7.0 | Zero Day (S) <sub>tt23872886</sub> | 2025 | 50/ep | Drama, Thriller |
| 7.0 | Ninja Kamui (S) (A) <sub>tt28480255</sub> | 2024 | 23/ep | Modern-day ninja |
| 6.6 | Spicy City (S) (A) <sub>tt0149524</sub> | 1997 | ~22/ep | Animation, Adventure, Crime |

<a id="horror-and-dark"></a>

## 👻 Horror and dark

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.8 | **Berserk (S) (A)** <sub>tt0318871</sub> | 1997 | 23/ep | Animation, Action, Adventure |
| 8.4 | **Lastman (S) (A)** <sub>tt6296094</sub> | 2016 | 11/ep | Animation, Action, Adventure |
| 8.3 | **Castlevania (S) (A)** <sub>tt6517102</sub> | 2017 | 23/ep | Western studio, anime-style |
| 7.9 | Paranoia Agent (S) (A) <sub>tt0433722</sub> | 2004 | 25/ep | Satoshi Kon, 13 eps |
| 7.8 | Creature Commandos (S) (A) <sub>tt26545355</sub> | 2024 | 23/ep | Animation, Action, Adventure |
| 7.7 | Superjail! (S) (A) <sub>tt1031283</sub> | 2007 | 10/ep | Animation, Action, Comedy |
| 7.7 | The Amazing Screw-On Head (A) <sub>tt0468445</sub> | 2005 | 22 | Chris Prynoski |
| 7.5 | Castlevania: Nocturne (S) (A) <sub>tt14833612</sub> | 2023 | 30/ep | Animation, Action, Adventure |
| 7.5 | Cyber City Oedo 808 (S) (A) <sub>tt0220218</sub> | 1990 | 40/ep | 90s cyberpunk OVA, 3 eps |
| 7.5 | There Will Come Soft Rains (A) <sub>tt0982856</sub> | 1984 | 10 | Nazim Tulyahodzhayev |
| 7.3 | Kizumonogatari Part 1: Tekketsu (A) <sub>tt3138698</sub> | 2016 | 64 | Tatsuya Oishi, Akiyuki Shinbō |
| 7.3 | Orpheus and Eurydice (A) <sub>tt0245336</sub> | 1984 | 6 | Lesley Keen · few votes |
| 7.2 | The Crabs (A) <sub>tt1945126</sub> | 1976 | 12 | Václav Mergl · few votes |
| 7.1 | Alien: Earth (S) <sub>tt13623632</sub> | 2025 | 55/ep | Drama, Horror, Sci-Fi |
| 7.0 | Neo Tokyo (A) <sub>tt0185481</sub> | 1987 | 50 | Yoshiaki Kawajiri, Rintarō, Katsuhiro Ōtomo |
| 6.4 | Uzumaki (S) (A) <sub>tt10905902</sub> | 2024 | 25/ep | Junji Ito horror, 4 eps |
| 5.9 | Nightflyers (S) <sub>tt6903284</sub> | 2018 | 60/ep | Drama, Horror, Mystery |
| — | Death World <sub>tt20113148</sub> | 2025 | 33 | Joe Manco |

<a id="documentary"></a>

## 📚 Documentary

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 9.3 | **Cosmos (S) (D)** <sub>tt0081846</sub> | 1980 | 60/ep | Carl Sagan, 1980 |
| 8.0 | **Rise of Empires: Ottoman (S) (D)** <sub>tt9244578</sub> | 2020 | 45/ep | Documentary, Drama, History |
| 8.0 | **Rezo (A) (D)** <sub>tt7526492</sub> | 2018 | 62 | Animated documentary about Rezo Gabriadze · few votes |
| 7.9 | Lessons of Darkness (D) <sub>tt0104706</sub> | 1992 | 54 | Werner Herzog |
| 7.4 | Age of Samurai: Battle for Japan (S) (D) <sub>tt10551256</sub> | 2021 | 44/ep | Docudrama, the history behind it all |
| 7.3 | Ancient Apocalypse (S) (D) <sub>tt22807484</sub> | 2022 | 30/ep | Lost-civilization theories (disputed by archaeologists) |

<a id="arthouse-and-classics"></a>

## 🎞 Arthouse and classics

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.2 | **La Jetée** <sub>tt0056119</sub> | 1962 | 28 | Chris Marker |
| 8.0 | **Rezo (A) (D)** <sub>tt7526492</sub> | 2018 | 62 | Animated documentary about Rezo Gabriadze · few votes |
| 8.0 | **Alaverdoba** <sub>tt0174452</sub> | 1962 | 50 | Giorgi Shengelaia · few votes |
| 7.9 | Lessons of Darkness (D) <sub>tt0104706</sub> | 1992 | 54 | Werner Herzog |
| 7.5 | Destino (A) <sub>tt0377770</sub> | 2003 | 7 | Dominique Monfery |
| 7.3 | Orpheus and Eurydice (A) <sub>tt0245336</sub> | 1984 | 6 | Lesley Keen · few votes |
| 7.2 | The Blood of a Poet <sub>tt0021331</sub> | 1932 | 55 | Jean Cocteau |

<a id="everything-else-under-an-hour"></a>

## 🌍 Everything else under an hour

Short titles that don't fit any genre above.

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.6 | **Yellowstone (S)** <sub>tt4236770</sub> | 2018 | 60/ep | Modern ranch western |

---

<a id="part-3-great-movies-longer-for-a-free-evening"></a>

# 🏆 Part 3: Great movies (longer, for a free evening)

[↑ Back to contents](#contents)

The strongest feature films on the watchlist (347 movies, median length 109 min).

<a id="top-imdb-rated-movies-8-0-and-higher"></a>

## ⭐ Top IMDb-rated movies (8.0 and higher)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 9.1 | **Ramayana: The Legend of Prince Rama (A)** <sub>tt0259534</sub> | 1993 | 135 | Indo-Japanese co-production |
| 8.6 | **Tetri bairagebi (White Flags)** <sub>tt0848477</sub> | 1990 | 168 | Giga Lortkipanidze · few votes |
| 8.5 | **Grave of the Fireflies (A)** <sub>tt0095327</sub> | 1988 | 88 | Isao Takahata |
| 8.5 | **Cinema Paradiso** <sub>tt0095765</sub> | 1988 | 174 | Giuseppe Tornatore |
| 8.5 | **The Human Condition I** <sub>tt0053114</sub> | 1959 | 208 | Part 1 of Kobayashi's 9-hour war trilogy |
| 8.4 | **Good Will Hunting** <sub>tt0119217</sub> | 1997 | 126 | Gus Van Sant |
| 8.4 | **The Lives of Others** <sub>tt0405094</sub> | 2006 | 137 | Florian Henckel von Donnersmarck |
| 8.4 | **Paths of Glory** <sub>tt0050825</sub> | 1957 | 88 | Stanley Kubrick |
| 8.3 | **Lawrence of Arabia** <sub>tt0056172</sub> | 1962 | 227 | David Lean |
| 8.3 | **Ikiru** <sub>tt0044741</sub> | 1952 | 143 | Akira Kurosawa |
| 8.3 | **War and Peace** <sub>tt0063794</sub> | 1965 | 373 | Sergey Bondarchuk |
| 8.2 | **Prisoners** <sub>tt1392214</sub> | 2013 | 153 | Denis Villeneuve |
| 8.2 | **Vertigo** <sub>tt0052357</sub> | 1958 | 128 | Alfred Hitchcock |
| 8.2 | **To Kill a Mockingbird** <sub>tt0056592</sub> | 1962 | 129 | Robert Mulligan |
| 8.2 | **The Elephant Man** <sub>tt0080678</sub> | 1980 | 124 | David Lynch |
| 8.2 | **Metropolis** <sub>tt0017136</sub> | 1927 | 150 | Fritz Lang |
| 8.2 | **Searching for Sugar Man (D)** <sub>tt2125608</sub> | 2012 | 86 | Malik Bendjelloul |
| 8.2 | **Koyaanisqatsi (D)** <sub>tt0085809</sub> | 1982 | 86 | Godfrey Reggio |
| 8.1 | **Monty Python and the Holy Grail** <sub>tt0071853</sub> | 1975 | 91 | Terry Gilliam, Terry Jones |
| 8.1 | **Stand by Me** <sub>tt0092005</sub> | 1986 | 89 | Rob Reiner |
| 8.1 | **Ben-Hur** <sub>tt0052618</sub> | 1959 | 212 | William Wyler |
| 8.1 | **Wild Strawberries** <sub>tt0050986</sub> | 1957 | 92 | Ingmar Bergman |
| 8.1 | **Fanny and Alexander** <sub>tt0083922</sub> | 1982 | 188 | Ingmar Bergman |
| 8.1 | **Autumn Sonata** <sub>tt0077711</sub> | 1978 | 99 | Ingmar Bergman |
| 8.1 | **Faust** <sub>tt0016847</sub> | 1926 | 107 | F.W. Murnau |
| 8.0 | **Magnolia** <sub>tt0175880</sub> | 1999 | 188 | Paul Thomas Anderson |
| 8.0 | **Dog Day Afternoon** <sub>tt0072890</sub> | 1975 | 125 | Sidney Lumet |
| 8.0 | **Butch Cassidy and the Sundance Kid** <sub>tt0064115</sub> | 1969 | 110 | George Roy Hill |
| 8.0 | **Planet of the Apes** <sub>tt0063442</sub> | 1968 | 112 | Franklin J. Schaffner |
| 8.0 | **Castle in the Sky (A)** <sub>tt0092067</sub> | 1986 | 124 | Hayao Miyazaki |
| 8.0 | **Nausicaä of the Valley of the Wind (A)** <sub>tt0087544</sub> | 1984 | 117 | Hayao Miyazaki, the film before Ghibli |
| 8.0 | **Network** <sub>tt0074958</sub> | 1976 | 121 | TV news satire |
| 8.0 | **Dogville** <sub>tt0276919</sub> | 2003 | 171 | Lars von Trier |
| 8.0 | **Roman Holiday** <sub>tt0046250</sub> | 1953 | 118 | William Wyler |
| 8.0 | **Stalker** <sub>tt0079944</sub> | 1979 | 162 | Andrei Tarkovsky |
| 8.0 | **Paris, Texas** <sub>tt0087884</sub> | 1984 | 145 | Wim Wenders |
| 8.0 | **Persona** <sub>tt0060827</sub> | 1966 | 83 | Ingmar Bergman |
| 8.0 | **The 400 Blows** <sub>tt0053198</sub> | 1959 | 99 | François Truffaut |
| 8.0 | **8½** <sub>tt0056801</sub> | 1963 | 138 | Federico Fellini |
| 8.0 | **Pink Floyd: The Wall** <sub>tt0084503</sub> | 1982 | 95 | Alan Parker |
| 8.0 | **La Dolce Vita** <sub>tt0053779</sub> | 1960 | 174 | Federico Fellini |
| 8.0 | **La Strada** <sub>tt0047528</sub> | 1954 | 108 | Federico Fellini |
| 8.0 | **Song of the Sea (A)** <sub>tt1865505</sub> | 2014 | 93 | Tomm Moore |
| 8.0 | **The Tale of The Princess Kaguya (A)** <sub>tt2576852</sub> | 2013 | 137 | Isao Takahata |
| 8.0 | **Waltz with Bashir (A) (D)** <sub>tt1185616</sub> | 2008 | 90 | Ari Folman |
| 8.0 | **Citizenfour (D)** <sub>tt4044364</sub> | 2014 | 114 | Laura Poitras |
| 8.0 | **The Internet's Own Boy (Aaron Swartz) (D)** <sub>tt3268458</sub> | 2014 | 105 | Brian Knappenberger |
| 8.0 | **Barefoot Gen (A)** <sub>tt0085218</sub> | 1983 | 83 | Hiroshima |
| 8.0 | **Rezo (A) (D)** <sub>tt7526492</sub> | 2018 | 62 | Animated documentary about Rezo Gabriadze · few votes |
| 8.0 | **Alaverdoba** <sub>tt0174452</sub> | 1962 | 50 | Giorgi Shengelaia · few votes |
| 8.0 | **Mediator** <sub>tt1191128</sub> | 2008 | 92 | Dito Tsintsadze · few votes |

<a id="the-masters-directors-with-several-films-on-your-list"></a>

## 🎬 The masters (directors with several films on your list)

| Director | Films (rating, minutes) |
|---|---|
| **Andrei Tarkovsky** | Stalker (8.0, 162) · Solaris (7.9, 167) · The Mirror (7.9, 107) · The Sacrifice (7.8, 149) |
| **Federico Fellini** | 8½ (8.0, 138) · La Dolce Vita (8.0, 174) · La Strada (8.0, 108) |
| **Ingmar Bergman** | Wild Strawberries (8.1, 92) · Fanny and Alexander (8.1, 188) · Autumn Sonata (8.1, 99) · Persona (8.0, 83) · Cries & Whispers (7.9, 92) |
| **Akira Kurosawa** | Ikiru (8.3, 143) · Kagemusha (7.9, 162) · The Bad Sleep Well (7.9, 151) |
| **David Lynch** | The Elephant Man (8.2, 124) · Mulholland Drive (7.9, 147) · Blue Velvet (7.7, 120) · Lost Highway (7.6, 134) |
| **Alfred Hitchcock** | Vertigo (8.2, 128) · Notorious (7.9, 102) · Spellbound (7.5, 111) |
| **Wim Wenders** | Paris, Texas (8.0, 145) · Wings of Desire (7.9, 128) |
| **Hayao Miyazaki** | Castle in the Sky (A) (8.0, 124) · Nausicaä of the Valley of the Wind (A) (8.0, 117) · The Wind Rises (A) (7.8, 126) · Ponyo (A) (7.6, 101) |
| **Isao Takahata** | Grave of the Fireflies (A) (8.5, 88) · The Tale of The Princess Kaguya (A) (8.0, 137) |
| **Satoshi Kon** | Tokyo Godfathers (A) (7.8, 92) · Paprika (A) (7.7, 90) |
| **Terry Gilliam** | Monty Python and the Holy Grail (8.1, 91) · Brazil (7.8, 132) · The Adventures of Baron Munchausen (7.1, 126) · The Brothers Grimm (5.9, 118) |
| **Jean-Luc Godard** | Pierrot le fou (7.4, 110) · Contempt (7.4, 102) · Alphaville (6.9, 99) · One + One (D) (6.2, 115) |
| **Martin Scorsese** | The Irishman (7.8, 209) · The King of Comedy (7.8, 109) · Killers of the Flower Moon (7.5, 206) · The Age of Innocence (7.2, 139) |
| **Alejandro Jodorowsky** | The Holy Mountain (7.7, 114) · El Topo (7.2, 125) |
| **Guillermo del Toro** | The Devil's Backbone (7.3, 106) · Nightmare Alley (7.0, 150) · Cronos (6.7, 94) · Crimson Peak (6.5, 119) |
| **David Cronenberg** | Dead Ringers (7.2, 116) · Videodrome (7.1, 87) · Spider (6.7, 98) · Crimes of the Future (5.8, 107) |
| **Wes Anderson** | Isle of Dogs (A) (7.8, 101) · The Darjeeling Limited (7.2, 91) · Bottle Rocket (6.9, 91) |
| **Spike Lee** | Do the Right Thing (7.9, 120) · Malcolm X (7.7, 202) · Mo' Better Blues (6.7, 130) |
| **Sidney Lumet** | Dog Day Afternoon (8.0, 125) · Network (8.0, 121) · The Verdict (7.7, 129) |
| **William Wyler** | Ben-Hur (8.1, 212) · Roman Holiday (8.0, 118) |
| **Lars von Trier** | Dogville (8.0, 171) · Melancholia (7.1, 135) |
| **Tomm Moore** | Song of the Sea (A) (8.0, 93) · The Secret of Kells (A) (7.5, 75) |
| **Mamoru Oshii** | Angel's Egg (A) (7.4, 71) · Patlabor: The Movie (A) (7.0, 100) |
| **Ralph Bakshi** | American Pop (A) (7.2, 96) · Fire and Ice (A) (6.5, 81) · Wizards (A) (6.3, 80) · The Lord of the Rings (A) (6.2, 132) |
| **Roland Emmerich** | Independence Day (7.0, 145) · Stargate (7.0, 121) |
| **Otar Iosseliani** | Once Upon a Time There Was a Singing Blackbird (7.6, 85) · Falling Leaves (Giorgobistve) (7.6, 91) · Pastorale (Pastorali) (7.2, 95) |
| **Masaki Kobayashi** | The Human Condition I (8.5, 208) · Kwaidan (7.9, 183) |
| **Ridley Scott** | Kingdom of Heaven (7.3, 144) · Body of Lies (7.0, 128) · The Counselor (5.4, 117) |
| **Rob Reiner** | Stand by Me (8.1, 89) · This Is Spinal Tap (7.9, 82) |

<a id="masterpieces-under-100-minutes-7-7-and-higher"></a>

## ⏳ Masterpieces under 100 minutes (7.7 and higher)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.5 | **Grave of the Fireflies (A)** <sub>tt0095327</sub> | 1988 | 88 | Isao Takahata |
| 8.4 | **Paths of Glory** <sub>tt0050825</sub> | 1957 | 88 | Stanley Kubrick |
| 8.2 | **Searching for Sugar Man (D)** <sub>tt2125608</sub> | 2012 | 86 | Malik Bendjelloul |
| 8.2 | **Koyaanisqatsi (D)** <sub>tt0085809</sub> | 1982 | 86 | Godfrey Reggio |
| 8.1 | **Monty Python and the Holy Grail** <sub>tt0071853</sub> | 1975 | 91 | Terry Gilliam, Terry Jones |
| 8.1 | **Stand by Me** <sub>tt0092005</sub> | 1986 | 89 | Rob Reiner |
| 8.1 | **Wild Strawberries** <sub>tt0050986</sub> | 1957 | 92 | Ingmar Bergman |
| 8.1 | **Autumn Sonata** <sub>tt0077711</sub> | 1978 | 99 | Ingmar Bergman |
| 8.0 | **Persona** <sub>tt0060827</sub> | 1966 | 83 | Ingmar Bergman |
| 8.0 | **The 400 Blows** <sub>tt0053198</sub> | 1959 | 99 | François Truffaut |
| 8.0 | **Pink Floyd: The Wall** <sub>tt0084503</sub> | 1982 | 95 | Alan Parker |
| 8.0 | **Song of the Sea (A)** <sub>tt1865505</sub> | 2014 | 93 | Tomm Moore |
| 8.0 | **Waltz with Bashir (A) (D)** <sub>tt1185616</sub> | 2008 | 90 | Ari Folman |
| 8.0 | **Barefoot Gen (A)** <sub>tt0085218</sub> | 1983 | 83 | Hiroshima |
| 8.0 | **Mediator** <sub>tt1191128</sub> | 2008 | 92 | Dito Tsintsadze · few votes |
| 7.9 | This Is Spinal Tap <sub>tt0088258</sub> | 1984 | 82 | Rock mockumentary (Rob Reiner) |
| 7.9 | Cries & Whispers <sub>tt0069467</sub> | 1972 | 92 | Ingmar Bergman |
| 7.9 | Didi mtsvane veli (The Great Green Valley) <sub>tt0274462</sub> | 1967 | 85 | Merab Kokochashvili · few votes |
| 7.8 | The Breakfast Club <sub>tt0088847</sub> | 1985 | 97 | John Hughes |
| 7.8 | Coraline (A) <sub>tt0327597</sub> | 2009 | 100 | Henry Selick |
| 7.8 | The Artist <sub>tt1655442</sub> | 2011 | 100 | Michel Hazanavicius |
| 7.8 | The Man from Earth <sub>tt0756683</sub> | 2007 | 87 | Richard Schenkman |
| 7.8 | Flow (A) <sub>tt4772188</sub> | 2024 | 85 | Gints Zilbalodis |
| 7.8 | Tokyo Godfathers (A) <sub>tt0388473</sub> | 2003 | 92 | Satoshi Kon, Shōgo Furuya |
| 7.8 | Hiroshima Mon Amour <sub>tt0052893</sub> | 1959 | 90 | Alain Resnais |
| 7.8 | Interstella 5555 (A) <sub>tt0368667</sub> | 2003 | 68 | Daisuke Nishio, Hirotoshi Rissen, Kazuhisa Takenouchi |
| 7.8 | Sigur Rós: Inni (D) <sub>tt2011232</sub> | 2011 | 74 | Vincent Morisset · few votes |
| 7.8 | Maradisobis kanoni (The Law of Eternity) <sub>tt0284293</sub> | 1982 | 90 | Based on Nodar Dumbadze · few votes |
| 7.7 | Airplane! <sub>tt0080339</sub> | 1980 | 88 | Jim Abrahams, David Zucker, Jerry Zucker |
| 7.7 | Paprika (A) <sub>tt0851578</sub> | 2006 | 90 | Satoshi Kon |
| 7.7 | The Gunfighter <sub>tt0042531</sub> | 1950 | 85 | Gregory Peck classic |
| 7.7 | Diary of a Country Priest <sub>tt0042619</sub> | 1951 | 95 | Robert Bresson |

<a id="epics-3-hours-or-more-for-a-weekend"></a>

## 🏔 Epics (3 hours or more, for a weekend)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.5 | **The Human Condition I** <sub>tt0053114</sub> | 1959 | 208 | Part 1 of Kobayashi's 9-hour war trilogy |
| 8.3 | **Lawrence of Arabia** <sub>tt0056172</sub> | 1962 | 227 | David Lean |
| 8.3 | **War and Peace** <sub>tt0063794</sub> | 1965 | 373 | Sergey Bondarchuk |
| 8.1 | **Ben-Hur** <sub>tt0052618</sub> | 1959 | 212 | William Wyler |
| 8.1 | **Fanny and Alexander** <sub>tt0083922</sub> | 1982 | 188 | Ingmar Bergman |
| 8.0 | **Magnolia** <sub>tt0175880</sub> | 1999 | 188 | Paul Thomas Anderson |
| 7.9 | Kwaidan <sub>tt0058279</sub> | 1964 | 183 | Ghost stories, incl. the Heike samurai tale |
| 7.8 | The Irishman <sub>tt1302006</sub> | 2019 | 209 | Martin Scorsese |
| 7.8 | The Right Stuff <sub>tt0086197</sub> | 1983 | 193 | Philip Kaufman |
| 7.7 | Malcolm X <sub>tt0104797</sub> | 1992 | 202 | Spike Lee |
| 7.7 | Crime and Punishment <sub>tt0064839</sub> | 1970 | 221 | Lev Kulidzhanov |
| 7.6 | Short Cuts <sub>tt0108122</sub> | 1993 | 188 | Robert Altman |
| 7.5 | Killers of the Flower Moon <sub>tt5537002</sub> | 2023 | 206 | Martin Scorsese |
| 6.6 | Ring of the Nibelungs <sub>tt0387541</sub> | 2004 | 184 | Uli Edel |
| 6.5 | Blade Runner 2099 (S) <sub>tt18224594</sub> | 2026 | 453/ep | Action, Drama, Mystery |
| 6.1 | Moses the Lawgiver (S) <sub>tt0072547</sub> | 1974 | 360/ep | Drama · few votes |

---

<a id="part-4-all-movies-by-genre"></a>

# 🎞 Part 4: All movies by genre

[↑ Back to contents](#contents)

Together with **Part 5 (comedies)** and **Part 6 (westerns, Georgian films)**, every feature film on the watchlist appears in at least one genre section.

<a id="sci-fi"></a>

## 🚀 Sci-fi

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.2 | **Metropolis** <sub>tt0017136</sub> | 1927 | 150 | Fritz Lang |
| 8.0 | **Planet of the Apes** <sub>tt0063442</sub> | 1968 | 112 | Franklin J. Schaffner |
| 8.0 | **Nausicaä of the Valley of the Wind (A)** <sub>tt0087544</sub> | 1984 | 117 | Hayao Miyazaki, the film before Ghibli |
| 8.0 | **Stalker** <sub>tt0079944</sub> | 1979 | 162 | Andrei Tarkovsky |
| 7.9 | Star Trek <sub>tt0796366</sub> | 2009 | 127 | J.J. Abrams |
| 7.9 | Solaris <sub>tt0069293</sub> | 1972 | 167 | Andrei Tarkovsky |
| 7.9 | The Tragedy of Man (A) <sub>tt0176694</sub> | 2011 | 166 | Marcell Jankovics |
| 7.8 | Rogue One: A Star Wars Story <sub>tt3748528</sub> | 2016 | 133 | Gareth Edwards |
| 7.8 | Brazil <sub>tt0088846</sub> | 1985 | 132 | Terry Gilliam |
| 7.8 | The Man from Earth <sub>tt0756683</sub> | 2007 | 87 | Richard Schenkman |
| 7.8 | Isle of Dogs (A) <sub>tt5104604</sub> | 2018 | 101 | Wes Anderson |
| 7.8 | Cowboy Bebop: The Movie (A) <sub>tt0275277</sub> | 2001 | 115 | Space-western noir (Shin'ichirō Watanabe) |
| 7.8 | Interstella 5555 (A) <sub>tt0368667</sub> | 2003 | 68 | Daisuke Nishio, Hirotoshi Rissen, Kazuhisa Takenouchi |
| 7.7 | Everything Everywhere All at Once <sub>tt6710474</sub> | 2022 | 139 | Daniel Kwan, Daniel Scheinert |
| 7.7 | Paprika (A) <sub>tt0851578</sub> | 2006 | 90 | Satoshi Kon |
| 7.6 | Minority Report <sub>tt0181689</sub> | 2002 | 145 | Steven Spielberg |
| 7.6 | The Little Prince (A) <sub>tt1754656</sub> | 2015 | 108 | Mark Osborne |
| 7.6 | Fantastic Planet (A) <sub>tt0070544</sub> | 1973 | 72 | René Laloux |
| 7.5 | The Abyss <sub>tt0096754</sub> | 1989 | 140 | James Cameron |
| 7.5 | Memories (A) <sub>tt0113799</sub> | 1995 | 113 | Katsuhiro Ōtomo, Kōji Morimoto, Tensai Okamura |
| 7.5 | Redline (A) <sub>tt1483797</sub> | 2009 | 102 | Takeshi Koike |
| 7.4 | The City of Lost Children <sub>tt0112682</sub> | 1995 | 112 | Marc Caro, Jean-Pierre Jeunet |
| 7.4 | Angel's Egg (A) <sub>tt0208502</sub> | 1985 | 71 | Mamoru Oshii |
| 7.3 | Tenet <sub>tt6723592</sub> | 2020 | 150 | Christopher Nolan |
| 7.3 | Face/Off <sub>tt0119094</sub> | 1997 | 138 | John Woo |
| 7.3 | Alita: Battle Angel <sub>tt0437086</sub> | 2019 | 122 | Robert Rodriguez |
| 7.3 | Pi <sub>tt0138704</sub> | 1998 | 84 | Darren Aronofsky |
| 7.3 | Jin-Roh: The Wolf Brigade (A) <sub>tt0193253</sub> | 1999 | 102 | Hiroyuki Okiura |
| 7.2 | 20,000 Leagues Under the Sea <sub>tt0046672</sub> | 1954 | 127 | Richard Fleischer |
| 7.2 | Metropolis (A) <sub>tt0293416</sub> | 2001 | 108 | Rintarō |
| 7.2 | Birdboy: The Forgotten Children (A) <sub>tt5004766</sub> | 2015 | 76 | Pedro Rivero, Alberto Vázquez |
| 7.1 | Melancholia <sub>tt1527186</sub> | 2011 | 135 | Lars von Trier |
| 7.1 | WarGames <sub>tt0086567</sub> | 1983 | 114 | John Badham |
| 7.1 | Videodrome <sub>tt0086541</sub> | 1983 | 87 | David Cronenberg |
| 7.1 | On the Silver Globe <sub>tt0093593</sub> | 1988 | 166 | Andrzej Żuławski |
| 7.0 | Independence Day <sub>tt0116629</sub> | 1996 | 145 | Roland Emmerich |
| 7.0 | Stargate <sub>tt0111282</sub> | 1994 | 121 | Roland Emmerich |
| 7.0 | Patlabor: The Movie (A) <sub>tt0100339</sub> | 1989 | 100 | Mamoru Oshii |
| 7.0 | Neo Tokyo (A) <sub>tt0185481</sub> | 1987 | 50 | Yoshiaki Kawajiri, Rintarō, Katsuhiro Ōtomo |
| 7.0 | Genius Party Beyond (A) <sub>tt1305678</sub> | 2008 | 85 | Mahiro Maeda, Masahiro Maeda, Kōji Morimoto, Kazuto Nakazawa, Tatsuyuki Tanaka, Shin'ya Ôhira |
| 6.9 | Alphaville <sub>tt0058898</sub> | 1965 | 99 | Jean-Luc Godard |
| 6.9 | Tetsuo: The Iron Man <sub>tt0096251</sub> | 1989 | 67 | Shin'ya Tsukamoto |
| 6.8 | Slaughterhouse-Five <sub>tt0069280</sub> | 1972 | 104 | George Roy Hill |
| 6.7 | Mickey 17 <sub>tt12299608</sub> | 2025 | 137 | Bong Joon Ho |
| 6.7 | The Creator <sub>tt11858890</sub> | 2023 | 133 | Gareth Edwards |
| 6.7 | MFKZ (A) <sub>tt4717402</sub> | 2017 | 94 | Shōjirō Nishimi, Guillaume Renard |
| 6.6 | Event Horizon <sub>tt0119081</sub> | 1997 | 96 | Paul W.S. Anderson |
| 6.6 | THX 1138 <sub>tt0066434</sub> | 1971 | 86 | George Lucas |
| 6.6 | Heavy Metal (A) <sub>tt0082509</sub> | 1981 | 86 | Gerald Potterton, John Bruno, John Halas, Julian Harris, Jimmy T. Murakami, Barrie Nelson, Paul Sabella, Jack Stokes, Pino Van Lamsweerde, Harold Whitaker |
| 6.5 | The Endless <sub>tt3986820</sub> | 2017 | 111 | Justin Benson, Aaron Moorhead |
| 6.4 | Tomorrowland <sub>tt1964418</sub> | 2015 | 130 | Brad Bird |
| 6.4 | The Cell <sub>tt0209958</sub> | 2000 | 107 | Tarsem Singh |
| 6.4 | Brainstorm <sub>tt0085271</sub> | 1983 | 106 | Douglas Trumbull |
| 6.3 | Wizards (A) <sub>tt0076929</sub> | 1977 | 80 | Ralph Bakshi |
| 6.2 | Metropia (A) <sub>tt0985058</sub> | 2009 | 86 | Tarik Saleh |
| 6.0 | Vesper <sub>tt20225374</sub> | 2022 | 114 | Kristina Buozyte, Bruno Samper |
| 6.0 | Hardware <sub>tt0099740</sub> | 1990 | 94 | Richard Stanley |
| 5.8 | Crimes of the Future <sub>tt14549466</sub> | 2022 | 107 | David Cronenberg |
| 5.7 | High Life <sub>tt4827558</sub> | 2018 | 113 | Claire Denis |
| 5.5 | The Day the Earth Stood Still <sub>tt0970416</sub> | 2008 | 104 | Scott Derrickson |
| 5.5 | The Lawnmower Man <sub>tt0104692</sub> | 1992 | 108 | Brett Leonard |
| 5.4 | Masters of the Universe <sub>tt0093507</sub> | 1987 | 106 | Gary Goddard |
| 4.9 | The Platform 2 <sub>tt27729779</sub> | 2024 | 99 | Galder Gaztelu-Urrutia |
| 4.9 | Last Sentinel <sub>tt5153956</sub> | 2023 | 117 | Tanel Toom |
| 4.9 | Space Station 76 <sub>tt2369317</sub> | 2014 | 93 | Jack Plotnick |
| 4.3 | A Sound of Thunder <sub>tt0318081</sub> | 2005 | 110 | Peter Hyams |

<a id="space-and-aliens"></a>

## 🌌 Space and aliens

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 9.3 | **Cosmos (S) (D)** <sub>tt0081846</sub> | 1980 | 60/ep | Carl Sagan, 1980 |
| 9.0 | **Legend of the Galactic Heroes (S) (A)** <sub>tt0096633</sub> | 1988 | 25/ep | Epic space opera, 110 eps |
| 8.7 | **Battlestar Galactica (S)** <sub>tt0407362</sub> | 2004 | 45/ep | Action, Adventure, Drama |
| 8.6 | **Andor (S)** <sub>tt9253284</sub> | 2022 | 60/ep | Adventure, Drama, Fantasy |
| 8.4 | **Orb: On the Movements of the Earth (S) (A)** <sub>tt33044444</sub> | 2024 | ~24/ep | Astronomy and heresy, 15th c. |
| 8.2 | **Final Space (S) (A)** <sub>tt6317068</sub> | 2018 | 30/ep | Animation, Action, Adventure |
| 8.2 | **Trigun (S) (A)** <sub>tt0251439</sub> | 1998 | 24/ep | Space western |
| 8.1 | **For All Mankind (S)** <sub>tt7772588</sub> | 2019 | 60/ep | Alternate-history space race |
| 8.0 | **Planet of the Apes** <sub>tt0063442</sub> | 1968 | 112 | Franklin J. Schaffner |
| 8.0 | **The Orville (S)** <sub>tt5691552</sub> | 2017 | 45/ep | Adventure, Comedy, Sci-Fi |
| 7.9 | Star Trek <sub>tt0796366</sub> | 2009 | 127 | J.J. Abrams |
| 7.9 | Solaris <sub>tt0069293</sub> | 1972 | 167 | Andrei Tarkovsky |
| 7.8 | Cowboy Bebop: The Movie (A) <sub>tt0275277</sub> | 2001 | 115 | Space-western noir (Shin'ichirō Watanabe) |
| 7.8 | Interstella 5555 (A) <sub>tt0368667</sub> | 2003 | 68 | Daisuke Nishio, Hirotoshi Rissen, Kazuhisa Takenouchi |
| 7.6 | Foundation (S) <sub>tt0804484</sub> | 2021 | 60/ep | Drama, Sci-Fi |
| 7.6 | Fantastic Planet (A) <sub>tt0070544</sub> | 1973 | 72 | René Laloux |
| 7.5 | 3 Body Problem (S) <sub>tt13016388</sub> | 2024 | 60/ep | Adventure, Drama, Fantasy |
| 7.3 | First Man <sub>tt1213641</sub> | 2018 | 141 | Neil Armstrong biopic |
| 7.1 | Alien: Earth (S) <sub>tt13623632</sub> | 2025 | 55/ep | Drama, Horror, Sci-Fi |
| 7.1 | On the Silver Globe <sub>tt0093593</sub> | 1988 | 166 | Andrzej Żuławski |
| 7.0 | Independence Day <sub>tt0116629</sub> | 1996 | 145 | Roland Emmerich |
| 7.0 | Stargate <sub>tt0111282</sub> | 1994 | 121 | Roland Emmerich |
| 6.7 | Mickey 17 <sub>tt12299608</sub> | 2025 | 137 | Bong Joon Ho |
| 6.6 | Event Horizon <sub>tt0119081</sub> | 1997 | 96 | Paul W.S. Anderson |
| 5.9 | Nightflyers (S) <sub>tt6903284</sub> | 2018 | 60/ep | Drama, Horror, Mystery |
| 5.7 | High Life <sub>tt4827558</sub> | 2018 | 113 | Claire Denis |
| 5.5 | The Day the Earth Stood Still <sub>tt0970416</sub> | 2008 | 104 | Scott Derrickson |
| 4.9 | Last Sentinel <sub>tt5153956</sub> | 2023 | 117 | Tanel Toom |
| 4.9 | Space Station 76 <sub>tt2369317</sub> | 2014 | 93 | Jack Plotnick |
| 4.6 | Alien Gods (D) <sub>tt11672632</sub> | 2019 | 70 | Ancient-aliens documentary · few votes |

<a id="action-and-blockbusters"></a>

## 💥 Action and blockbusters

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 7.9 | Star Trek <sub>tt0796366</sub> | 2009 | 127 | J.J. Abrams |
| 7.8 | Rogue One: A Star Wars Story <sub>tt3748528</sub> | 2016 | 133 | Gareth Edwards |
| 7.8 | The Fighter <sub>tt0964517</sub> | 2010 | 116 | David O. Russell |
| 7.7 | Everything Everywhere All at Once <sub>tt6710474</sub> | 2022 | 139 | Daniel Kwan, Daniel Scheinert |
| 7.6 | Minority Report <sub>tt0181689</sub> | 2002 | 145 | Steven Spielberg |
| 7.6 | The Count of Monte Cristo <sub>tt26446278</sub> | 2024 | 178 | Alexandre de La Patellière, Matthieu Delaporte |
| 7.6 | Lone Wolf and Cub: Sword of Vengeance <sub>tt0068815</sub> | 1972 | 84 | Classic chanbara, spaghetti-western feel |
| 7.5 | Battle Royale <sub>tt0266308</sub> | 2000 | 114 | Kinji Fukasaku |
| 7.4 | Black Dynamite <sub>tt1190536</sub> | 2009 | 84 | Blaxploitation parody |
| 7.3 | Tenet <sub>tt6723592</sub> | 2020 | 150 | Christopher Nolan |
| 7.3 | Face/Off <sub>tt0119094</sub> | 1997 | 138 | John Woo |
| 7.3 | Kingdom of Heaven <sub>tt0320661</sub> | 2005 | 144 | Ridley Scott |
| 7.3 | Alita: Battle Angel <sub>tt0437086</sub> | 2019 | 122 | Robert Rodriguez |
| 7.2 | Samurai Fiction <sub>tt0170544</sub> | 1998 | 111 | Stylish samurai comedy |
| 7.1 | WarGames <sub>tt0086567</sub> | 1983 | 114 | John Badham |
| 7.0 | Independence Day <sub>tt0116629</sub> | 1996 | 145 | Roland Emmerich |
| 7.0 | Body of Lies <sub>tt0758774</sub> | 2008 | 128 | Ridley Scott |
| 7.0 | Stargate <sub>tt0111282</sub> | 1994 | 121 | Roland Emmerich |
| 7.0 | The Edge <sub>tt0119051</sub> | 1997 | 117 | Lee Tamahori |
| 6.8 | El Mariachi <sub>tt0104815</sub> | 1992 | 81 | Neo-western action |
| 6.7 | The Creator <sub>tt11858890</sub> | 2023 | 133 | Gareth Edwards |
| 6.7 | Bon Cop Bad Cop <sub>tt0479647</sub> | 2006 | 117 | Erik Canuel |
| 6.6 | The Way of the Gun <sub>tt0202677</sub> | 2000 | 119 | Christopher McQuarrie |
| 6.6 | Ring of the Nibelungs <sub>tt0387541</sub> | 2004 | 184 | Uli Edel |
| 6.5 | Swordfish <sub>tt0244244</sub> | 2001 | 99 | Dominic Sena |
| 6.4 | Tomorrowland <sub>tt1964418</sub> | 2015 | 130 | Brad Bird |
| 6.4 | From Paris with Love <sub>tt1179034</sub> | 2010 | 92 | Pierre Morel |
| 6.4 | The Prophecy <sub>tt0114194</sub> | 1995 | 98 | Gregory Widen |
| 6.3 | Once Upon a Time in Mexico <sub>tt0285823</sub> | 2003 | 102 | Neo-western action |
| 6.2 | Inferno <sub>tt3062096</sub> | 2016 | 121 | Ron Howard |
| 6.2 | The Eagle <sub>tt1034389</sub> | 2011 | 114 | Kevin Macdonald |
| 6.1 | Antitrust <sub>tt0218817</sub> | 2001 | 108 | Peter Howitt |
| 5.9 | The Brothers Grimm <sub>tt0355295</sub> | 2005 | 118 | Terry Gilliam |
| 5.7 | MacGruber <sub>tt1470023</sub> | 2010 | 90 | MacGyver parody |
| 5.5 | Driver's Ed <sub>tt9308022</sub> | 2025 | 102 | Bobby Farrelly |
| 5.4 | The Counselor <sub>tt2193215</sub> | 2013 | 117 | Ridley Scott |
| 5.4 | Masters of the Universe <sub>tt0093507</sub> | 1987 | 106 | Gary Goddard |
| 4.3 | A Sound of Thunder <sub>tt0318081</sub> | 2005 | 110 | Peter Hyams |

<a id="crime-and-thriller-2"></a>

## 🔪 Crime and thriller

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.4 | **The Lives of Others** <sub>tt0405094</sub> | 2006 | 137 | Florian Henckel von Donnersmarck |
| 8.2 | **Prisoners** <sub>tt1392214</sub> | 2013 | 153 | Denis Villeneuve |
| 8.2 | **Vertigo** <sub>tt0052357</sub> | 1958 | 128 | Alfred Hitchcock |
| 8.2 | **To Kill a Mockingbird** <sub>tt0056592</sub> | 1962 | 129 | Robert Mulligan |
| 8.0 | **Dog Day Afternoon** <sub>tt0072890</sub> | 1975 | 125 | Sidney Lumet |
| 8.0 | **Butch Cassidy and the Sundance Kid** <sub>tt0064115</sub> | 1969 | 110 | George Roy Hill |
| 8.0 | **Dogville** <sub>tt0276919</sub> | 2003 | 171 | Lars von Trier |
| 8.0 | **Persona** <sub>tt0060827</sub> | 1966 | 83 | Ingmar Bergman |
| 8.0 | **The 400 Blows** <sub>tt0053198</sub> | 1959 | 99 | François Truffaut |
| 8.0 | **The Internet's Own Boy (Aaron Swartz) (D)** <sub>tt3268458</sub> | 2014 | 105 | Brian Knappenberger |
| 8.0 | **Mediator** <sub>tt1191128</sub> | 2008 | 92 | Dito Tsintsadze · few votes |
| 7.9 | Mulholland Drive <sub>tt0166924</sub> | 2001 | 147 | David Lynch |
| 7.9 | True Romance <sub>tt0108399</sub> | 1993 | 119 | Tony Scott |
| 7.9 | Notorious <sub>tt0038787</sub> | 1946 | 102 | Alfred Hitchcock |
| 7.9 | The Bad Sleep Well <sub>tt0054460</sub> | 1960 | 151 | Akira Kurosawa |
| 7.8 | The Irishman <sub>tt1302006</sub> | 2019 | 209 | Martin Scorsese |
| 7.8 | Brazil <sub>tt0088846</sub> | 1985 | 132 | Terry Gilliam |
| 7.8 | The King of Comedy <sub>tt0085794</sub> | 1982 | 109 | Celebrity obsession |
| 7.8 | The Day of the Jackal <sub>tt0069947</sub> | 1973 | 143 | Fred Zinnemann |
| 7.8 | Maradisobis kanoni (The Law of Eternity) <sub>tt0284293</sub> | 1982 | 90 | Based on Nodar Dumbadze · few votes |
| 7.7 | Blue Velvet <sub>tt0090756</sub> | 1986 | 120 | David Lynch |
| 7.7 | Black Book <sub>tt0389557</sub> | 2006 | 145 | Paul Verhoeven |
| 7.6 | Minority Report <sub>tt0181689</sub> | 2002 | 145 | Steven Spielberg |
| 7.6 | Lost Highway <sub>tt0116922</sub> | 1997 | 134 | David Lynch |
| 7.6 | The Count of Monte Cristo <sub>tt26446278</sub> | 2024 | 178 | Alexandre de La Patellière, Matthieu Delaporte |
| 7.6 | The Trial <sub>tt0057427</sub> | 1962 | 119 | Orson Welles |
| 7.6 | An Inspector Calls <sub>tt4271918</sub> | 2015 | 87 | Aisling Walsh |
| 7.5 | Killers of the Flower Moon <sub>tt5537002</sub> | 2023 | 206 | Martin Scorsese |
| 7.5 | The Abyss <sub>tt0096754</sub> | 1989 | 140 | James Cameron |
| 7.5 | Battle Royale <sub>tt0266308</sub> | 2000 | 114 | Kinji Fukasaku |
| 7.5 | Escape from Alcatraz <sub>tt0079116</sub> | 1979 | 112 | Don Siegel |
| 7.5 | Spellbound <sub>tt0038109</sub> | 1945 | 111 | Alfred Hitchcock |
| 7.4 | Conclave <sub>tt20215234</sub> | 2024 | 120 | Edward Berger |
| 7.4 | Marathon Man <sub>tt0074860</sub> | 1976 | 125 | John Schlesinger |
| 7.4 | Blow-Up <sub>tt0060176</sub> | 1966 | 111 | Michelangelo Antonioni |
| 7.4 | Pierrot le fou <sub>tt0059592</sub> | 1965 | 110 | Jean-Luc Godard |
| 7.3 | Tenet <sub>tt6723592</sub> | 2020 | 150 | Christopher Nolan |
| 7.3 | Face/Off <sub>tt0119094</sub> | 1997 | 138 | John Woo |
| 7.3 | Alita: Battle Angel <sub>tt0437086</sub> | 2019 | 122 | Robert Rodriguez |
| 7.3 | Irreversible <sub>tt0290673</sub> | 2002 | 97 | Gaspar Noé |
| 7.2 | Go <sub>tt0139239</sub> | 1999 | 102 | Doug Liman |
| 7.2 | Shallow Grave <sub>tt0111149</sub> | 1994 | 89 | Danny Boyle |
| 7.1 | Glass Onion <sub>tt11564570</sub> | 2022 | 139 | Rian Johnson |
| 7.1 | WarGames <sub>tt0086567</sub> | 1983 | 114 | John Badham |
| 7.1 | Narc <sub>tt0272207</sub> | 2002 | 105 | Joe Carnahan |
| 7.0 | Body of Lies <sub>tt0758774</sub> | 2008 | 128 | Ridley Scott |
| 7.0 | Nightmare Alley <sub>tt7740496</sub> | 2021 | 150 | Guillermo del Toro |
| 7.0 | The Edge <sub>tt0119051</sub> | 1997 | 117 | Lee Tamahori |
| 6.9 | Bottle Rocket <sub>tt0115734</sub> | 1996 | 91 | Wes Anderson |
| 6.9 | The Thomas Crown Affair <sub>tt0063688</sub> | 1968 | 102 | Norman Jewison |
| 6.9 | Alphaville <sub>tt0058898</sub> | 1965 | 99 | Jean-Luc Godard |
| 6.8 | One Hour Photo <sub>tt0265459</sub> | 2002 | 96 | Mark Romanek |
| 6.8 | El Mariachi <sub>tt0104815</sub> | 1992 | 81 | Neo-western action |
| 6.8 | To Die For <sub>tt0114681</sub> | 1995 | 106 | Gus Van Sant |
| 6.7 | The Ninth Gate <sub>tt0142688</sub> | 1999 | 133 | Roman Polanski |
| 6.7 | The Creator <sub>tt11858890</sub> | 2023 | 133 | Gareth Edwards |
| 6.7 | Kalifornia <sub>tt0107302</sub> | 1993 | 117 | Dominic Sena |
| 6.7 | Spider <sub>tt0278731</sub> | 2002 | 98 | David Cronenberg |
| 6.7 | Bon Cop Bad Cop <sub>tt0479647</sub> | 2006 | 117 | Erik Canuel |
| 6.7 | Honeydripper <sub>tt0829193</sub> | 2007 | 124 | John Sayles |
| 6.6 | THX 1138 <sub>tt0066434</sub> | 1971 | 86 | George Lucas |
| 6.6 | The Way of the Gun <sub>tt0202677</sub> | 2000 | 119 | Christopher McQuarrie |
| 6.5 | Swordfish <sub>tt0244244</sub> | 2001 | 99 | Dominic Sena |
| 6.5 | Under the Silver Lake <sub>tt5691670</sub> | 2018 | 139 | David Robert Mitchell |
| 6.4 | From Paris with Love <sub>tt1179034</sub> | 2010 | 92 | Pierre Morel |
| 6.4 | Unlawful Entry <sub>tt0105699</sub> | 1992 | 111 | Jonathan Kaplan |
| 6.4 | The Hot Spot <sub>tt0099797</sub> | 1990 | 130 | Dennis Hopper |
| 6.4 | Brainstorm <sub>tt0085271</sub> | 1983 | 106 | Douglas Trumbull |
| 6.4 | The Death of Dick Long <sub>tt9356952</sub> | 2019 | 100 | Daniel Scheinert |
| 6.4 | More <sub>tt0064694</sub> | 1969 | 112 | Barbet Schroeder |
| 6.3 | Once Upon a Time in Mexico <sub>tt0285823</sub> | 2003 | 102 | Neo-western action |
| 6.3 | Two for the Money <sub>tt0417217</sub> | 2005 | 122 | D.J. Caruso |
| 6.2 | Inferno <sub>tt3062096</sub> | 2016 | 121 | Ron Howard |
| 6.2 | The Limits of Control <sub>tt1135092</sub> | 2009 | 116 | Jim Jarmusch |
| 6.2 | Hyena <sub>tt1837574</sub> | 2014 | 112 | Gerard Johnson |
| 6.1 | Antitrust <sub>tt0218817</sub> | 2001 | 108 | Peter Howitt |
| 6.1 | Burke and Hare <sub>tt1320239</sub> | 2010 | 91 | John Landis |
| 6.0 | Vesper <sub>tt20225374</sub> | 2022 | 114 | Kristina Buozyte, Bruno Samper |
| 5.6 | Regression <sub>tt3319920</sub> | 2015 | 106 | Alejandro Amenábar |
| 5.5 | The Day the Earth Stood Still <sub>tt0970416</sub> | 2008 | 104 | Scott Derrickson |
| 5.4 | The Counselor <sub>tt2193215</sub> | 2013 | 117 | Ridley Scott |

<a id="mystery-and-mind-bending"></a>

## 🧠 Mystery and mind-bending

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.4 | **The Lives of Others** <sub>tt0405094</sub> | 2006 | 137 | Florian Henckel von Donnersmarck |
| 8.2 | **Prisoners** <sub>tt1392214</sub> | 2013 | 153 | Denis Villeneuve |
| 8.2 | **Vertigo** <sub>tt0052357</sub> | 1958 | 128 | Alfred Hitchcock |
| 8.2 | **Searching for Sugar Man (D)** <sub>tt2125608</sub> | 2012 | 86 | Malik Bendjelloul |
| 7.9 | Mulholland Drive <sub>tt0166924</sub> | 2001 | 147 | David Lynch |
| 7.9 | Talk to Her <sub>tt0287467</sub> | 2002 | 112 | Pedro Almodóvar |
| 7.9 | Notorious <sub>tt0038787</sub> | 1946 | 102 | Alfred Hitchcock |
| 7.9 | Solaris <sub>tt0069293</sub> | 1972 | 167 | Andrei Tarkovsky |
| 7.8 | The Man from Earth <sub>tt0756683</sub> | 2007 | 87 | Richard Schenkman |
| 7.8 | The Ballad of Narayama <sub>tt0084390</sub> | 1983 | 130 | Shōhei Imamura (Palme d'Or) |
| 7.7 | Blue Velvet <sub>tt0090756</sub> | 1986 | 120 | David Lynch |
| 7.6 | Minority Report <sub>tt0181689</sub> | 2002 | 145 | Steven Spielberg |
| 7.6 | Lost Highway <sub>tt0116922</sub> | 1997 | 134 | David Lynch |
| 7.6 | The Trial <sub>tt0057427</sub> | 1962 | 119 | Orson Welles |
| 7.6 | An Inspector Calls <sub>tt4271918</sub> | 2015 | 87 | Aisling Walsh |
| 7.5 | The Abyss <sub>tt0096754</sub> | 1989 | 140 | James Cameron |
| 7.5 | Spellbound <sub>tt0038109</sub> | 1945 | 111 | Alfred Hitchcock |
| 7.4 | Blow-Up <sub>tt0060176</sub> | 1966 | 111 | Michelangelo Antonioni |
| 7.4 | Immortal Beloved <sub>tt0110116</sub> | 1994 | 121 | Bernard Rose |
| 7.3 | Pi <sub>tt0138704</sub> | 1998 | 84 | Darren Aronofsky |
| 7.3 | Irreversible <sub>tt0290673</sub> | 2002 | 97 | Gaspar Noé |
| 7.2 | El Topo <sub>tt0067866</sub> | 1970 | 125 | Jodorowsky's surreal 'acid western' |
| 7.2 | Russian Ark <sub>tt0318034</sub> | 2002 | 99 | Aleksandr Sokurov |
| 7.2 | The Blood of a Poet <sub>tt0021331</sub> | 1932 | 55 | Jean Cocteau |
| 7.1 | Glass Onion <sub>tt11564570</sub> | 2022 | 139 | Rian Johnson |
| 7.1 | Nosferatu <sub>tt5040012</sub> | 2024 | 132 | Robert Eggers |
| 7.1 | Narc <sub>tt0272207</sub> | 2002 | 105 | Joe Carnahan |
| 6.9 | Alphaville <sub>tt0058898</sub> | 1965 | 99 | Jean-Luc Godard |
| 6.7 | The Ninth Gate <sub>tt0142688</sub> | 1999 | 133 | Roman Polanski |
| 6.7 | Spider <sub>tt0278731</sub> | 2002 | 98 | David Cronenberg |
| 6.5 | Crimson Peak <sub>tt2554274</sub> | 2015 | 119 | Guillermo del Toro |
| 6.5 | Under the Silver Lake <sub>tt5691670</sub> | 2018 | 139 | David Robert Mitchell |
| 6.5 | The Endless <sub>tt3986820</sub> | 2017 | 111 | Justin Benson, Aaron Moorhead |
| 6.5 | Stealing Beauty <sub>tt0117737</sub> | 1996 | 118 | Bernardo Bertolucci |
| 6.4 | Tomorrowland <sub>tt1964418</sub> | 2015 | 130 | Brad Bird |
| 6.4 | The Prophecy <sub>tt0114194</sub> | 1995 | 98 | Gregory Widen |
| 6.2 | Inferno <sub>tt3062096</sub> | 2016 | 121 | Ron Howard |
| 6.2 | The Limits of Control <sub>tt1135092</sub> | 2009 | 116 | Jim Jarmusch |
| 5.9 | The Brothers Grimm <sub>tt0355295</sub> | 2005 | 118 | Terry Gilliam |
| 5.8 | Possum <sub>tt6081670</sub> | 2018 | 85 | Matthew Holness |
| 5.6 | Regression <sub>tt3319920</sub> | 2015 | 106 | Alejandro Amenábar |
| 5.4 | The Counselor <sub>tt2193215</sub> | 2013 | 117 | Ridley Scott |
| 5.2 | Shutter <sub>tt0482599</sub> | 2008 | 85 | Masayuki Ochiai |
| 4.9 | Last Sentinel <sub>tt5153956</sub> | 2023 | 117 | Tanel Toom |
| 4.8 | A Serbian Film <sub>tt1273235</sub> | 2010 | 104 | Srdjan Spasojevic |

<a id="horror"></a>

## 👻 Horror

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.1 | **Faust** <sub>tt0016847</sub> | 1926 | 107 | F.W. Murnau |
| 7.9 | Kwaidan <sub>tt0058279</sub> | 1964 | 183 | Ghost stories, incl. the Heike samurai tale |
| 7.5 | Sinners <sub>tt31193180</sub> | 2025 | 137 | Ryan Coogler |
| 7.5 | Memories (A) <sub>tt0113799</sub> | 1995 | 113 | Katsuhiro Ōtomo, Kōji Morimoto, Tensai Okamura |
| 7.3 | Pi <sub>tt0138704</sub> | 1998 | 84 | Darren Aronofsky |
| 7.3 | The Devil's Backbone <sub>tt0256009</sub> | 2001 | 106 | Guillermo del Toro |
| 7.3 | A Page of Madness <sub>tt0017048</sub> | 1926 | 70 | Teinosuke Kinugasa |
| 7.3 | Kizumonogatari Part 1: Tekketsu (A) <sub>tt3138698</sub> | 2016 | 64 | Tatsuya Oishi, Akiyuki Shinbō |
| 7.3 | Faust (A) <sub>tt0109781</sub> | 1994 | 97 | Jan Švankmajer |
| 7.2 | Dead Ringers <sub>tt0094964</sub> | 1988 | 116 | David Cronenberg |
| 7.2 | Birdboy: The Forgotten Children (A) <sub>tt5004766</sub> | 2015 | 76 | Pedro Rivero, Alberto Vázquez |
| 7.1 | Nosferatu <sub>tt5040012</sub> | 2024 | 132 | Robert Eggers |
| 7.1 | Videodrome <sub>tt0086541</sub> | 1983 | 87 | David Cronenberg |
| 7.1 | Dante's Inferno <sub>tt0002130</sub> | 1911 | 71 | Francesco Bertolini, Adolfo Padovan, Giuseppe de Liguoro |
| 7.0 | Heretic <sub>tt28015403</sub> | 2024 | 111 | Scott Beck, Bryan Woods |
| 7.0 | Neo Tokyo (A) <sub>tt0185481</sub> | 1987 | 50 | Yoshiaki Kawajiri, Rintarō, Katsuhiro Ōtomo |
| 6.9 | Tetsuo: The Iron Man <sub>tt0096251</sub> | 1989 | 67 | Shin'ya Tsukamoto |
| 6.7 | Cronos <sub>tt0104029</sub> | 1992 | 94 | Guillermo del Toro |
| 6.6 | Event Horizon <sub>tt0119081</sub> | 1997 | 96 | Paul W.S. Anderson |
| 6.5 | Crimson Peak <sub>tt2554274</sub> | 2015 | 119 | Guillermo del Toro |
| 6.5 | The Endless <sub>tt3986820</sub> | 2017 | 111 | Justin Benson, Aaron Moorhead |
| 6.5 | Dante's Inferno: An Animated Epic (A) <sub>tt1401113</sub> | 2010 | 88 | Victor Cook, Mike Disa, Sangjin Kim, Seungkyu Lee, Shûkô Murase, Jong-Sik Nam, Yasuomi Umetsu |
| 6.4 | The Cell <sub>tt0209958</sub> | 2000 | 107 | Tarsem Singh |
| 6.4 | The Prophecy <sub>tt0114194</sub> | 1995 | 98 | Gregory Widen |
| 6.4 | Errementari <sub>tt5592878</sub> | 2017 | 98 | Paul Urkijo Alijo |
| 6.3 | Wolf <sub>tt0111742</sub> | 1994 | 125 | Mike Nichols |
| 6.3 | Demon City Shinjuku (A) <sub>tt0094995</sub> | 1988 | 82 | Yoshiaki Kawajiri |
| 6.2 | Dark Shadows <sub>tt1077368</sub> | 2012 | 113 | Tim Burton |
| 6.1 | Vampire's Kiss <sub>tt0098577</sub> | 1988 | 103 | Robert Bierman |
| 6.0 | Hardware <sub>tt0099740</sub> | 1990 | 94 | Richard Stanley |
| 5.9 | The Brothers Grimm <sub>tt0355295</sub> | 2005 | 118 | Terry Gilliam |
| 5.8 | Crimes of the Future <sub>tt14549466</sub> | 2022 | 107 | David Cronenberg |
| 5.8 | Possum <sub>tt6081670</sub> | 2018 | 85 | Matthew Holness |
| 5.7 | High Life <sub>tt4827558</sub> | 2018 | 113 | Claire Denis |
| 5.5 | The Lawnmower Man <sub>tt0104692</sub> | 1992 | 108 | Brett Leonard |
| 5.5 | Begotten <sub>tt0101420</sub> | 1989 | 72 | E. Elias Merhige |
| 5.2 | Shutter <sub>tt0482599</sub> | 2008 | 85 | Masayuki Ochiai |
| 4.9 | The Platform 2 <sub>tt27729779</sub> | 2024 | 99 | Galder Gaztelu-Urrutia |
| 4.9 | Last Sentinel <sub>tt5153956</sub> | 2023 | 117 | Tanel Toom |
| 4.8 | A Serbian Film <sub>tt1273235</sub> | 2010 | 104 | Srdjan Spasojevic |
| 4.3 | A Sound of Thunder <sub>tt0318081</sub> | 2005 | 110 | Peter Hyams |
| — | Werwulf <sub>tt35514120</sub> | 2026 | 120 | Robert Eggers |

<a id="war"></a>

## ⚔️ War

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.5 | **Grave of the Fireflies (A)** <sub>tt0095327</sub> | 1988 | 88 | Isao Takahata |
| 8.5 | **The Human Condition I** <sub>tt0053114</sub> | 1959 | 208 | Part 1 of Kobayashi's 9-hour war trilogy |
| 8.4 | **Paths of Glory** <sub>tt0050825</sub> | 1957 | 88 | Stanley Kubrick |
| 8.3 | **Lawrence of Arabia** <sub>tt0056172</sub> | 1962 | 227 | David Lean |
| 8.3 | **War and Peace** <sub>tt0063794</sub> | 1965 | 373 | Sergey Bondarchuk |
| 8.0 | **Waltz with Bashir (A) (D)** <sub>tt1185616</sub> | 2008 | 90 | Ari Folman |
| 8.0 | **Barefoot Gen (A)** <sub>tt0085218</sub> | 1983 | 83 | Hiroshima |
| 7.9 | Kagemusha <sub>tt0080979</sub> | 1980 | 162 | Akira Kurosawa |
| 7.9 | Lessons of Darkness (D) <sub>tt0104706</sub> | 1992 | 54 | Werner Herzog |
| 7.8 | All Quiet on the Western Front <sub>tt1016150</sub> | 2022 | 148 | Edward Berger |
| 7.8 | The Wind Rises (A) <sub>tt2013293</sub> | 2013 | 126 | Hayao Miyazaki |
| 7.7 | Beasts of No Nation <sub>tt1365050</sub> | 2015 | 137 | Cary Joji Fukunaga |
| 7.7 | Black Book <sub>tt0389557</sub> | 2006 | 145 | Paul Verhoeven |
| 7.7 | Twelve O'Clock High <sub>tt0041996</sub> | 1949 | 132 | Henry King |
| 7.4 | Gallipoli <sub>tt0082432</sub> | 1981 | 110 | Peter Weir |
| 7.3 | Kingdom of Heaven <sub>tt0320661</sub> | 2005 | 144 | Ridley Scott |
| 7.3 | Heroic Times (A) <sub>tt0847478</sub> | 1983 | 84 | József Gémes · few votes |
| 7.2 | War Horse <sub>tt1568911</sub> | 2011 | 146 | Steven Spielberg |
| 6.8 | Stripes <sub>tt0083131</sub> | 1981 | 106 | Ivan Reitman |
| 6.8 | Slaughterhouse-Five <sub>tt0069280</sub> | 1972 | 104 | George Roy Hill |
| 6.6 | Max <sub>tt3369806</sub> | 2015 | 111 | Boaz Yakin |
| 6.4 | Beyond Borders <sub>tt0294357</sub> | 2003 | 127 | Martin Campbell |
| 6.3 | Peace on Earth <sub>tt0008416</sub> | 1917 | 82 | Holger-Madsen · few votes |

<a id="historical-and-period"></a>

## 🏛 Historical and period

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.5 | **The Human Condition I** <sub>tt0053114</sub> | 1959 | 208 | Part 1 of Kobayashi's 9-hour war trilogy |
| 8.4 | **Paths of Glory** <sub>tt0050825</sub> | 1957 | 88 | Stanley Kubrick |
| 8.3 | **Lawrence of Arabia** <sub>tt0056172</sub> | 1962 | 227 | David Lean |
| 8.3 | **War and Peace** <sub>tt0063794</sub> | 1965 | 373 | Sergey Bondarchuk |
| 8.2 | **The Elephant Man** <sub>tt0080678</sub> | 1980 | 124 | David Lynch |
| 8.1 | **Ben-Hur** <sub>tt0052618</sub> | 1959 | 212 | William Wyler |
| 8.0 | **Waltz with Bashir (A) (D)** <sub>tt1185616</sub> | 2008 | 90 | Ari Folman |
| 8.0 | **Barefoot Gen (A)** <sub>tt0085218</sub> | 1983 | 83 | Hiroshima |
| 8.0 | **Into the West (S)** <sub>tt0409572</sub> | 2005 | 92/ep | Spielberg-produced frontier saga |
| 7.9 | Kagemusha <sub>tt0080979</sub> | 1980 | 162 | Akira Kurosawa |
| 7.9 | Kwaidan <sub>tt0058279</sub> | 1964 | 183 | Ghost stories, incl. the Heike samurai tale |
| 7.9 | Mishima: A Life in Four Chapters <sub>tt0089603</sub> | 1985 | 120 | The writer and the samurai ideal |
| 7.9 | The Tragedy of Man (A) <sub>tt0176694</sub> | 2011 | 166 | Marcell Jankovics |
| 7.8 | The Irishman <sub>tt1302006</sub> | 2019 | 209 | Martin Scorsese |
| 7.8 | The Wind Rises (A) <sub>tt2013293</sub> | 2013 | 126 | Hayao Miyazaki |
| 7.8 | The Right Stuff <sub>tt0086197</sub> | 1983 | 193 | Philip Kaufman |
| 7.7 | The Last Emperor <sub>tt0093389</sub> | 1987 | 163 | Bernardo Bertolucci |
| 7.7 | Malcolm X <sub>tt0104797</sub> | 1992 | 202 | Spike Lee |
| 7.7 | Twelve O'Clock High <sub>tt0041996</sub> | 1949 | 132 | Henry King |
| 7.7 | Crime and Punishment <sub>tt0064839</sub> | 1970 | 221 | Lev Kulidzhanov |
| 7.6 | The Count of Monte Cristo <sub>tt26446278</sub> | 2024 | 178 | Alexandre de La Patellière, Matthieu Delaporte |
| 7.6 | Lone Wolf and Cub: Sword of Vengeance <sub>tt0068815</sub> | 1972 | 84 | Classic chanbara, spaghetti-western feel |
| 7.5 | Killers of the Flower Moon <sub>tt5537002</sub> | 2023 | 206 | Martin Scorsese |
| 7.5 | The Color of Pomegranates <sub>tt0063555</sub> | 1969 | 79 | Armenian film by Tbilisi-born Sergei Parajanov |
| 7.4 | Gallipoli <sub>tt0082432</sub> | 1981 | 110 | Peter Weir |
| 7.4 | Immortal Beloved <sub>tt0110116</sub> | 1994 | 121 | Bernard Rose |
| 7.3 | Kingdom of Heaven <sub>tt0320661</sub> | 2005 | 144 | Ridley Scott |
| 7.3 | First Man <sub>tt1213641</sub> | 2018 | 141 | Neil Armstrong biopic |
| 7.3 | Lust for Life <sub>tt0049456</sub> | 1956 | 122 | Vincente Minnelli, George Cukor |
| 7.3 | Heroic Times (A) <sub>tt0847478</sub> | 1983 | 84 | József Gémes · few votes |
| 7.2 | Vice <sub>tt6266538</sub> | 2018 | 132 | Dick Cheney |
| 7.2 | War Horse <sub>tt1568911</sub> | 2011 | 146 | Steven Spielberg |
| 7.2 | Pirates of Silicon Valley <sub>tt0168122</sub> | 1999 | 95 | Martyn Burke |
| 7.2 | Russian Ark <sub>tt0318034</sub> | 2002 | 99 | Aleksandr Sokurov |
| 7.2 | American Pop (A) <sub>tt0082009</sub> | 1981 | 96 | Ralph Bakshi |
| 7.2 | Samurai Fiction <sub>tt0170544</sub> | 1998 | 111 | Stylish samurai comedy |
| 7.1 | Shakespeare in Love <sub>tt0138097</sub> | 1998 | 123 | John Madden |
| 6.7 | Honeydripper <sub>tt0829193</sub> | 2007 | 124 | John Sayles |
| 6.3 | The Return <sub>tt19861162</sub> | 2024 | 116 | Uberto Pasolini |
| 6.2 | The Eagle <sub>tt1034389</sub> | 2011 | 114 | Kevin Macdonald |
| 6.1 | Burke and Hare <sub>tt1320239</sub> | 2010 | 91 | John Landis |
| 6.1 | Moses the Lawgiver (S) <sub>tt0072547</sub> | 1974 | 360/ep | Drama · few votes |

<a id="biopics-and-true-stories"></a>

## 👤 Biopics and true stories

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.3 | **Lawrence of Arabia** <sub>tt0056172</sub> | 1962 | 227 | David Lean |
| 8.2 | **The Elephant Man** <sub>tt0080678</sub> | 1980 | 124 | David Lynch |
| 8.2 | **Searching for Sugar Man (D)** <sub>tt2125608</sub> | 2012 | 86 | Malik Bendjelloul |
| 8.0 | **Dog Day Afternoon** <sub>tt0072890</sub> | 1975 | 125 | Sidney Lumet |
| 8.0 | **Butch Cassidy and the Sundance Kid** <sub>tt0064115</sub> | 1969 | 110 | George Roy Hill |
| 8.0 | **Waltz with Bashir (A) (D)** <sub>tt1185616</sub> | 2008 | 90 | Ari Folman |
| 8.0 | **Citizenfour (D)** <sub>tt4044364</sub> | 2014 | 114 | Laura Poitras |
| 8.0 | **The Internet's Own Boy (Aaron Swartz) (D)** <sub>tt3268458</sub> | 2014 | 105 | Brian Knappenberger |
| 8.0 | **Barefoot Gen (A)** <sub>tt0085218</sub> | 1983 | 83 | Hiroshima |
| 8.0 | **Rezo (A) (D)** <sub>tt7526492</sub> | 2018 | 62 | Animated documentary about Rezo Gabriadze · few votes |
| 7.9 | The Mirror <sub>tt0072443</sub> | 1975 | 107 | Andrei Tarkovsky |
| 7.9 | Mishima: A Life in Four Chapters <sub>tt0089603</sub> | 1985 | 120 | The writer and the samurai ideal |
| 7.8 | The Irishman <sub>tt1302006</sub> | 2019 | 209 | Martin Scorsese |
| 7.8 | The Fighter <sub>tt0964517</sub> | 2010 | 116 | David O. Russell |
| 7.8 | Walk the Line <sub>tt0358273</sub> | 2005 | 136 | James Mangold |
| 7.8 | The Wind Rises (A) <sub>tt2013293</sub> | 2013 | 126 | Hayao Miyazaki |
| 7.8 | My Left Foot <sub>tt0097937</sub> | 1989 | 103 | Jim Sheridan |
| 7.8 | The Right Stuff <sub>tt0086197</sub> | 1983 | 193 | Philip Kaufman |
| 7.7 | The Last Emperor <sub>tt0093389</sub> | 1987 | 163 | Bernardo Bertolucci |
| 7.7 | Malcolm X <sub>tt0104797</sub> | 1992 | 202 | Spike Lee |
| 7.6 | Moneyball <sub>tt1210166</sub> | 2011 | 133 | Bennett Miller |
| 7.6 | Maudie <sub>tt3721954</sub> | 2016 | 115 | Aisling Walsh |
| 7.5 | Escape from Alcatraz <sub>tt0079116</sub> | 1979 | 112 | Don Siegel |
| 7.5 | The Color of Pomegranates <sub>tt0063555</sub> | 1969 | 79 | Armenian film by Tbilisi-born Sergei Parajanov |
| 7.4 | Love & Mercy <sub>tt0903657</sub> | 2014 | 121 | Bill Pohlad |
| 7.4 | Immortal Beloved <sub>tt0110116</sub> | 1994 | 121 | Bernard Rose |
| 7.4 | Becoming Led Zeppelin (D) <sub>tt10365912</sub> | 2025 | 122 | Bernard MacMahon |
| 7.3 | First Man <sub>tt1213641</sub> | 2018 | 141 | Neil Armstrong biopic |
| 7.3 | Lust for Life <sub>tt0049456</sub> | 1956 | 122 | Vincente Minnelli, George Cukor |
| 7.2 | Steve Jobs <sub>tt2080374</sub> | 2015 | 122 | Danny Boyle |
| 7.2 | Vice <sub>tt6266538</sub> | 2018 | 132 | Dick Cheney |
| 7.2 | The Man Who Knew Infinity <sub>tt0787524</sub> | 2015 | 108 | Matt Brown |
| 7.2 | This Boy's Life <sub>tt0108330</sub> | 1993 | 115 | Michael Caton-Jones |
| 7.2 | Pirates of Silicon Valley <sub>tt0168122</sub> | 1999 | 95 | Martyn Burke |
| 7.2 | The Buddy Holly Story <sub>tt0077280</sub> | 1978 | 114 | Steve Rash |
| 7.0 | La Bamba <sub>tt0093378</sub> | 1987 | 108 | Luis Valdez |
| 6.6 | Dangerous Minds <sub>tt0112792</sub> | 1995 | 99 | John N. Smith |
| 6.5 | Where the Buffalo Roam <sub>tt0081748</sub> | 1980 | 99 | Art Linson |
| 6.5 | Sex, Drugs & Taxation <sub>tt2191400</sub> | 2013 | 110 | Christoffer Boe |
| 6.3 | Great Balls of Fire! <sub>tt0097457</sub> | 1989 | 108 | Jim McBride |
| 6.3 | Henry & June <sub>tt0099762</sub> | 1990 | 136 | Philip Kaufman |

<a id="music-films"></a>

## 🎸 Music films

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.2 | **Searching for Sugar Man (D)** <sub>tt2125608</sub> | 2012 | 86 | Malik Bendjelloul |
| 8.2 | **Koyaanisqatsi (D)** <sub>tt0085809</sub> | 1982 | 86 | Godfrey Reggio |
| 8.1 | **Autumn Sonata** <sub>tt0077711</sub> | 1978 | 99 | Ingmar Bergman |
| 8.0 | **Pink Floyd: The Wall** <sub>tt0084503</sub> | 1982 | 95 | Alan Parker |
| 7.9 | This Is Spinal Tap <sub>tt0088258</sub> | 1984 | 82 | Rock mockumentary (Rob Reiner) |
| 7.8 | Walk the Line <sub>tt0358273</sub> | 2005 | 136 | James Mangold |
| 7.8 | Interstella 5555 (A) <sub>tt0368667</sub> | 2003 | 68 | Daisuke Nishio, Hirotoshi Rissen, Kazuhisa Takenouchi |
| 7.8 | Sigur Rós: Inni (D) <sub>tt2011232</sub> | 2011 | 74 | Vincent Morisset · few votes |
| 7.7 | Sound of Metal <sub>tt5363618</sub> | 2019 | 120 | Darius Marder |
| 7.6 | O Lucky Man! <sub>tt0070464</sub> | 1973 | 178 | Lindsay Anderson |
| 7.6 | Once Upon a Time There Was a Singing Blackbird <sub>tt0151035</sub> | 1970 | 85 | Otar Iosseliani |
| 7.5 | The Color of Pomegranates <sub>tt0063555</sub> | 1969 | 79 | Armenian film by Tbilisi-born Sergei Parajanov |
| 7.4 | Love & Mercy <sub>tt0903657</sub> | 2014 | 121 | Bill Pohlad |
| 7.4 | Immortal Beloved <sub>tt0110116</sub> | 1994 | 121 | Bernard Rose |
| 7.4 | Entergalactic (A) <sub>tt10687116</sub> | 2022 | 93 | Fletcher Moules |
| 7.4 | Becoming Led Zeppelin (D) <sub>tt10365912</sub> | 2025 | 122 | Bernard MacMahon |
| 7.3 | The Rutles: All You Need Is Cash <sub>tt0077147</sub> | 1978 | 76 | Beatles mockumentary (Eric Idle) |
| 7.2 | The Buddy Holly Story <sub>tt0077280</sub> | 1978 | 114 | Steve Rash |
| 7.2 | American Pop (A) <sub>tt0082009</sub> | 1981 | 96 | Ralph Bakshi |
| 7.0 | That Thing You Do! <sub>tt0117887</sub> | 1996 | 108 | Tom Hanks |
| 7.0 | La Bamba <sub>tt0093378</sub> | 1987 | 108 | Luis Valdez |
| 7.0 | Genius Party Beyond (A) <sub>tt1305678</sub> | 2008 | 85 | Mahiro Maeda, Masahiro Maeda, Kōji Morimoto, Kazuto Nakazawa, Tatsuyuki Tanaka, Shin'ya Ôhira |
| 6.9 | Frank <sub>tt1605717</sub> | 2014 | 95 | Lenny Abrahamson |
| 6.9 | Tonite Let's All Make Love in London (D) <sub>tt0062379</sub> | 1967 | 70 | Peter Whitehead · few votes |
| 6.7 | Mo' Better Blues <sub>tt0100168</sub> | 1990 | 130 | Spike Lee |
| 6.7 | Honeydripper <sub>tt0829193</sub> | 2007 | 124 | John Sayles |
| 6.6 | The Polar Express (A) <sub>tt0338348</sub> | 2004 | 100 | Robert Zemeckis |
| 6.3 | Rock Star <sub>tt0202470</sub> | 2001 | 105 | Stephen Herek |
| 6.3 | Great Balls of Fire! <sub>tt0097457</sub> | 1989 | 108 | Jim McBride |
| 6.3 | CB4 <sub>tt0106500</sub> | 1993 | 89 | Hip-hop parody (Chris Rock) |
| 6.2 | A Night at the Roxbury <sub>tt0120770</sub> | 1998 | 82 | John Fortenberry |
| 6.2 | One + One (D) <sub>tt0063665</sub> | 1968 | 115 | Jean-Luc Godard |
| 5.9 | Rock of Ages <sub>tt1336608</sub> | 2012 | 123 | Adam Shankman |

<a id="hackers-tech-and-math"></a>

## 💻 Hackers, tech and math

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.5 | **Pantheon (S) (A)** <sub>tt11680642</sub> | 2022 | 41/ep | Animation, Action, Adventure |
| 8.0 | **Citizenfour (D)** <sub>tt4044364</sub> | 2014 | 114 | Laura Poitras |
| 8.0 | **The Internet's Own Boy (Aaron Swartz) (D)** <sub>tt3268458</sub> | 2014 | 105 | Brian Knappenberger |
| 7.9 | The Billion Dollar Code (S) <sub>tt15392100</sub> | 2021 | 60/ep | Biography, Crime, Drama |
| 7.7 | Upload (S) <sub>tt7826376</sub> | 2020 | 30/ep | Comedy, Mystery, Sci-Fi |
| 7.4 | The Playlist (S) <sub>tt11564258</sub> | 2022 | 50/ep | Biography, Drama, Music |
| 7.3 | Pi <sub>tt0138704</sub> | 1998 | 84 | Darren Aronofsky |
| 7.3 | Alternative Math <sub>tt7044478</sub> | 2017 | 9 | David Maddox |
| 7.2 | Steve Jobs <sub>tt2080374</sub> | 2015 | 122 | Danny Boyle |
| 7.2 | The Man Who Knew Infinity <sub>tt0787524</sub> | 2015 | 108 | Matt Brown |
| 7.2 | Pirates of Silicon Valley <sub>tt0168122</sub> | 1999 | 95 | Martyn Burke |
| 7.1 | WarGames <sub>tt0086567</sub> | 1983 | 114 | John Badham |
| 7.1 | Videodrome <sub>tt0086541</sub> | 1983 | 87 | David Cronenberg |
| 7.0 | Zero Day (S) <sub>tt23872886</sub> | 2025 | 50/ep | Drama, Thriller |
| 6.5 | Swordfish <sub>tt0244244</sub> | 2001 | 99 | Dominic Sena |
| 6.4 | Brainstorm <sub>tt0085271</sub> | 1983 | 106 | Douglas Trumbull |
| 6.1 | Antitrust <sub>tt0218817</sub> | 2001 | 108 | Peter Howitt |
| 5.5 | The Lawnmower Man <sub>tt0104692</sub> | 1992 | 108 | Brett Leonard |

<a id="drama-and-romance"></a>

## ❤️ Drama and romance

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.6 | **Tetri bairagebi (White Flags)** <sub>tt0848477</sub> | 1990 | 168 | Giga Lortkipanidze · few votes |
| 8.5 | **Cinema Paradiso** <sub>tt0095765</sub> | 1988 | 174 | Giuseppe Tornatore |
| 8.4 | **Good Will Hunting** <sub>tt0119217</sub> | 1997 | 126 | Gus Van Sant |
| 8.3 | **Ikiru** <sub>tt0044741</sub> | 1952 | 143 | Akira Kurosawa |
| 8.3 | **War and Peace** <sub>tt0063794</sub> | 1965 | 373 | Sergey Bondarchuk |
| 8.2 | **Vertigo** <sub>tt0052357</sub> | 1958 | 128 | Alfred Hitchcock |
| 8.1 | **Stand by Me** <sub>tt0092005</sub> | 1986 | 89 | Rob Reiner |
| 8.1 | **Ben-Hur** <sub>tt0052618</sub> | 1959 | 212 | William Wyler |
| 8.1 | **Wild Strawberries** <sub>tt0050986</sub> | 1957 | 92 | Ingmar Bergman |
| 8.1 | **Fanny and Alexander** <sub>tt0083922</sub> | 1982 | 188 | Ingmar Bergman |
| 8.0 | **Magnolia** <sub>tt0175880</sub> | 1999 | 188 | Paul Thomas Anderson |
| 8.0 | **Network** <sub>tt0074958</sub> | 1976 | 121 | TV news satire |
| 8.0 | **Roman Holiday** <sub>tt0046250</sub> | 1953 | 118 | William Wyler |
| 8.0 | **Paris, Texas** <sub>tt0087884</sub> | 1984 | 145 | Wim Wenders |
| 8.0 | **8½** <sub>tt0056801</sub> | 1963 | 138 | Federico Fellini |
| 8.0 | **La Strada** <sub>tt0047528</sub> | 1954 | 108 | Federico Fellini |
| 8.0 | **The Tale of The Princess Kaguya (A)** <sub>tt2576852</sub> | 2013 | 137 | Isao Takahata |
| 7.9 | True Romance <sub>tt0108399</sub> | 1993 | 119 | Tony Scott |
| 7.9 | Talk to Her <sub>tt0287467</sub> | 2002 | 112 | Pedro Almodóvar |
| 7.9 | Notorious <sub>tt0038787</sub> | 1946 | 102 | Alfred Hitchcock |
| 7.9 | Wings of Desire <sub>tt0093191</sub> | 1987 | 128 | Wim Wenders |
| 7.9 | Cries & Whispers <sub>tt0069467</sub> | 1972 | 92 | Ingmar Bergman |
| 7.9 | Didi mtsvane veli (The Great Green Valley) <sub>tt0274462</sub> | 1967 | 85 | Merab Kokochashvili · few votes |
| 7.8 | Walk the Line <sub>tt0358273</sub> | 2005 | 136 | James Mangold |
| 7.8 | The Artist <sub>tt1655442</sub> | 2011 | 100 | Michel Hazanavicius |
| 7.8 | Kramer vs. Kramer <sub>tt0079417</sub> | 1979 | 105 | Robert Benton |
| 7.8 | The Wind Rises (A) <sub>tt2013293</sub> | 2013 | 126 | Hayao Miyazaki |
| 7.8 | Hiroshima Mon Amour <sub>tt0052893</sub> | 1959 | 90 | Alain Resnais |
| 7.8 | The Sacrifice <sub>tt0091670</sub> | 1986 | 149 | Andrei Tarkovsky |
| 7.7 | The Verdict <sub>tt0084855</sub> | 1982 | 129 | Sidney Lumet |
| 7.7 | Diary of a Country Priest <sub>tt0042619</sub> | 1951 | 95 | Robert Bresson |
| 7.7 | Crime and Punishment <sub>tt0064839</sub> | 1970 | 221 | Lev Kulidzhanov |
| 7.6 | The Count of Monte Cristo <sub>tt26446278</sub> | 2024 | 178 | Alexandre de La Patellière, Matthieu Delaporte |
| 7.6 | Maudie <sub>tt3721954</sub> | 2016 | 115 | Aisling Walsh |
| 7.6 | Falling Leaves (Giorgobistve) <sub>tt0171343</sub> | 1966 | 91 | Otar Iosseliani's debut feature |
| 7.5 | Spellbound <sub>tt0038109</sub> | 1945 | 111 | Alfred Hitchcock |
| 7.5 | The Red Turtle (A) <sub>tt3666024</sub> | 2016 | 80 | Michael Dudok de Wit |
| 7.4 | Pierrot le fou <sub>tt0059592</sub> | 1965 | 110 | Jean-Luc Godard |
| 7.4 | Contempt <sub>tt0057345</sub> | 1963 | 102 | Jean-Luc Godard |
| 7.4 | Immortal Beloved <sub>tt0110116</sub> | 1994 | 121 | Bernard Rose |
| 7.4 | Entergalactic (A) <sub>tt10687116</sub> | 2022 | 93 | Fletcher Moules |
| 7.3 | The Secret Life of Walter Mitty <sub>tt0359950</sub> | 2013 | 114 | Ben Stiller |
| 7.3 | Kizumonogatari Part 1: Tekketsu (A) <sub>tt3138698</sub> | 2016 | 64 | Tatsuya Oishi, Akiyuki Shinbō |
| 7.2 | The Age of Innocence <sub>tt0106226</sub> | 1993 | 139 | Martin Scorsese |
| 7.2 | The Science of Sleep <sub>tt0354899</sub> | 2006 | 105 | Michel Gondry |
| 7.2 | The Unbearable Lightness of Being <sub>tt0096332</sub> | 1988 | 171 | Philip Kaufman |
| 7.2 | De vliegende Hollander <sub>tt0114864</sub> | 1995 | 140 | Jos Stelling · few votes |
| 7.2 | Pastorale (Pastorali) <sub>tt0124046</sub> | 1975 | 95 | Otar Iosseliani · few votes |
| 7.1 | Shakespeare in Love <sub>tt0138097</sub> | 1998 | 123 | John Madden |
| 7.1 | The Cat Returns (A) <sub>tt0347618</sub> | 2002 | 75 | Hiroyuki Morita |
| 7.1 | Dakarguli samotkhe (Lost Paradise) <sub>tt0261634</sub> | 1937 | 85 | Davit Rondeli · few votes |
| 6.9 | The Thomas Crown Affair <sub>tt0063688</sub> | 1968 | 102 | Norman Jewison |
| 6.8 | Martokhela monadire (The Lonely Hunter) <sub>tt0098013</sub> | 1989 | 145 | Keti Dolidze · few votes |
| 6.7 | Damage <sub>tt0104237</sub> | 1992 | 111 | Louis Malle |
| 6.7 | Mo' Better Blues <sub>tt0100168</sub> | 1990 | 130 | Spike Lee |
| 6.6 | In the Realm of the Senses <sub>tt0074102</sub> | 1976 | 109 | Nagisa Ōshima |
| 6.5 | Crimson Peak <sub>tt2554274</sub> | 2015 | 119 | Guillermo del Toro |
| 6.5 | Stealing Beauty <sub>tt0117737</sub> | 1996 | 118 | Bernardo Bertolucci |
| 6.5 | The Pillow Book <sub>tt0114134</sub> | 1996 | 126 | Peter Greenaway |
| 6.4 | Beyond Borders <sub>tt0294357</sub> | 2003 | 127 | Martin Campbell |
| 6.4 | Jamón Jamón <sub>tt0104545</sub> | 1992 | 95 | Bigas Luna |
| 6.4 | The Hot Spot <sub>tt0099797</sub> | 1990 | 130 | Dennis Hopper |
| 6.4 | More <sub>tt0064694</sub> | 1969 | 112 | Barbet Schroeder |
| 6.3 | Wolf <sub>tt0111742</sub> | 1994 | 125 | Mike Nichols |
| 6.2 | This Is 40 <sub>tt1758830</sub> | 2012 | 134 | Judd Apatow |
| 6.2 | A Night at the Roxbury <sub>tt0120770</sub> | 1998 | 82 | John Fortenberry |
| 6.2 | Fools Rush In <sub>tt0119141</sub> | 1997 | 109 | Andy Tennant |
| 6.2 | Little Buddha <sub>tt0107426</sub> | 1993 | 123 | Bernardo Bertolucci |
| 6.1 | Love Lasts Three Years <sub>tt1638328</sub> | 2011 | 98 | Frédéric Beigbeder |
| 6.0 | Steppenwolf <sub>tt0072206</sub> | 1974 | 107 | Fred Haines |
| 5.9 | Rock of Ages <sub>tt1336608</sub> | 2012 | 123 | Adam Shankman |
| 5.7 | Sleep with Me <sub>tt0111218</sub> | 1994 | 86 | Rory Kelly |
| 5.5 | Driver's Ed <sub>tt9308022</sub> | 2025 | 102 | Bobby Farrelly |
| 5.4 | Aloha <sub>tt1243974</sub> | 2015 | 105 | Cameron Crowe |

<a id="fantasy-and-myth"></a>

## 🧚 Fantasy and myth

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.1 | **Monty Python and the Holy Grail** <sub>tt0071853</sub> | 1975 | 91 | Terry Gilliam, Terry Jones |
| 8.1 | **Faust** <sub>tt0016847</sub> | 1926 | 107 | F.W. Murnau |
| 8.0 | **Pink Floyd: The Wall** <sub>tt0084503</sub> | 1982 | 95 | Alan Parker |
| 7.9 | Wings of Desire <sub>tt0093191</sub> | 1987 | 128 | Wim Wenders |
| 7.9 | Kwaidan <sub>tt0058279</sub> | 1964 | 183 | Ghost stories, incl. the Heike samurai tale |
| 7.8 | The Man from Earth <sub>tt0756683</sub> | 2007 | 87 | Richard Schenkman |
| 7.8 | The Fall <sub>tt0460791</sub> | 2006 | 117 | Tarsem Singh |
| 7.7 | Everything Everywhere All at Once <sub>tt6710474</sub> | 2022 | 139 | Daniel Kwan, Daniel Scheinert |
| 7.7 | The Holy Mountain <sub>tt0071615</sub> | 1973 | 114 | Alejandro Jodorowsky |
| 7.6 | O Lucky Man! <sub>tt0070464</sub> | 1973 | 178 | Lindsay Anderson |
| 7.6 | Pastoral: To Die in the Country <sub>tt0071406</sub> | 1974 | 104 | Shūji Terayama |
| 7.4 | The City of Lost Children <sub>tt0112682</sub> | 1995 | 112 | Marc Caro, Jean-Pierre Jeunet |
| 7.3 | The Secret Life of Walter Mitty <sub>tt0359950</sub> | 2013 | 114 | Ben Stiller |
| 7.2 | The Science of Sleep <sub>tt0354899</sub> | 2006 | 105 | Michel Gondry |
| 7.2 | 20,000 Leagues Under the Sea <sub>tt0046672</sub> | 1954 | 127 | Richard Fleischer |
| 7.2 | Russian Ark <sub>tt0318034</sub> | 2002 | 99 | Aleksandr Sokurov |
| 7.2 | The Blood of a Poet <sub>tt0021331</sub> | 1932 | 55 | Jean Cocteau |
| 7.2 | De vliegende Hollander <sub>tt0114864</sub> | 1995 | 140 | Jos Stelling · few votes |
| 7.1 | Nosferatu <sub>tt5040012</sub> | 2024 | 132 | Robert Eggers |
| 7.1 | The Adventures of Baron Munchausen <sub>tt0096764</sub> | 1988 | 126 | Terry Gilliam |
| 7.1 | On the Silver Globe <sub>tt0093593</sub> | 1988 | 166 | Andrzej Żuławski |
| 7.1 | Dante's Inferno <sub>tt0002130</sub> | 1911 | 71 | Francesco Bertolini, Adolfo Padovan, Giuseppe de Liguoro |
| 6.8 | A Series of Unfortunate Events <sub>tt0339291</sub> | 2004 | 108 | Brad Silberling |
| 6.8 | The Tree of Life <sub>tt0478304</sub> | 2011 | 139 | Terrence Malick |
| 6.7 | Mickey 17 <sub>tt12299608</sub> | 2025 | 137 | Bong Joon Ho |
| 6.7 | Cronos <sub>tt0104029</sub> | 1992 | 94 | Guillermo del Toro |
| 6.6 | Ring of the Nibelungs <sub>tt0387541</sub> | 2004 | 184 | Uli Edel |
| 6.4 | Tomorrowland <sub>tt1964418</sub> | 2015 | 130 | Brad Bird |
| 6.4 | The Prophecy <sub>tt0114194</sub> | 1995 | 98 | Gregory Widen |
| 6.4 | Errementari <sub>tt5592878</sub> | 2017 | 98 | Paul Urkijo Alijo |
| 6.2 | Dark Shadows <sub>tt1077368</sub> | 2012 | 113 | Tim Burton |
| 6.1 | Vampire's Kiss <sub>tt0098577</sub> | 1988 | 103 | Robert Bierman |
| 5.9 | The Brothers Grimm <sub>tt0355295</sub> | 2005 | 118 | Terry Gilliam |
| 5.5 | Begotten <sub>tt0101420</sub> | 1989 | 72 | E. Elias Merhige |
| 5.4 | Masters of the Universe <sub>tt0093507</sub> | 1987 | 106 | Gary Goddard |

<a id="animated-films-non-japanese"></a>

## 🎨 Animated films (non-Japanese)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.0 | **Song of the Sea (A)** <sub>tt1865505</sub> | 2014 | 93 | Tomm Moore |
| 8.0 | **Waltz with Bashir (A) (D)** <sub>tt1185616</sub> | 2008 | 90 | Ari Folman |
| 8.0 | **Rezo (A) (D)** <sub>tt7526492</sub> | 2018 | 62 | Animated documentary about Rezo Gabriadze · few votes |
| 7.9 | The Tragedy of Man (A) <sub>tt0176694</sub> | 2011 | 166 | Marcell Jankovics |
| 7.8 | Coraline (A) <sub>tt0327597</sub> | 2009 | 100 | Henry Selick |
| 7.8 | Isle of Dogs (A) <sub>tt5104604</sub> | 2018 | 101 | Wes Anderson |
| 7.8 | Flow (A) <sub>tt4772188</sub> | 2024 | 85 | Gints Zilbalodis |
| 7.8 | Tokyo Godfathers (A) <sub>tt0388473</sub> | 2003 | 92 | Satoshi Kon, Shōgo Furuya |
| 7.7 | Kubo and the Two Strings (A) <sub>tt4302938</sub> | 2016 | 101 | Samurai fantasy (Laika) |
| 7.7 | The Plague Dogs (A) <sub>tt0084509</sub> | 1982 | 103 | Martin Rosen |
| 7.6 | The Little Prince (A) <sub>tt1754656</sub> | 2015 | 108 | Mark Osborne |
| 7.6 | Waking Life (A) <sub>tt0243017</sub> | 2001 | 99 | Richard Linklater |
| 7.6 | Fantastic Planet (A) <sub>tt0070544</sub> | 1973 | 72 | René Laloux |
| 7.6 | Robot Dreams (A) <sub>tt13429870</sub> | 2023 | 103 | No dialogue |
| 7.5 | Watership Down (A) <sub>tt0078480</sub> | 1978 | 92 | Martin Rosen, John Hubley |
| 7.5 | The Red Turtle (A) <sub>tt3666024</sub> | 2016 | 80 | Michael Dudok de Wit |
| 7.5 | The Secret of Kells (A) <sub>tt0485601</sub> | 2009 | 75 | Tomm Moore, Nora Twomey |
| 7.5 | The Summit of the Gods (A) <sub>tt7014378</sub> | 2021 | 95 | Patrick Imbert |
| 7.4 | Entergalactic (A) <sub>tt10687116</sub> | 2022 | 93 | Fletcher Moules |
| 7.3 | Faust (A) <sub>tt0109781</sub> | 1994 | 97 | Jan Švankmajer |
| 7.3 | Heroic Times (A) <sub>tt0847478</sub> | 1983 | 84 | József Gémes · few votes |
| 7.2 | American Pop (A) <sub>tt0082009</sub> | 1981 | 96 | Ralph Bakshi |
| 7.2 | Birdboy: The Forgotten Children (A) <sub>tt5004766</sub> | 2015 | 76 | Pedro Rivero, Alberto Vázquez |
| 7.1 | Four Souls of Coyote (A) <sub>tt11736638</sub> | 2023 | 103 | Áron Gauder |
| 6.7 | MFKZ (A) <sub>tt4717402</sub> | 2017 | 94 | Shōjirō Nishimi, Guillaume Renard |
| 6.6 | The Polar Express (A) <sub>tt0338348</sub> | 2004 | 100 | Robert Zemeckis |
| 6.6 | Heavy Metal (A) <sub>tt0082509</sub> | 1981 | 86 | Gerald Potterton, John Bruno, John Halas, Julian Harris, Jimmy T. Murakami, Barrie Nelson, Paul Sabella, Jack Stokes, Pino Van Lamsweerde, Harold Whitaker |
| 6.6 | Everybody Rides the Carousel (A) <sub>tt0220450</sub> | 1976 | 72 | John Hubley · few votes |
| 6.5 | Fire and Ice (A) <sub>tt0085542</sub> | 1983 | 81 | Ralph Bakshi |
| 6.5 | Dante's Inferno: An Animated Epic (A) <sub>tt1401113</sub> | 2010 | 88 | Victor Cook, Mike Disa, Sangjin Kim, Seungkyu Lee, Shûkô Murase, Jong-Sik Nam, Yasuomi Umetsu |
| 6.3 | Beowulf (A) <sub>tt0442933</sub> | 2007 | 115 | Robert Zemeckis |
| 6.3 | Wizards (A) <sub>tt0076929</sub> | 1977 | 80 | Ralph Bakshi |
| 6.2 | The Lord of the Rings (A) <sub>tt0077869</sub> | 1978 | 132 | Ralph Bakshi |
| 6.2 | Metropia (A) <sub>tt0985058</sub> | 2009 | 86 | Tarik Saleh |

<a id="anime-films"></a>

## 🇯🇵 Anime films

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 9.1 | **Ramayana: The Legend of Prince Rama (A)** <sub>tt0259534</sub> | 1993 | 135 | Indo-Japanese co-production |
| 8.5 | **Grave of the Fireflies (A)** <sub>tt0095327</sub> | 1988 | 88 | Isao Takahata |
| 8.0 | **Castle in the Sky (A)** <sub>tt0092067</sub> | 1986 | 124 | Hayao Miyazaki |
| 8.0 | **Nausicaä of the Valley of the Wind (A)** <sub>tt0087544</sub> | 1984 | 117 | Hayao Miyazaki, the film before Ghibli |
| 8.0 | **The Tale of The Princess Kaguya (A)** <sub>tt2576852</sub> | 2013 | 137 | Isao Takahata |
| 8.0 | **Barefoot Gen (A)** <sub>tt0085218</sub> | 1983 | 83 | Hiroshima |
| 7.8 | The Wind Rises (A) <sub>tt2013293</sub> | 2013 | 126 | Hayao Miyazaki |
| 7.8 | Cowboy Bebop: The Movie (A) <sub>tt0275277</sub> | 2001 | 115 | Space-western noir (Shin'ichirō Watanabe) |
| 7.8 | Interstella 5555 (A) <sub>tt0368667</sub> | 2003 | 68 | Daisuke Nishio, Hirotoshi Rissen, Kazuhisa Takenouchi |
| 7.7 | Paprika (A) <sub>tt0851578</sub> | 2006 | 90 | Satoshi Kon |
| 7.6 | Ponyo (A) <sub>tt0876563</sub> | 2008 | 101 | Hayao Miyazaki |
| 7.5 | Memories (A) <sub>tt0113799</sub> | 1995 | 113 | Katsuhiro Ōtomo, Kōji Morimoto, Tensai Okamura |
| 7.5 | Redline (A) <sub>tt1483797</sub> | 2009 | 102 | Takeshi Koike |
| 7.4 | Angel's Egg (A) <sub>tt0208502</sub> | 1985 | 71 | Mamoru Oshii |
| 7.3 | Jin-Roh: The Wolf Brigade (A) <sub>tt0193253</sub> | 1999 | 102 | Hiroyuki Okiura |
| 7.3 | Belladonna of Sadness (A) <sub>tt0071203</sub> | 1973 | 86 | Psychedelic 1973 art anime (adult themes) |
| 7.3 | Kizumonogatari Part 1: Tekketsu (A) <sub>tt3138698</sub> | 2016 | 64 | Tatsuya Oishi, Akiyuki Shinbō |
| 7.2 | Metropolis (A) <sub>tt0293416</sub> | 2001 | 108 | Rintarō |
| 7.1 | The Cat Returns (A) <sub>tt0347618</sub> | 2002 | 75 | Hiroyuki Morita |
| 7.0 | Patlabor: The Movie (A) <sub>tt0100339</sub> | 1989 | 100 | Mamoru Oshii |
| 7.0 | Neo Tokyo (A) <sub>tt0185481</sub> | 1987 | 50 | Yoshiaki Kawajiri, Rintarō, Katsuhiro Ōtomo |
| 7.0 | Genius Party Beyond (A) <sub>tt1305678</sub> | 2008 | 85 | Mahiro Maeda, Masahiro Maeda, Kōji Morimoto, Kazuto Nakazawa, Tatsuyuki Tanaka, Shin'ya Ôhira |
| 6.8 | The Girl from the Other Side (A) <sub>tt14228078</sub> | 2022 | 70 | Yûtarô Kubo |
| 6.6 | The Laws of the Sun (A) <sub>tt5183240</sub> | 2000 | 104 | Made by a religious movement (Happy Science) · few votes |
| 6.3 | Demon City Shinjuku (A) <sub>tt0094995</sub> | 1988 | 82 | Yoshiaki Kawajiri |

<a id="documentaries"></a>

## 📚 Documentaries

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.2 | **Searching for Sugar Man (D)** <sub>tt2125608</sub> | 2012 | 86 | Malik Bendjelloul |
| 8.2 | **Koyaanisqatsi (D)** <sub>tt0085809</sub> | 1982 | 86 | Godfrey Reggio |
| 8.0 | **Waltz with Bashir (A) (D)** <sub>tt1185616</sub> | 2008 | 90 | Ari Folman |
| 8.0 | **Citizenfour (D)** <sub>tt4044364</sub> | 2014 | 114 | Laura Poitras |
| 8.0 | **The Internet's Own Boy (Aaron Swartz) (D)** <sub>tt3268458</sub> | 2014 | 105 | Brian Knappenberger |
| 8.0 | **Rezo (A) (D)** <sub>tt7526492</sub> | 2018 | 62 | Animated documentary about Rezo Gabriadze · few votes |
| 7.9 | Lessons of Darkness (D) <sub>tt0104706</sub> | 1992 | 54 | Werner Herzog |
| 7.8 | Sigur Rós: Inni (D) <sub>tt2011232</sub> | 2011 | 74 | Vincent Morisset · few votes |
| 7.5 | Kumaré (D) <sub>tt1865425</sub> | 2011 | 84 | Fake guru experiment, funny and moving |
| 7.4 | Becoming Led Zeppelin (D) <sub>tt10365912</sub> | 2025 | 122 | Bernard MacMahon |
| 6.9 | Tonite Let's All Make Love in London (D) <sub>tt0062379</sub> | 1967 | 70 | Peter Whitehead · few votes |
| 6.2 | One + One (D) <sub>tt0063665</sub> | 1968 | 115 | Jean-Luc Godard |
| 4.6 | Alien Gods (D) <sub>tt11672632</sub> | 2019 | 70 | Ancient-aliens documentary · few votes |

---

<a id="part-5-comedy-movies-full-length"></a>

# 😂 Part 5: Comedy movies (full length)

[↑ Back to contents](#contents)

Short comedy series are in Part 2.

<a id="featured-kumar-2011"></a>

## 🌟 Featured: Kumaré (2011)

| Rating | Min | Type |
|---|---|---|
| 7.5 | 84 | Documentary / social experiment |

Vikram Gandhi, a New Jersey filmmaker, grows a beard, puts on a fake accent and poses as an Indian guru. He builds a real following in Arizona. Then he has to reveal the truth to his disciples. It's funny and surprisingly moving, and at 84 minutes it's close to your one-hour limit.

<a id="classic-and-cult-comedies"></a>

## 🏆 Classic and cult comedies

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.1 | **Monty Python and the Holy Grail** <sub>tt0071853</sub> | 1975 | 91 | Terry Gilliam, Terry Jones |
| 8.0 | **Roman Holiday** <sub>tt0046250</sub> | 1953 | 118 | William Wyler |
| 8.0 | **La Dolce Vita** <sub>tt0053779</sub> | 1960 | 174 | Federico Fellini |
| 7.9 | This Is Spinal Tap <sub>tt0088258</sub> | 1984 | 82 | Rock mockumentary (Rob Reiner) |
| 7.8 | The Breakfast Club <sub>tt0088847</sub> | 1985 | 97 | John Hughes |
| 7.8 | The Artist <sub>tt1655442</sub> | 2011 | 100 | Michel Hazanavicius |
| 7.7 | Airplane! <sub>tt0080339</sub> | 1980 | 88 | Jim Abrahams, David Zucker, Jerry Zucker |
| 7.6 | Short Cuts <sub>tt0108122</sub> | 1993 | 188 | Robert Altman |
| 7.6 | O Lucky Man! <sub>tt0070464</sub> | 1973 | 178 | Lindsay Anderson |
| 7.1 | Dakarguli samotkhe (Lost Paradise) <sub>tt0261634</sub> | 1937 | 85 | Davit Rondeli · few votes |
| 6.8 | Stripes <sub>tt0083131</sub> | 1981 | 106 | Ivan Reitman |
| 6.5 | ¡Three Amigos! <sub>tt0092086</sub> | 1986 | 104 | John Landis |

<a id="satire-and-parody"></a>

## 🗞 Satire and parody

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.0 | **Network** <sub>tt0074958</sub> | 1976 | 121 | TV news satire |
| 7.9 | This Is Spinal Tap <sub>tt0088258</sub> | 1984 | 82 | Rock mockumentary (Rob Reiner) |
| 7.8 | The King of Comedy <sub>tt0085794</sub> | 1982 | 109 | Celebrity obsession |
| 7.5 | Kumaré (D) <sub>tt1865425</sub> | 2011 | 84 | Fake guru experiment, funny and moving |
| 7.4 | Black Dynamite <sub>tt1190536</sub> | 2009 | 84 | Blaxploitation parody |
| 7.3 | The Rutles: All You Need Is Cash <sub>tt0077147</sub> | 1978 | 76 | Beatles mockumentary (Eric Idle) |
| 7.2 | Triangle of Sadness <sub>tt7322224</sub> | 2022 | 147 | The super-rich |
| 7.2 | Vice <sub>tt6266538</sub> | 2018 | 132 | Dick Cheney |
| 7.1 | Wag the Dog <sub>tt0120885</sub> | 1997 | 97 | Political spin |
| 6.7 | Bardo <sub>tt14176542</sub> | 2022 | 159 | Alejandro G. Iñárritu |
| 6.6 | Eddington <sub>tt31176520</sub> | 2025 | 148 | Ari Aster |
| 6.3 | CB4 <sub>tt0106500</sub> | 1993 | 89 | Hip-hop parody (Chris Rock) |
| 6.2 | The Onion Movie <sub>tt0392878</sub> | 2008 | 86 | Tom Kuntz, Mike Maguire |
| 5.7 | MacGruber <sub>tt1470023</sub> | 2010 | 90 | MacGyver parody |

<a id="absurd-surreal-and-quirky"></a>

## 🌀 Absurd, surreal and quirky

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 7.7 | Everything Everywhere All at Once <sub>tt6710474</sub> | 2022 | 139 | Daniel Kwan, Daniel Scheinert |
| 7.3 | Rosencrantz & Guildenstern Are Dead <sub>tt0100519</sub> | 1990 | 117 | Tom Stoppard |
| 7.3 | Faust (A) <sub>tt0109781</sub> | 1994 | 97 | Jan Švankmajer |
| 7.2 | The Darjeeling Limited <sub>tt0838221</sub> | 2007 | 91 | Wes Anderson |
| 7.2 | The Science of Sleep <sub>tt0354899</sub> | 2006 | 105 | Michel Gondry |
| 7.2 | Samurai Fiction <sub>tt0170544</sub> | 1998 | 111 | Stylish samurai comedy |
| 7.2 | De vliegende Hollander <sub>tt0114864</sub> | 1995 | 140 | Jos Stelling · few votes |
| 7.1 | The Adventures of Baron Munchausen <sub>tt0096764</sub> | 1988 | 126 | Terry Gilliam |
| 6.9 | Bottle Rocket <sub>tt0115734</sub> | 1996 | 91 | Wes Anderson |
| 6.9 | Frank <sub>tt1605717</sub> | 2014 | 95 | Lenny Abrahamson |
| 6.9 | Alphaville <sub>tt0058898</sub> | 1965 | 99 | Jean-Luc Godard |
| 6.8 | Slaughterhouse-Five <sub>tt0069280</sub> | 1972 | 104 | George Roy Hill |
| 6.7 | Mickey 17 <sub>tt12299608</sub> | 2025 | 137 | Bong Joon Ho |
| 6.5 | Where the Buffalo Roam <sub>tt0081748</sub> | 1980 | 99 | Art Linson |
| 6.1 | Vampire's Kiss <sub>tt0098577</sub> | 1988 | 103 | Robert Bierman |
| 5.9 | The Brothers Grimm <sub>tt0355295</sub> | 2005 | 118 | Terry Gilliam |
| 5.9 | The Fourth Dimension <sub>tt2006791</sub> | 2012 | 105 | Aleksey Fedorchenko, Harmony Korine, Jan Kwiecinski · few votes |
| 4.9 | Space Station 76 <sub>tt2369317</sub> | 2014 | 93 | Jack Plotnick |

<a id="dark-and-crime-comedies"></a>

## 🔪 Dark and crime comedies

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 7.9 | Do the Right Thing <sub>tt0097216</sub> | 1989 | 120 | Spike Lee |
| 7.2 | Go <sub>tt0139239</sub> | 1999 | 102 | Doug Liman |
| 7.1 | Glass Onion <sub>tt11564570</sub> | 2022 | 139 | Rian Johnson |
| 6.9 | Carnal Knowledge <sub>tt0066892</sub> | 1971 | 98 | Mike Nichols |
| 6.8 | To Die For <sub>tt0114681</sub> | 1995 | 106 | Gus Van Sant |
| 6.7 | Bon Cop Bad Cop <sub>tt0479647</sub> | 2006 | 117 | Erik Canuel |
| 6.4 | Jamón Jamón <sub>tt0104545</sub> | 1992 | 95 | Bigas Luna |
| 6.4 | The Death of Dick Long <sub>tt9356952</sub> | 2019 | 100 | Daniel Scheinert |
| 6.2 | Dark Shadows <sub>tt1077368</sub> | 2012 | 113 | Tim Burton |
| 6.1 | Burke and Hare <sub>tt1320239</sub> | 2010 | 91 | John Landis |

<a id="feel-good-and-light"></a>

## ☀️ Feel-good and light

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 7.3 | The Secret Life of Walter Mitty <sub>tt0359950</sub> | 2013 | 114 | Ben Stiller |
| 7.1 | Shakespeare in Love <sub>tt0138097</sub> | 1998 | 123 | John Madden |
| 7.0 | That Thing You Do! <sub>tt0117887</sub> | 1996 | 108 | Tom Hanks |
| 6.8 | A Series of Unfortunate Events <sub>tt0339291</sub> | 2004 | 108 | Brad Silberling |
| 6.3 | Vacation Friends <sub>tt3626476</sub> | 2021 | 103 | Clay Tarver |
| 6.2 | This Is 40 <sub>tt1758830</sub> | 2012 | 134 | Judd Apatow |
| 6.2 | A Night at the Roxbury <sub>tt0120770</sub> | 1998 | 82 | John Fortenberry |
| 6.2 | Fools Rush In <sub>tt0119141</sub> | 1997 | 109 | Andy Tennant |
| 6.1 | Love Lasts Three Years <sub>tt1638328</sub> | 2011 | 98 | Frédéric Beigbeder |
| 5.9 | Rock of Ages <sub>tt1336608</sub> | 2012 | 123 | Adam Shankman |
| 5.7 | Sleep with Me <sub>tt0111218</sub> | 1994 | 86 | Rory Kelly |
| 5.5 | Driver's Ed <sub>tt9308022</sub> | 2025 | 102 | Bobby Farrelly |
| 5.4 | Aloha <sub>tt1243974</sub> | 2015 | 105 | Cameron Crowe |
| 5.4 | Rolling Loud <sub>tt33184695</sub> | 2026 | 95 | Jeremy Garelick · few votes |

<a id="animated-comedies"></a>

## 🎨 Animated comedies

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 7.8 | Isle of Dogs (A) <sub>tt5104604</sub> | 2018 | 101 | Wes Anderson |
| 7.6 | Ponyo (A) <sub>tt0876563</sub> | 2008 | 101 | Hayao Miyazaki |
| 7.6 | The Little Prince (A) <sub>tt1754656</sub> | 2015 | 108 | Mark Osborne |
| 7.6 | Robot Dreams (A) <sub>tt13429870</sub> | 2023 | 103 | No dialogue |
| 7.4 | Entergalactic (A) <sub>tt10687116</sub> | 2022 | 93 | Fletcher Moules |
| 7.1 | The Cat Returns (A) <sub>tt0347618</sub> | 2002 | 75 | Hiroyuki Morita |
| 6.7 | MFKZ (A) <sub>tt4717402</sub> | 2017 | 94 | Shōjirō Nishimi, Guillaume Renard |

<a id="more-comedies"></a>

## ➕ More comedies

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.0 | **Rezo (A) (D)** <sub>tt7526492</sub> | 2018 | 62 | Animated documentary about Rezo Gabriadze · few votes |
| 7.8 | Tokyo Godfathers (A) <sub>tt0388473</sub> | 2003 | 92 | Satoshi Kon, Shōgo Furuya |
| 7.6 | Once Upon a Time There Was a Singing Blackbird <sub>tt0151035</sub> | 1970 | 85 | Otar Iosseliani |
| 7.3 | Kizumonogatari Part 1: Tekketsu (A) <sub>tt3138698</sub> | 2016 | 64 | Tatsuya Oishi, Akiyuki Shinbō |

<a id="comedy-picks-by-mood"></a>

## 🎯 Comedy picks by mood

- **You want to laugh out loud:** Airplane! (7.7, 88), Monty Python and the Holy Grail (8.1, 91) or This Is Spinal Tap (7.9, 82).
- **You want something clever:** Kumaré (D) (7.5, 84), Wag the Dog (7.1, 97) or The King of Comedy (7.8, 109).
- **You want a parody:** Black Dynamite (7.4, 84), The Rutles: All You Need Is Cash (7.3, 76) or CB4 (6.3, 89).
- **You want something warm:** Roman Holiday (8.0, 118), Robot Dreams (A) (7.6, 103) or The Secret Life of Walter Mitty (7.3, 114).
- **You have only an hour:** Staged (S) (8.5, 22/ep) or The Studio (S) (8.0, 30/ep). Two episodes fit.

---

<a id="part-6-by-country-and-style"></a>

# 🌍 Part 6: By country and style

[↑ Back to contents](#contents)

<a id="georgian-films"></a>

## 🇬🇪 Georgian films

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.7 | **8 Minutes** <sub>tt7016518</sub> | 2017 | 13 | Giorgi Gogichaishvili · few votes |
| 8.6 | **Tetri bairagebi (White Flags)** <sub>tt0848477</sub> | 1990 | 168 | Giga Lortkipanidze · few votes |
| 8.0 | **Rezo (A) (D)** <sub>tt7526492</sub> | 2018 | 62 | Animated documentary about Rezo Gabriadze · few votes |
| 8.0 | **Alaverdoba** <sub>tt0174452</sub> | 1962 | 50 | Giorgi Shengelaia · few votes |
| 8.0 | **Mediator** <sub>tt1191128</sub> | 2008 | 92 | Dito Tsintsadze · few votes |
| 7.9 | Didi mtsvane veli (The Great Green Valley) <sub>tt0274462</sub> | 1967 | 85 | Merab Kokochashvili · few votes |
| 7.8 | Maradisobis kanoni (The Law of Eternity) <sub>tt0284293</sub> | 1982 | 90 | Based on Nodar Dumbadze · few votes |
| 7.6 | Falling Leaves (Giorgobistve) <sub>tt0171343</sub> | 1966 | 91 | Otar Iosseliani's debut feature |
| 7.2 | Pastorale (Pastorali) <sub>tt0124046</sub> | 1975 | 95 | Otar Iosseliani · few votes |
| 7.1 | Dakarguli samotkhe (Lost Paradise) <sub>tt0261634</sub> | 1937 | 85 | Davit Rondeli · few votes |
| 6.8 | Martokhela monadire (The Lonely Hunter) <sub>tt0098013</sub> | 1989 | 145 | Keti Dolidze · few votes |

**Related:** The Color of Pomegranates (7.5, 79 min): Armenian film by Tbilisi-born Sergei Parajanov

**Under an hour:** 8 Minutes, Alaverdoba and Rezo.

<a id="japanese-films-live-action"></a>

## 🇯🇵 Japanese films: live action

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.5 | **The Human Condition I** <sub>tt0053114</sub> | 1959 | 208 | Part 1 of Kobayashi's 9-hour war trilogy |
| 8.3 | **Ikiru** <sub>tt0044741</sub> | 1952 | 143 | Akira Kurosawa |
| 7.9 | Kagemusha <sub>tt0080979</sub> | 1980 | 162 | Akira Kurosawa |
| 7.9 | Kwaidan <sub>tt0058279</sub> | 1964 | 183 | Ghost stories, incl. the Heike samurai tale |
| 7.9 | The Bad Sleep Well <sub>tt0054460</sub> | 1960 | 151 | Akira Kurosawa |
| 7.8 | The Ballad of Narayama <sub>tt0084390</sub> | 1983 | 130 | Shōhei Imamura (Palme d'Or) |
| 7.6 | Lone Wolf and Cub: Sword of Vengeance <sub>tt0068815</sub> | 1972 | 84 | Classic chanbara, spaghetti-western feel |
| 7.6 | Pastoral: To Die in the Country <sub>tt0071406</sub> | 1974 | 104 | Shūji Terayama |
| 7.5 | Battle Royale <sub>tt0266308</sub> | 2000 | 114 | Kinji Fukasaku |
| 7.3 | A Page of Madness <sub>tt0017048</sub> | 1926 | 70 | Teinosuke Kinugasa |
| 7.2 | Samurai Fiction <sub>tt0170544</sub> | 1998 | 111 | Stylish samurai comedy |
| 6.9 | Tetsuo: The Iron Man <sub>tt0096251</sub> | 1989 | 67 | Shin'ya Tsukamoto |
| 6.6 | In the Realm of the Senses <sub>tt0074102</sub> | 1976 | 109 | Nagisa Ōshima |

<a id="about-japan-made-elsewhere"></a>

## 🇯🇵 About Japan, made elsewhere

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 7.9 | Mishima: A Life in Four Chapters <sub>tt0089603</sub> | 1985 | 120 | The writer and the samurai ideal |
| 7.8 | Isle of Dogs (A) <sub>tt5104604</sub> | 2018 | 101 | Wes Anderson |
| 7.8 | Hiroshima Mon Amour <sub>tt0052893</sub> | 1959 | 90 | Alain Resnais |
| 7.7 | Kubo and the Two Strings (A) <sub>tt4302938</sub> | 2016 | 101 | Samurai fantasy (Laika) |
| 5.2 | Shutter <sub>tt0482599</sub> | 2008 | 85 | Masayuki Ochiai |

Japanese anime films are in **🇯🇵 Anime films** (Part 4), and anime series in **🇯🇵 Anime only** (Part 2).

<a id="samurai"></a>

## ⚔️ Samurai

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.6 | **Rurouni Kenshin: Trust & Betrayal (S) (A)** <sub>tt0203082</sub> | 1999 | 30/ep | 4 OVAs, finishable |
| 8.5 | **Rurouni Kenshin (S) (A)** <sub>tt0182629</sub> | 1996 | 24/ep | Animation, Action, Adventure |
| 7.9 | Kagemusha <sub>tt0080979</sub> | 1980 | 162 | Akira Kurosawa |
| 7.9 | Kwaidan <sub>tt0058279</sub> | 1964 | 183 | Ghost stories, incl. the Heike samurai tale |
| 7.9 | Mishima: A Life in Four Chapters <sub>tt0089603</sub> | 1985 | 120 | The writer and the samurai ideal |
| 7.7 | Kubo and the Two Strings (A) <sub>tt4302938</sub> | 2016 | 101 | Samurai fantasy (Laika) |
| 7.6 | Lone Wolf and Cub: Sword of Vengeance <sub>tt0068815</sub> | 1972 | 84 | Classic chanbara, spaghetti-western feel |
| 7.6 | Shigurui: Death Frenzy (S) (A) <sub>tt1233119</sub> | 2007 | 24/ep | Brutal and realistic |
| 7.4 | Age of Samurai: Battle for Japan (S) (D) <sub>tt10551256</sub> | 2021 | 44/ep | Docudrama, the history behind it all |
| 7.2 | Samurai Fiction <sub>tt0170544</sub> | 1998 | 111 | Stylish samurai comedy |
| 7.0 | Ninja Kamui (S) (A) <sub>tt28480255</sub> | 2024 | 23/ep | Modern-day ninja |

<a id="westerns"></a>

## 🤠 Westerns

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.6 | **Yellowstone (S)** <sub>tt4236770</sub> | 2018 | 60/ep | Modern ranch western |
| 8.2 | **Trigun (S) (A)** <sub>tt0251439</sub> | 1998 | 24/ep | Space western |
| 8.0 | **Butch Cassidy and the Sundance Kid** <sub>tt0064115</sub> | 1969 | 110 | George Roy Hill |
| 8.0 | **Into the West (S)** <sub>tt0409572</sub> | 2005 | 92/ep | Spielberg-produced frontier saga |
| 7.7 | The Gunfighter <sub>tt0042531</sub> | 1950 | 85 | Gregory Peck classic |
| 7.6 | Lone Wolf and Cub: Sword of Vengeance <sub>tt0068815</sub> | 1972 | 84 | Classic chanbara, spaghetti-western feel |
| 7.5 | Killers of the Flower Moon <sub>tt5537002</sub> | 2023 | 206 | Martin Scorsese |
| 7.2 | El Topo <sub>tt0067866</sub> | 1970 | 125 | Jodorowsky's surreal 'acid western' |
| 7.1 | Frontier (S) <sub>tt4686698</sub> | 2016 | 60/ep | Adventure, Drama, History |
| 6.8 | El Mariachi <sub>tt0104815</sub> | 1992 | 81 | Neo-western action |
| 6.6 | Eddington <sub>tt31176520</sub> | 2025 | 148 | Ari Aster |
| 6.5 | ¡Three Amigos! <sub>tt0092086</sub> | 1986 | 104 | John Landis |
| 6.3 | Once Upon a Time in Mexico <sub>tt0285823</sub> | 2003 | 102 | Neo-western action |

<a id="european-cinema"></a>

## 🇪🇺 European cinema

<a id="french"></a>

### 🇫🇷 French

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.2 | **La Jetée** <sub>tt0056119</sub> | 1962 | 28 | Chris Marker |
| 8.0 | **The 400 Blows** <sub>tt0053198</sub> | 1959 | 99 | François Truffaut |
| 7.8 | The Artist <sub>tt1655442</sub> | 2011 | 100 | Michel Hazanavicius |
| 7.8 | Hiroshima Mon Amour <sub>tt0052893</sub> | 1959 | 90 | Alain Resnais |
| 7.7 | Diary of a Country Priest <sub>tt0042619</sub> | 1951 | 95 | Robert Bresson |
| 7.6 | The Little Prince (A) <sub>tt1754656</sub> | 2015 | 108 | Mark Osborne |
| 7.6 | The Count of Monte Cristo <sub>tt26446278</sub> | 2024 | 178 | Alexandre de La Patellière, Matthieu Delaporte |
| 7.6 | Fantastic Planet (A) <sub>tt0070544</sub> | 1973 | 72 | René Laloux |
| 7.6 | The Trial <sub>tt0057427</sub> | 1962 | 119 | Orson Welles |
| 7.5 | The Red Turtle (A) <sub>tt3666024</sub> | 2016 | 80 | Michael Dudok de Wit |
| 7.5 | The Summit of the Gods (A) <sub>tt7014378</sub> | 2021 | 95 | Patrick Imbert |
| 7.4 | The City of Lost Children <sub>tt0112682</sub> | 1995 | 112 | Marc Caro, Jean-Pierre Jeunet |
| 7.4 | Pierrot le fou <sub>tt0059592</sub> | 1965 | 110 | Jean-Luc Godard |
| 7.4 | Contempt <sub>tt0057345</sub> | 1963 | 102 | Jean-Luc Godard |
| 7.3 | Irreversible <sub>tt0290673</sub> | 2002 | 97 | Gaspar Noé |
| 7.2 | The Science of Sleep <sub>tt0354899</sub> | 2006 | 105 | Michel Gondry |
| 7.2 | The Blood of a Poet <sub>tt0021331</sub> | 1932 | 55 | Jean Cocteau |
| 6.9 | Alphaville <sub>tt0058898</sub> | 1965 | 99 | Jean-Luc Godard |
| 6.7 | MFKZ (A) <sub>tt4717402</sub> | 2017 | 94 | Shōjirō Nishimi, Guillaume Renard |
| 6.4 | More <sub>tt0064694</sub> | 1969 | 112 | Barbet Schroeder |
| 6.1 | Love Lasts Three Years <sub>tt1638328</sub> | 2011 | 98 | Frédéric Beigbeder |
| 5.7 | High Life <sub>tt4827558</sub> | 2018 | 113 | Claire Denis |

<a id="italian"></a>

### 🇮🇹 Italian

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.5 | **Cinema Paradiso** <sub>tt0095765</sub> | 1988 | 174 | Giuseppe Tornatore |
| 8.0 | **8½** <sub>tt0056801</sub> | 1963 | 138 | Federico Fellini |
| 8.0 | **La Dolce Vita** <sub>tt0053779</sub> | 1960 | 174 | Federico Fellini |
| 8.0 | **La Strada** <sub>tt0047528</sub> | 1954 | 108 | Federico Fellini |
| 7.4 | Blow-Up <sub>tt0060176</sub> | 1966 | 111 | Michelangelo Antonioni |
| 7.1 | Dante's Inferno <sub>tt0002130</sub> | 1911 | 71 | Francesco Bertolini, Adolfo Padovan, Giuseppe de Liguoro |

<a id="scandinavian"></a>

### 🇸🇪🇩🇰 Scandinavian

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.1 | **Wild Strawberries** <sub>tt0050986</sub> | 1957 | 92 | Ingmar Bergman |
| 8.1 | **Fanny and Alexander** <sub>tt0083922</sub> | 1982 | 188 | Ingmar Bergman |
| 8.1 | **Autumn Sonata** <sub>tt0077711</sub> | 1978 | 99 | Ingmar Bergman |
| 8.0 | **Dogville** <sub>tt0276919</sub> | 2003 | 171 | Lars von Trier |
| 8.0 | **Persona** <sub>tt0060827</sub> | 1966 | 83 | Ingmar Bergman |
| 7.9 | Cries & Whispers <sub>tt0069467</sub> | 1972 | 92 | Ingmar Bergman |
| 7.8 | The Sacrifice <sub>tt0091670</sub> | 1986 | 149 | Andrei Tarkovsky |
| 7.2 | Triangle of Sadness <sub>tt7322224</sub> | 2022 | 147 | The super-rich |
| 7.1 | Melancholia <sub>tt1527186</sub> | 2011 | 135 | Lars von Trier |
| 6.5 | Sex, Drugs & Taxation <sub>tt2191400</sub> | 2013 | 110 | Christoffer Boe |
| 6.3 | Peace on Earth <sub>tt0008416</sub> | 1917 | 82 | Holger-Madsen · few votes |
| 6.2 | Metropia (A) <sub>tt0985058</sub> | 2009 | 86 | Tarik Saleh |

<a id="german"></a>

### 🇩🇪 German

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.4 | **The Lives of Others** <sub>tt0405094</sub> | 2006 | 137 | Florian Henckel von Donnersmarck |
| 8.4 | **Babylon Berlin (S)** <sub>tt4378376</sub> | 2017 | 45/ep | Crime, Drama, History |
| 8.2 | **Metropolis** <sub>tt0017136</sub> | 1927 | 150 | Fritz Lang |
| 8.1 | **Faust** <sub>tt0016847</sub> | 1926 | 107 | F.W. Murnau |
| 7.9 | Wings of Desire <sub>tt0093191</sub> | 1987 | 128 | Wim Wenders |
| 7.9 | Lessons of Darkness (D) <sub>tt0104706</sub> | 1992 | 54 | Werner Herzog |
| 7.8 | All Quiet on the Western Front <sub>tt1016150</sub> | 2022 | 148 | Edward Berger |
| 6.6 | Ring of the Nibelungs <sub>tt0387541</sub> | 2004 | 184 | Uli Edel |

<a id="soviet-and-russian"></a>

### 🇷🇺 Soviet and Russian

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.3 | **War and Peace** <sub>tt0063794</sub> | 1965 | 373 | Sergey Bondarchuk |
| 8.0 | **Stalker** <sub>tt0079944</sub> | 1979 | 162 | Andrei Tarkovsky |
| 7.9 | Solaris <sub>tt0069293</sub> | 1972 | 167 | Andrei Tarkovsky |
| 7.9 | The Mirror <sub>tt0072443</sub> | 1975 | 107 | Andrei Tarkovsky |
| 7.7 | Crime and Punishment <sub>tt0064839</sub> | 1970 | 221 | Lev Kulidzhanov |
| 7.5 | The Color of Pomegranates <sub>tt0063555</sub> | 1969 | 79 | Armenian film by Tbilisi-born Sergei Parajanov |
| 7.5 | There Will Come Soft Rains (A) <sub>tt0982856</sub> | 1984 | 10 | Nazim Tulyahodzhayev |
| 7.2 | Russian Ark <sub>tt0318034</sub> | 2002 | 99 | Aleksandr Sokurov |

<a id="spanish"></a>

### 🇪🇸 Spanish

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 7.9 | Talk to Her <sub>tt0287467</sub> | 2002 | 112 | Pedro Almodóvar |
| 7.6 | Robot Dreams (A) <sub>tt13429870</sub> | 2023 | 103 | No dialogue |
| 7.3 | The Devil's Backbone <sub>tt0256009</sub> | 2001 | 106 | Guillermo del Toro |
| 7.2 | Birdboy: The Forgotten Children (A) <sub>tt5004766</sub> | 2015 | 76 | Pedro Rivero, Alberto Vázquez |
| 6.4 | Jamón Jamón <sub>tt0104545</sub> | 1992 | 95 | Bigas Luna |
| 6.4 | Errementari <sub>tt5592878</sub> | 2017 | 98 | Paul Urkijo Alijo |
| 4.9 | The Platform 2 <sub>tt27729779</sub> | 2024 | 99 | Galder Gaztelu-Urrutia |

<a id="central-eastern-and-other-europe"></a>

### 🇪🇺 Central, Eastern and other Europe

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.0 | **Song of the Sea (A)** <sub>tt1865505</sub> | 2014 | 93 | Tomm Moore |
| 7.9 | The Tragedy of Man (A) <sub>tt0176694</sub> | 2011 | 166 | Marcell Jankovics |
| 7.8 | Flow (A) <sub>tt4772188</sub> | 2024 | 85 | Gints Zilbalodis |
| 7.7 | Black Book <sub>tt0389557</sub> | 2006 | 145 | Paul Verhoeven |
| 7.5 | The Secret of Kells (A) <sub>tt0485601</sub> | 2009 | 75 | Tomm Moore, Nora Twomey |
| 7.5 | Bartakiáda (A) <sub>tt0266305</sub> | 1985 | 9 | Oldrich Haberle · few votes |
| 7.3 | Faust (A) <sub>tt0109781</sub> | 1994 | 97 | Jan Švankmajer |
| 7.3 | Heroic Times (A) <sub>tt0847478</sub> | 1983 | 84 | József Gémes · few votes |
| 7.2 | De vliegende Hollander <sub>tt0114864</sub> | 1995 | 140 | Jos Stelling · few votes |
| 7.2 | Estória do Gato e da Lua (A) <sub>tt0109748</sub> | 1996 | 6 | Pedro Serrazina · few votes |
| 7.2 | The Crabs (A) <sub>tt1945126</sub> | 1976 | 12 | Václav Mergl · few votes |
| 7.1 | On the Silver Globe <sub>tt0093593</sub> | 1988 | 166 | Andrzej Żuławski |
| 7.1 | Four Souls of Coyote (A) <sub>tt11736638</sub> | 2023 | 103 | Áron Gauder |
| 6.8 | Sammas (A) <sub>tt1075394</sub> | 1989 | 10 | Heiki Ernits · few votes |
| 6.0 | Vesper <sub>tt20225374</sub> | 2022 | 114 | Kristina Buozyte, Bruno Samper |
| 4.8 | A Serbian Film <sub>tt1273235</sub> | 2010 | 104 | Srdjan Spasojevic |

<a id="silent-and-early-classics-before-1960"></a>

## 🎞 Silent and early classics (before 1960)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.5 | **The Human Condition I** <sub>tt0053114</sub> | 1959 | 208 | Part 1 of Kobayashi's 9-hour war trilogy |
| 8.4 | **Paths of Glory** <sub>tt0050825</sub> | 1957 | 88 | Stanley Kubrick |
| 8.3 | **Ikiru** <sub>tt0044741</sub> | 1952 | 143 | Akira Kurosawa |
| 8.2 | **Vertigo** <sub>tt0052357</sub> | 1958 | 128 | Alfred Hitchcock |
| 8.2 | **Metropolis** <sub>tt0017136</sub> | 1927 | 150 | Fritz Lang |
| 8.1 | **Ben-Hur** <sub>tt0052618</sub> | 1959 | 212 | William Wyler |
| 8.1 | **Wild Strawberries** <sub>tt0050986</sub> | 1957 | 92 | Ingmar Bergman |
| 8.1 | **Faust** <sub>tt0016847</sub> | 1926 | 107 | F.W. Murnau |
| 8.0 | **Roman Holiday** <sub>tt0046250</sub> | 1953 | 118 | William Wyler |
| 8.0 | **The 400 Blows** <sub>tt0053198</sub> | 1959 | 99 | François Truffaut |
| 8.0 | **La Strada** <sub>tt0047528</sub> | 1954 | 108 | Federico Fellini |
| 7.9 | Notorious <sub>tt0038787</sub> | 1946 | 102 | Alfred Hitchcock |
| 7.8 | Hiroshima Mon Amour <sub>tt0052893</sub> | 1959 | 90 | Alain Resnais |
| 7.7 | Twelve O'Clock High <sub>tt0041996</sub> | 1949 | 132 | Henry King |
| 7.7 | The Gunfighter <sub>tt0042531</sub> | 1950 | 85 | Gregory Peck classic |
| 7.7 | Diary of a Country Priest <sub>tt0042619</sub> | 1951 | 95 | Robert Bresson |
| 7.5 | Spellbound <sub>tt0038109</sub> | 1945 | 111 | Alfred Hitchcock |
| 7.3 | Lust for Life <sub>tt0049456</sub> | 1956 | 122 | Vincente Minnelli, George Cukor |
| 7.3 | A Page of Madness <sub>tt0017048</sub> | 1926 | 70 | Teinosuke Kinugasa |
| 7.2 | 20,000 Leagues Under the Sea <sub>tt0046672</sub> | 1954 | 127 | Richard Fleischer |
| 7.2 | The Blood of a Poet <sub>tt0021331</sub> | 1932 | 55 | Jean Cocteau |
| 7.1 | Dante's Inferno <sub>tt0002130</sub> | 1911 | 71 | Francesco Bertolini, Adolfo Padovan, Giuseppe de Liguoro |
| 7.1 | Dakarguli samotkhe (Lost Paradise) <sub>tt0261634</sub> | 1937 | 85 | Davit Rondeli · few votes |
| 6.3 | Peace on Earth <sub>tt0008416</sub> | 1917 | 82 | Holger-Madsen · few votes |

<a id="cult-and-weird"></a>

## 🤯 Cult and weird

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 7.8 | The Man from Earth <sub>tt0756683</sub> | 2007 | 87 | Richard Schenkman |
| 7.7 | The Holy Mountain <sub>tt0071615</sub> | 1973 | 114 | Alejandro Jodorowsky |
| 7.7 | Superjail! (S) (A) <sub>tt1031283</sub> | 2007 | 10/ep | Animation, Action, Comedy |
| 7.6 | Pastoral: To Die in the Country <sub>tt0071406</sub> | 1974 | 104 | Shūji Terayama |
| 7.5 | Redline (A) <sub>tt1483797</sub> | 2009 | 102 | Takeshi Koike |
| 7.4 | Black Dynamite <sub>tt1190536</sub> | 2009 | 84 | Blaxploitation parody |
| 7.3 | Pi <sub>tt0138704</sub> | 1998 | 84 | Darren Aronofsky |
| 7.3 | Irreversible <sub>tt0290673</sub> | 2002 | 97 | Gaspar Noé |
| 7.3 | Belladonna of Sadness (A) <sub>tt0071203</sub> | 1973 | 86 | Psychedelic 1973 art anime (adult themes) |
| 7.3 | A Page of Madness <sub>tt0017048</sub> | 1926 | 70 | Teinosuke Kinugasa |
| 7.3 | Faust (A) <sub>tt0109781</sub> | 1994 | 97 | Jan Švankmajer |
| 7.2 | El Topo <sub>tt0067866</sub> | 1970 | 125 | Jodorowsky's surreal 'acid western' |
| 7.1 | Videodrome <sub>tt0086541</sub> | 1983 | 87 | David Cronenberg |
| 7.1 | On the Silver Globe <sub>tt0093593</sub> | 1988 | 166 | Andrzej Żuławski |
| 7.1 | Dante's Inferno <sub>tt0002130</sub> | 1911 | 71 | Francesco Bertolini, Adolfo Padovan, Giuseppe de Liguoro |
| 6.9 | Tetsuo: The Iron Man <sub>tt0096251</sub> | 1989 | 67 | Shin'ya Tsukamoto |
| 6.9 | Tonite Let's All Make Love in London (D) <sub>tt0062379</sub> | 1967 | 70 | Peter Whitehead · few votes |
| 6.7 | MFKZ (A) <sub>tt4717402</sub> | 2017 | 94 | Shōjirō Nishimi, Guillaume Renard |
| 6.6 | THX 1138 <sub>tt0066434</sub> | 1971 | 86 | George Lucas |
| 6.6 | Heavy Metal (A) <sub>tt0082509</sub> | 1981 | 86 | Gerald Potterton, John Bruno, John Halas, Julian Harris, Jimmy T. Murakami, Barrie Nelson, Paul Sabella, Jack Stokes, Pino Van Lamsweerde, Harold Whitaker |
| 6.6 | Spicy City (S) (A) <sub>tt0149524</sub> | 1997 | ~22/ep | Animation, Adventure, Crime |
| 6.5 | Under the Silver Lake <sub>tt5691670</sub> | 2018 | 139 | David Robert Mitchell |
| 6.5 | The Endless <sub>tt3986820</sub> | 2017 | 111 | Justin Benson, Aaron Moorhead |
| 6.5 | Fire and Ice (A) <sub>tt0085542</sub> | 1983 | 81 | Ralph Bakshi |
| 6.5 | The Pillow Book <sub>tt0114134</sub> | 1996 | 126 | Peter Greenaway |
| 6.5 | Where the Buffalo Roam <sub>tt0081748</sub> | 1980 | 99 | Art Linson |
| 6.4 | Brainstorm <sub>tt0085271</sub> | 1983 | 106 | Douglas Trumbull |
| 6.4 | More <sub>tt0064694</sub> | 1969 | 112 | Barbet Schroeder |
| 6.3 | Wizards (A) <sub>tt0076929</sub> | 1977 | 80 | Ralph Bakshi |
| 6.3 | Demon City Shinjuku (A) <sub>tt0094995</sub> | 1988 | 82 | Yoshiaki Kawajiri |
| 6.2 | One + One (D) <sub>tt0063665</sub> | 1968 | 115 | Jean-Luc Godard |
| 6.1 | Vampire's Kiss <sub>tt0098577</sub> | 1988 | 103 | Robert Bierman |
| 6.0 | Hardware <sub>tt0099740</sub> | 1990 | 94 | Richard Stanley |
| 6.0 | Steppenwolf <sub>tt0072206</sub> | 1974 | 107 | Fred Haines |
| 5.9 | The Fourth Dimension <sub>tt2006791</sub> | 2012 | 105 | Aleksey Fedorchenko, Harmony Korine, Jan Kwiecinski · few votes |
| 5.8 | Possum <sub>tt6081670</sub> | 2018 | 85 | Matthew Holness |
| 5.5 | The Lawnmower Man <sub>tt0104692</sub> | 1992 | 108 | Brett Leonard |
| 5.5 | Begotten <sub>tt0101420</sub> | 1989 | 72 | E. Elias Merhige |
| 5.4 | Masters of the Universe <sub>tt0093507</sub> | 1987 | 106 | Gary Goddard |
| 4.8 | A Serbian Film <sub>tt1273235</sub> | 2010 | 104 | Srdjan Spasojevic |

<a id="adults-only-18-erotic-and-sensual"></a>

## 🔞 Adults only (18+): erotic and sensual

Films and series with explicit or central erotic content. IMDb has no adult tag, so this list is picked by hand. Viewer discretion.

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.0 | **Golden Boy (S) (A)** <sub>tt0159145</sub> | 1995 | 28/ep | Comedy, 6 eps |
| 7.3 | Belladonna of Sadness (A) <sub>tt0071203</sub> | 1973 | 86 | Psychedelic 1973 art anime (adult themes) |
| 7.2 | The Unbearable Lightness of Being <sub>tt0096332</sub> | 1988 | 171 | Philip Kaufman |
| 6.9 | Carnal Knowledge <sub>tt0066892</sub> | 1971 | 98 | Mike Nichols |
| 6.7 | Damage <sub>tt0104237</sub> | 1992 | 111 | Louis Malle |
| 6.6 | In the Realm of the Senses <sub>tt0074102</sub> | 1976 | 109 | Nagisa Ōshima |
| 6.6 | Spicy City (S) (A) <sub>tt0149524</sub> | 1997 | ~22/ep | Animation, Adventure, Crime |
| 6.5 | Stealing Beauty <sub>tt0117737</sub> | 1996 | 118 | Bernardo Bertolucci |
| 6.5 | The Pillow Book <sub>tt0114134</sub> | 1996 | 126 | Peter Greenaway |
| 6.4 | Jamón Jamón <sub>tt0104545</sub> | 1992 | 95 | Bigas Luna |
| 6.4 | The Hot Spot <sub>tt0099797</sub> | 1990 | 130 | Dennis Hopper |
| 6.3 | Henry & June <sub>tt0099762</sub> | 1990 | 136 | Philip Kaufman |

---

<a id="part-7-practical-lists"></a>

# 🧰 Part 7: Practical lists

[↑ Back to contents](#contents)

<a id="easy-watch-for-a-tired-evening"></a>

## 🍿 Easy watch for a tired evening

Light, popular and nothing heavy.

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.5 | **Staged (S)** <sub>tt12369754</sub> | 2020 | 22/ep | David Tennant & Michael Sheen |
| 8.2 | **Loki (S)** <sub>tt9140554</sub> | 2021 | 50/ep | Marvel |
| 8.1 | **Monty Python and the Holy Grail** <sub>tt0071853</sub> | 1975 | 91 | Terry Gilliam, Terry Jones |
| 8.1 | **Stand by Me** <sub>tt0092005</sub> | 1986 | 89 | Rob Reiner |
| 8.0 | **Castle in the Sky (A)** <sub>tt0092067</sub> | 1986 | 124 | Hayao Miyazaki |
| 8.0 | **Roman Holiday** <sub>tt0046250</sub> | 1953 | 118 | William Wyler |
| 8.0 | **The Studio (S)** <sub>tt23649128</sub> | 2025 | 30/ep | Comedy, Drama |
| 8.0 | **Song of the Sea (A)** <sub>tt1865505</sub> | 2014 | 93 | Tomm Moore |
| 7.9 | Star Trek <sub>tt0796366</sub> | 2009 | 127 | J.J. Abrams |
| 7.9 | This Is Spinal Tap <sub>tt0088258</sub> | 1984 | 82 | Rock mockumentary (Rob Reiner) |
| 7.8 | The Breakfast Club <sub>tt0088847</sub> | 1985 | 97 | John Hughes |
| 7.8 | Coraline (A) <sub>tt0327597</sub> | 2009 | 100 | Henry Selick |
| 7.8 | Isle of Dogs (A) <sub>tt5104604</sub> | 2018 | 101 | Wes Anderson |
| 7.8 | Flow (A) <sub>tt4772188</sub> | 2024 | 85 | Gints Zilbalodis |
| 7.7 | Airplane! <sub>tt0080339</sub> | 1980 | 88 | Jim Abrahams, David Zucker, Jerry Zucker |
| 7.7 | Kubo and the Two Strings (A) <sub>tt4302938</sub> | 2016 | 101 | Samurai fantasy (Laika) |
| 7.7 | Upload (S) <sub>tt7826376</sub> | 2020 | 30/ep | Comedy, Mystery, Sci-Fi |
| 7.6 | Ponyo (A) <sub>tt0876563</sub> | 2008 | 101 | Hayao Miyazaki |
| 7.6 | The Little Prince (A) <sub>tt1754656</sub> | 2015 | 108 | Mark Osborne |
| 7.6 | Robot Dreams (A) <sub>tt13429870</sub> | 2023 | 103 | No dialogue |
| 7.3 | Face/Off <sub>tt0119094</sub> | 1997 | 138 | John Woo |
| 7.3 | The Secret Life of Walter Mitty <sub>tt0359950</sub> | 2013 | 114 | Ben Stiller |
| 7.2 | The Darjeeling Limited <sub>tt0838221</sub> | 2007 | 91 | Wes Anderson |
| 7.1 | Glass Onion <sub>tt11564570</sub> | 2022 | 139 | Rian Johnson |
| 7.1 | The Cat Returns (A) <sub>tt0347618</sub> | 2002 | 75 | Hiroyuki Morita |
| 7.0 | Independence Day <sub>tt0116629</sub> | 1996 | 145 | Roland Emmerich |
| 7.0 | Stargate <sub>tt0111282</sub> | 1994 | 121 | Roland Emmerich |
| 7.0 | That Thing You Do! <sub>tt0117887</sub> | 1996 | 108 | Tom Hanks |
| 6.8 | A Series of Unfortunate Events <sub>tt0339291</sub> | 2004 | 108 | Brad Silberling |
| 6.8 | Stripes <sub>tt0083131</sub> | 1981 | 106 | Ivan Reitman |
| 6.5 | ¡Three Amigos! <sub>tt0092086</sub> | 1986 | 104 | John Landis |
| 6.3 | Vacation Friends <sub>tt3626476</sub> | 2021 | 103 | Clay Tarver |
| 6.2 | A Night at the Roxbury <sub>tt0120770</sub> | 1998 | 82 | John Fortenberry |

<a id="new-releases-2024-2026"></a>

## 🆕 New releases (2024–2026)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.5 | **Solo Leveling (S) (A)** <sub>tt21209876</sub> | 2024 | 23/ep | Animation, Action, Adventure |
| 8.4 | **Orb: On the Movements of the Earth (S) (A)** <sub>tt33044444</sub> | 2024 | ~24/ep | Astronomy and heresy, 15th c. |
| 8.3 | **One Hundred Years of Solitude (S)** <sub>tt9892936</sub> | 2024 | 60/ep | Drama, Fantasy, History |
| 8.2 | **Kaiju No. 8 (S) (A)** <sub>tt21975436</sub> | 2024 | 24/ep | Animation, Action, Adventure |
| 8.0 | **The Studio (S)** <sub>tt23649128</sub> | 2025 | 30/ep | Comedy, Drama |
| 7.8 | Flow (A) <sub>tt4772188</sub> | 2024 | 85 | Gints Zilbalodis |
| 7.8 | Creature Commandos (S) (A) <sub>tt26545355</sub> | 2024 | 23/ep | Animation, Action, Adventure |
| 7.7 | Baby Reindeer (S) <sub>tt13649112</sub> | 2024 | 30/ep | Biography, Comedy, Drama |
| 7.6 | Dark Matter (S) <sub>tt19231492</sub> | 2024 | ~50/ep | Drama, Sci-Fi, Thriller |
| 7.6 | The Count of Monte Cristo <sub>tt26446278</sub> | 2024 | 178 | Alexandre de La Patellière, Matthieu Delaporte |
| 7.5 | Sinners <sub>tt31193180</sub> | 2025 | 137 | Ryan Coogler |
| 7.5 | 3 Body Problem (S) <sub>tt13016388</sub> | 2024 | 60/ep | Adventure, Drama, Fantasy |
| 7.4 | Conclave <sub>tt20215234</sub> | 2024 | 120 | Edward Berger |
| 7.4 | Becoming Led Zeppelin (D) <sub>tt10365912</sub> | 2025 | 122 | Bernard MacMahon |
| 7.1 | Nosferatu <sub>tt5040012</sub> | 2024 | 132 | Robert Eggers |
| 7.1 | Alien: Earth (S) <sub>tt13623632</sub> | 2025 | 55/ep | Drama, Horror, Sci-Fi |
| 7.0 | Heretic <sub>tt28015403</sub> | 2024 | 111 | Scott Beck, Bryan Woods |
| 7.0 | Zero Day (S) <sub>tt23872886</sub> | 2025 | 50/ep | Drama, Thriller |
| 7.0 | Ninja Kamui (S) (A) <sub>tt28480255</sub> | 2024 | 23/ep | Modern-day ninja |
| 6.8 | Splinter Cell: Deathwatch (S) (A) <sub>tt12809802</sub> | 2025 | 25/ep | Animation, Action, Adventure |
| 6.7 | Mickey 17 <sub>tt12299608</sub> | 2025 | 137 | Bong Joon Ho |
| 6.6 | Eddington <sub>tt31176520</sub> | 2025 | 148 | Ari Aster |
| 6.5 | Blade Runner 2099 (S) <sub>tt18224594</sub> | 2026 | 453/ep | Action, Drama, Mystery |
| 6.4 | Uzumaki (S) (A) <sub>tt10905902</sub> | 2024 | 25/ep | Junji Ito horror, 4 eps |
| 6.3 | The Return <sub>tt19861162</sub> | 2024 | 116 | Uberto Pasolini |
| 5.5 | Driver's Ed <sub>tt9308022</sub> | 2025 | 102 | Bobby Farrelly |
| 5.4 | Rolling Loud <sub>tt33184695</sub> | 2026 | 95 | Jeremy Garelick · few votes |
| 4.9 | The Platform 2 <sub>tt27729779</sub> | 2024 | 99 | Galder Gaztelu-Urrutia |
| — | Death World <sub>tt20113148</sub> | 2025 | 33 | Joe Manco |
| — | Werwulf <sub>tt35514120</sub> | 2026 | 120 | Robert Eggers |

<a id="all-mini-series-a-complete-story-with-an-ending"></a>

## 📼 All mini-series (a complete story with an ending)

Mini-series have a planned ending, so you won't get stuck in a show that runs for years. Lengths are per episode. The shortest ones to finish are listed in **✅ Mini-series you can finish in 1–2 sittings** (Part 1).

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 9.3 | **Cosmos (S) (D)** <sub>tt0081846</sub> | 1980 | 60/ep | Carl Sagan, 1980 |
| 8.6 | **Rurouni Kenshin: Trust & Betrayal (S) (A)** <sub>tt0203082</sub> | 1999 | 30/ep | 4 OVAs, finishable |
| 8.1 | **Pluto (S) (A)** <sub>tt26737616</sub> | 2023 | 62/ep | Animation, Action, Drama |
| 8.0 | **Golden Boy (S) (A)** <sub>tt0159145</sub> | 1995 | 28/ep | Comedy, 6 eps |
| 8.0 | **Into the West (S)** <sub>tt0409572</sub> | 2005 | 92/ep | Spielberg-produced frontier saga |
| 7.9 | The Spy (S) <sub>tt5952634</sub> | 2019 | 60/ep | Biography, Drama, History |
| 7.9 | Paranoia Agent (S) (A) <sub>tt0433722</sub> | 2004 | 25/ep | Satoshi Kon, 13 eps |
| 7.9 | The Billion Dollar Code (S) <sub>tt15392100</sub> | 2021 | 60/ep | Biography, Crime, Drama |
| 7.7 | Baby Reindeer (S) <sub>tt13649112</sub> | 2024 | 30/ep | Biography, Comedy, Drama |
| 7.6 | Shigurui: Death Frenzy (S) (A) <sub>tt1233119</sub> | 2007 | 24/ep | Brutal and realistic |
| 7.5 | Cyber City Oedo 808 (S) (A) <sub>tt0220218</sub> | 1990 | 40/ep | 90s cyberpunk OVA, 3 eps |
| 7.4 | Halston (S) <sub>tt9569546</sub> | 2021 | 45/ep | Biography, Drama |
| 7.4 | The Playlist (S) <sub>tt11564258</sub> | 2022 | 50/ep | Biography, Drama, Music |
| 7.4 | Age of Samurai: Battle for Japan (S) (D) <sub>tt10551256</sub> | 2021 | 44/ep | Docudrama, the history behind it all |
| 7.3 | Moon Knight (S) <sub>tt10234724</sub> | 2022 | 50/ep | Action, Adventure, Fantasy |
| 7.3 | Too Old to Die Young (S) <sub>tt6517320</sub> | 2019 | 76/ep | Crime, Drama, Thriller |
| 7.0 | Obi-Wan Kenobi (S) <sub>tt8466564</sub> | 2022 | 45/ep | Action, Adventure, Sci-Fi |
| 7.0 | Zero Day (S) <sub>tt23872886</sub> | 2025 | 50/ep | Drama, Thriller |
| 6.8 | Midnight Suns: Prequel Shorts (S) (A) <sub>tt22040014</sub> | 2022 | ~5/ep | Animation, Action, Fantasy · few votes |
| 6.7 | Twilight Q (S) (A) <sub>tt1262969</sub> | 1987 | 30/ep | 2 eps, about 1 hour total · few votes |
| 6.6 | Spicy City (S) (A) <sub>tt0149524</sub> | 1997 | ~22/ep | Animation, Adventure, Crime |
| 6.5 | Blade Runner 2099 (S) <sub>tt18224594</sub> | 2026 | 453/ep | Action, Drama, Mystery |
| 6.4 | Uzumaki (S) (A) <sub>tt10905902</sub> | 2024 | 25/ep | Junji Ito horror, 4 eps |
| 6.3 | Blood Reign: Curse of the Yoma (S) (A) <sub>tt0161113</sub> | 1989 | 77/ep | Animation, Action, Drama · few votes |
| 6.1 | Moses the Lawgiver (S) <sub>tt0072547</sub> | 1974 | 360/ep | Drama · few votes |

<a id="long-episode-series-over-an-hour-per-episode"></a>

## 📺 Long-episode series (over an hour per episode)

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 8.0 | **Into the West (S)** <sub>tt0409572</sub> | 2005 | 92/ep | Spielberg-produced frontier saga |
| 7.3 | Too Old to Die Young (S) <sub>tt6517320</sub> | 2019 | 76/ep | Crime, Drama, Thriller |
| 6.5 | Blade Runner 2099 (S) <sub>tt18224594</sub> | 2026 | 453/ep | Action, Drama, Mystery |
| 6.3 | Blood Reign: Curse of the Yoma (S) (A) <sub>tt0161113</sub> | 1989 | 77/ep | Animation, Action, Drama · few votes |
| 6.1 | Moses the Lawgiver (S) <sub>tt0072547</sub> | 1974 | 360/ep | Drama · few votes |

<a id="low-rated-under-6-0-probably-skip"></a>

## ⚠️ Low-rated (under 6.0): probably skip

| Rating | Title | Year | Min | Notes |
|---|---|---|---|---|
| 5.9 | The Brothers Grimm <sub>tt0355295</sub> | 2005 | 118 | Terry Gilliam |
| 5.9 | Rock of Ages <sub>tt1336608</sub> | 2012 | 123 | Adam Shankman |
| 5.9 | Nightflyers (S) <sub>tt6903284</sub> | 2018 | 60/ep | Drama, Horror, Mystery |
| 5.9 | The Fourth Dimension <sub>tt2006791</sub> | 2012 | 105 | Aleksey Fedorchenko, Harmony Korine, Jan Kwiecinski · few votes |
| 5.8 | Crimes of the Future <sub>tt14549466</sub> | 2022 | 107 | David Cronenberg |
| 5.8 | Possum <sub>tt6081670</sub> | 2018 | 85 | Matthew Holness |
| 5.7 | MacGruber <sub>tt1470023</sub> | 2010 | 90 | MacGyver parody |
| 5.7 | High Life <sub>tt4827558</sub> | 2018 | 113 | Claire Denis |
| 5.7 | Sleep with Me <sub>tt0111218</sub> | 1994 | 86 | Rory Kelly |
| 5.6 | Regression <sub>tt3319920</sub> | 2015 | 106 | Alejandro Amenábar |
| 5.5 | The Day the Earth Stood Still <sub>tt0970416</sub> | 2008 | 104 | Scott Derrickson |
| 5.5 | The Lawnmower Man <sub>tt0104692</sub> | 1992 | 108 | Brett Leonard |
| 5.5 | Begotten <sub>tt0101420</sub> | 1989 | 72 | E. Elias Merhige |
| 5.5 | Driver's Ed <sub>tt9308022</sub> | 2025 | 102 | Bobby Farrelly |
| 5.4 | The Counselor <sub>tt2193215</sub> | 2013 | 117 | Ridley Scott |
| 5.4 | Aloha <sub>tt1243974</sub> | 2015 | 105 | Cameron Crowe |
| 5.4 | Masters of the Universe <sub>tt0093507</sub> | 1987 | 106 | Gary Goddard |
| 5.4 | Rolling Loud <sub>tt33184695</sub> | 2026 | 95 | Jeremy Garelick · few votes |
| 5.2 | Shutter <sub>tt0482599</sub> | 2008 | 85 | Masayuki Ochiai |
| 5.0 | Capital One: Mona Lisa <sub>tt9597832</sub> | 2018 | 1 | Tom Hooper · few votes |
| 4.9 | The Platform 2 <sub>tt27729779</sub> | 2024 | 99 | Galder Gaztelu-Urrutia |
| 4.9 | Last Sentinel <sub>tt5153956</sub> | 2023 | 117 | Tanel Toom |
| 4.9 | Space Station 76 <sub>tt2369317</sub> | 2014 | 93 | Jack Plotnick |
| 4.8 | A Serbian Film <sub>tt1273235</sub> | 2010 | 104 | Srdjan Spasojevic |
| 4.6 | Alien Gods (D) <sub>tt11672632</sub> | 2019 | 70 | Ancient-aliens documentary · few votes |
| 4.3 | A Sound of Thunder <sub>tt0318081</sub> | 2005 | 110 | Peter Hyams |

---

<a id="part-8-a-z-index-of-all-titles"></a>

# 📋 Part 8: A–Z index of all titles

[↑ Back to contents](#contents)

All 453 titles with the sections they appear in.

| Title | Type | Year | Min | Rating | Sections |
|---|---|---|---|---|---|
| 20,000 Leagues Under the Sea <sub>tt0046672</sub> | Movie | 1954 | 127 | 7.2 | Sci-fi, Fantasy, Early classic |
| 3 Body Problem (S) <sub>tt13016388</sub> | TV Series | 2024 | 60/ep | 7.5 | One episode, Adventure (short), Space (short), Space, New |
| 8 Minutes <sub>tt7016518</sub> | Short | 2017 | 13 | 8.7 | Short films, Quick bites, Futuristic (short), Georgian |
| 8½ <sub>tt0056801</sub> | Movie | 1963 | 138 | 8.0 | Top rated, Masters, Drama, European |
| A Night at the Roxbury <sub>tt0120770</sub> | Movie | 1998 | 82 | 6.2 | Music, Drama, Comedy: feel-good, Easy watch |
| A Page of Madness <sub>tt0017048</sub> | Movie | 1926 | 70 | 7.3 | 66–80 min, Horror, Japanese, Early classic, Cult |
| A Serbian Film <sub>tt1273235</sub> | Movie | 2010 | 104 | 4.8 | Mystery, Horror, European, Cult, Low-rated |
| A Series of Unfortunate Events <sub>tt0339291</sub> | Movie | 2004 | 108 | 6.8 | Fantasy, Comedy: feel-good, Easy watch |
| A Sound of Thunder <sub>tt0318081</sub> | Movie | 2005 | 110 | 4.3 | Sci-fi, Action, Horror, Low-rated |
| Age of Samurai: Battle for Japan (S) (D) <sub>tt10551256</sub> | TV Mini Series | 2021 | 44/ep | 7.4 | One episode, Adventure (short), Historical (short), Documentary (short), Samurai, Mini-series |
| Airplane! <sub>tt0080339</sub> | Movie | 1980 | 88 | 7.7 | Under 100 min, Comedy: classic, Easy watch |
| Alaverdoba <sub>tt0174452</sub> | Movie | 1962 | 50 | 8.0 | Under-1h features, Historical (short), Arthouse (short), Top rated, Georgian |
| Alien Gods (D) <sub>tt11672632</sub> | Video | 2019 | 70 | 4.6 | 66–80 min, Space, Documentary, Low-rated |
| Alien: Earth (S) <sub>tt13623632</sub> | TV Series | 2025 | 55/ep | 7.1 | One episode, Space (short), Horror (short), Space, New |
| Alita: Battle Angel <sub>tt0437086</sub> | Movie | 2019 | 122 | 7.3 | Sci-fi, Action, Crime |
| All Quiet on the Western Front <sub>tt1016150</sub> | Movie | 2022 | 148 | 7.8 | War, European |
| Aloha <sub>tt1243974</sub> | Movie | 2015 | 105 | 5.4 | Drama, Comedy: feel-good, Low-rated |
| Alphaville <sub>tt0058898</sub> | Movie | 1965 | 99 | 6.9 | Masters, Sci-fi, Crime, Mystery, Comedy: absurd, European |
| Alternatino with Arturo Castro (S) <sub>tt8548866</sub> | TV Series | 2019 | ~22/ep | 7.9 | Short episodes, Comedy (short) |
| Alternative Math <sub>tt7044478</sub> | Short | 2017 | 9 | 7.3 | Short films, Quick bites, Comedy (short), Tech |
| American Pop (A) <sub>tt0082009</sub> | Movie | 1981 | 96 | 7.2 | Masters, Historical, Music, Animated film |
| An Inspector Calls <sub>tt4271918</sub> | TV Movie | 2015 | 87 | 7.6 | Crime, Mystery |
| Ancient Apocalypse (S) (D) <sub>tt22807484</sub> | TV Series | 2022 | 30/ep | 7.3 | Short episodes, Historical (short), Documentary (short) |
| Andor (S) <sub>tt9253284</sub> | TV Series | 2022 | 60/ep | 8.6 | One episode, Adventure (short), Space (short), Space |
| Angel's Egg (A) <sub>tt0208502</sub> | Video | 1985 | 71 | 7.4 | 66–80 min, Masters, Sci-fi, Anime film |
| Antitrust <sub>tt0218817</sub> | Movie | 2001 | 108 | 6.1 | Action, Crime, Tech |
| Autumn Sonata <sub>tt0077711</sub> | Movie | 1978 | 99 | 8.1 | Top rated, Masters, Under 100 min, Music, European |
| Baby Reindeer (S) <sub>tt13649112</sub> | TV Mini Series | 2024 | 30/ep | 7.7 | Short episodes, Finishable, Comedy (short), Crime (short), New, Mini-series |
| Babylon Berlin (S) <sub>tt4378376</sub> | TV Series | 2017 | 45/ep | 8.4 | One episode, Historical (short), Crime (short), European |
| Bardo <sub>tt14176542</sub> | Movie | 2022 | 159 | 6.7 | Comedy: satire |
| Barefoot Gen (A) <sub>tt0085218</sub> | Movie | 1983 | 83 | 8.0 | Top rated, Under 100 min, War, Historical, Biopic, Anime film |
| Bartakiáda (A) <sub>tt0266305</sub> | Short | 1985 | 9 | 7.5 | Short films, Quick bites, Comedy (short), Animation (short), European |
| Battle Royale <sub>tt0266308</sub> | Movie | 2000 | 114 | 7.5 | Action, Crime, Japanese |
| Battlestar Galactica (S) <sub>tt0407362</sub> | TV Series | 2004 | 45/ep | 8.7 | One episode, Adventure (short), Space (short), Space |
| Beasts of No Nation <sub>tt1365050</sub> | Movie | 2015 | 137 | 7.7 | War |
| Becoming Led Zeppelin (D) <sub>tt10365912</sub> | Movie | 2025 | 122 | 7.4 | Biopic, Music, Documentary, New |
| Begotten <sub>tt0101420</sub> | Movie | 1989 | 72 | 5.5 | 66–80 min, Horror, Fantasy, Cult, Low-rated |
| Belladonna of Sadness (A) <sub>tt0071203</sub> | Movie | 1973 | 86 | 7.3 | Anime film, Cult, 18+ erotic |
| Ben-Hur <sub>tt0052618</sub> | Movie | 1959 | 212 | 8.1 | Top rated, Masters, Epics, Historical, Drama, Early classic |
| Beowulf (A) <sub>tt0442933</sub> | Movie | 2007 | 115 | 6.3 | Animated film |
| Berserk (S) (A) <sub>tt0318871</sub> | TV Series | 1997 | 23/ep | 8.8 | Short episodes, Adventure (short), Anime, Horror (short) |
| Beyond Borders <sub>tt0294357</sub> | Movie | 2003 | 127 | 6.4 | War, Drama |
| Birdboy: The Forgotten Children (A) <sub>tt5004766</sub> | Movie | 2015 | 76 | 7.2 | 66–80 min, Sci-fi, Horror, Animated film, European |
| Black Book <sub>tt0389557</sub> | Movie | 2006 | 145 | 7.7 | Crime, War, European |
| Black Dynamite <sub>tt1190536</sub> | Movie | 2009 | 84 | 7.4 | Action, Comedy: satire, Cult |
| Black Sails (S) <sub>tt2375692</sub> | TV Series | 2014 | 60/ep | 8.2 | One episode, Adventure (short), Historical (short) |
| Blade Runner 2099 (S) <sub>tt18224594</sub> | TV Mini Series | 2026 | 453/ep | 6.5 | Epics, New, Mini-series, Long episodes |
| Bleach: Thousand-Year Blood War (S) (A) <sub>tt14986406</sub> | TV Series | 2022 | 24/ep | 9.0 | Short episodes, Adventure (short), Anime |
| Blood of Zeus (S) (A) <sub>tt10009170</sub> | TV Series | 2020 | 30/ep | 7.5 | Short episodes, Adventure (short), Animation (short) |
| Blood Reign: Curse of the Yoma (S) (A) <sub>tt0161113</sub> | TV Mini Series | 1989 | 77/ep | 6.3 | Mini-series, Long episodes |
| Blow-Up <sub>tt0060176</sub> | Movie | 1966 | 111 | 7.4 | Crime, Mystery, European |
| Blue Velvet <sub>tt0090756</sub> | Movie | 1986 | 120 | 7.7 | Masters, Crime, Mystery |
| Body of Lies <sub>tt0758774</sub> | Movie | 2008 | 128 | 7.0 | Masters, Action, Crime |
| Bon Cop Bad Cop <sub>tt0479647</sub> | Movie | 2006 | 117 | 6.7 | Action, Crime, Comedy: dark |
| Bottle Rocket <sub>tt0115734</sub> | Movie | 1996 | 91 | 6.9 | Masters, Crime, Comedy: absurd |
| Brainstorm <sub>tt0085271</sub> | Movie | 1983 | 106 | 6.4 | Sci-fi, Crime, Tech, Cult |
| Brazil <sub>tt0088846</sub> | Movie | 1985 | 132 | 7.8 | Masters, Sci-fi, Crime |
| Burke and Hare <sub>tt1320239</sub> | Movie | 2010 | 91 | 6.1 | Crime, Historical, Comedy: dark |
| Butch Cassidy and the Sundance Kid <sub>tt0064115</sub> | Movie | 1969 | 110 | 8.0 | Top rated, Crime, Biopic, Western |
| Capital One: Mona Lisa <sub>tt9597832</sub> | Video | 2018 | 1 | 5.0 | Short films, Quick bites, Comedy (short), Low-rated |
| Carnal Knowledge <sub>tt0066892</sub> | Movie | 1971 | 98 | 6.9 | Comedy: dark, 18+ erotic |
| Castle in the Sky (A) <sub>tt0092067</sub> | Movie | 1986 | 124 | 8.0 | Top rated, Masters, Anime film, Easy watch |
| Castlevania (S) (A) <sub>tt6517102</sub> | TV Series | 2017 | 23/ep | 8.3 | Short episodes, Adventure (short), Animation (short), Horror (short) |
| Castlevania: Nocturne (S) (A) <sub>tt14833612</sub> | TV Series | 2023 | 30/ep | 7.5 | Short episodes, Adventure (short), Animation (short), Horror (short) |
| CB4 <sub>tt0106500</sub> | Movie | 1993 | 89 | 6.3 | Music, Comedy: satire |
| Cinema Paradiso <sub>tt0095765</sub> | Movie | 1988 | 174 | 8.5 | My collection, Top rated, Drama, European |
| Citizenfour (D) <sub>tt4044364</sub> | Movie | 2014 | 114 | 8.0 | Top rated, Biopic, Tech, Documentary |
| Conclave <sub>tt20215234</sub> | Movie | 2024 | 120 | 7.4 | Crime, New |
| Contempt <sub>tt0057345</sub> | Movie | 1963 | 102 | 7.4 | Masters, Drama, European |
| Coraline (A) <sub>tt0327597</sub> | Movie | 2009 | 100 | 7.8 | Under 100 min, Animated film, Easy watch |
| Cosmos (S) (D) <sub>tt0081846</sub> | TV Mini Series | 1980 | 60/ep | 9.3 | One episode, Space (short), Documentary (short), Space, Mini-series |
| Cowboy Bebop: The Movie (A) <sub>tt0275277</sub> | Movie | 2001 | 115 | 7.8 | Sci-fi, Space, Anime film |
| Creature Commandos (S) (A) <sub>tt26545355</sub> | TV Series | 2024 | 23/ep | 7.8 | Short episodes, Comedy (short), Adventure (short), Animation (short), Futuristic (short), Crime (short), Horror (short), New |
| Cries & Whispers <sub>tt0069467</sub> | Movie | 1972 | 92 | 7.9 | Masters, Under 100 min, Drama, European |
| Crime and Punishment <sub>tt0064839</sub> | Movie | 1970 | 221 | 7.7 | Epics, Historical, Drama, European |
| Crimes of the Future <sub>tt14549466</sub> | Movie | 2022 | 107 | 5.8 | Masters, Sci-fi, Horror, Low-rated |
| Crimson Peak <sub>tt2554274</sub> | Movie | 2015 | 119 | 6.5 | Masters, Mystery, Horror, Drama |
| Cronos <sub>tt0104029</sub> | Movie | 1992 | 94 | 6.7 | Masters, Horror, Fantasy |
| Cyber City Oedo 808 (S) (A) <sub>tt0220218</sub> | TV Mini Series | 1990 | 40/ep | 7.5 | One episode, Finishable, Adventure (short), Anime, Futuristic (short), Crime (short), Horror (short), Mini-series |
| Dakarguli samotkhe (Lost Paradise) <sub>tt0261634</sub> | Movie | 1937 | 85 | 7.1 | Drama, Comedy: classic, Georgian, Early classic |
| Damage <sub>tt0104237</sub> | Movie | 1992 | 111 | 6.7 | Drama, 18+ erotic |
| Dangerous Minds <sub>tt0112792</sub> | Movie | 1995 | 99 | 6.6 | Biopic |
| Dante's Inferno <sub>tt0002130</sub> | Movie | 1911 | 71 | 7.1 | 66–80 min, Horror, Fantasy, European, Early classic, Cult |
| Dante's Inferno: An Animated Epic (A) <sub>tt1401113</sub> | Movie | 2010 | 88 | 6.5 | Horror, Animated film |
| Dark Matter (S) <sub>tt19231492</sub> | TV Series | 2024 | ~50/ep | 7.6 | One episode, Futuristic (short), New |
| Dark Shadows <sub>tt1077368</sub> | Movie | 2012 | 113 | 6.2 | Horror, Fantasy, Comedy: dark |
| De vliegende Hollander <sub>tt0114864</sub> | Movie | 1995 | 140 | 7.2 | Drama, Fantasy, Comedy: absurd, European |
| Dead Ringers <sub>tt0094964</sub> | Movie | 1988 | 116 | 7.2 | Masters, Horror |
| Death World <sub>tt20113148</sub> | Short | 2025 | 33 | — | Short films, Horror (short), New |
| Demon City Shinjuku (A) <sub>tt0094995</sub> | Video | 1988 | 82 | 6.3 | Horror, Anime film, Cult |
| Destino (A) <sub>tt0377770</sub> | Short | 2003 | 7 | 7.5 | Short films, Quick bites, Animation (short), Arthouse (short) |
| Diary of a Country Priest <sub>tt0042619</sub> | Movie | 1951 | 95 | 7.7 | Under 100 min, Drama, European, Early classic |
| Didi mtsvane veli (The Great Green Valley) <sub>tt0274462</sub> | Movie | 1967 | 85 | 7.9 | Under 100 min, Drama, Georgian |
| Do the Right Thing <sub>tt0097216</sub> | Movie | 1989 | 120 | 7.9 | Masters, Comedy: dark |
| Dog Day Afternoon <sub>tt0072890</sub> | Movie | 1975 | 125 | 8.0 | Top rated, Masters, Crime, Biopic |
| Dogville <sub>tt0276919</sub> | Movie | 2003 | 171 | 8.0 | Top rated, Masters, Crime, European |
| Driver's Ed <sub>tt9308022</sub> | Movie | 2025 | 102 | 5.5 | Action, Drama, Comedy: feel-good, New, Low-rated |
| Eddington <sub>tt31176520</sub> | Movie | 2025 | 148 | 6.6 | Comedy: satire, Western, New |
| El Mariachi <sub>tt0104815</sub> | Movie | 1992 | 81 | 6.8 | Action, Crime, Western |
| El Topo <sub>tt0067866</sub> | Movie | 1970 | 125 | 7.2 | Masters, Mystery, Western, Cult |
| Electric Dreams (S) <sub>tt5711280</sub> | TV Series | 2017 | 60/ep | 7.2 | One episode, Futuristic (short) |
| Entergalactic (A) <sub>tt10687116</sub> | Movie | 2022 | 93 | 7.4 | Music, Drama, Animated film, Comedy: animated |
| Ergo Proxy (S) (A) <sub>tt0791205</sub> | TV Series | 2006 | 27/ep | 7.8 | Short episodes, Adventure (short), Anime, Futuristic (short) |
| Errementari <sub>tt5592878</sub> | Movie | 2017 | 98 | 6.4 | Horror, Fantasy, European |
| Escape from Alcatraz <sub>tt0079116</sub> | Movie | 1979 | 112 | 7.5 | Crime, Biopic |
| Estória do Gato e da Lua (A) <sub>tt0109748</sub> | Short | 1996 | 6 | 7.2 | Short films, Quick bites, Animation (short), European |
| Event Horizon <sub>tt0119081</sub> | Movie | 1997 | 96 | 6.6 | Sci-fi, Space, Horror |
| Everybody Rides the Carousel (A) <sub>tt0220450</sub> | Movie | 1976 | 72 | 6.6 | 66–80 min, Animated film |
| Everything Everywhere All at Once <sub>tt6710474</sub> | Movie | 2022 | 139 | 7.7 | Sci-fi, Action, Fantasy, Comedy: absurd |
| Face/Off <sub>tt0119094</sub> | Movie | 1997 | 138 | 7.3 | Sci-fi, Action, Crime, Easy watch |
| Falling Leaves (Giorgobistve) <sub>tt0171343</sub> | Movie | 1966 | 91 | 7.6 | Masters, Drama, Georgian |
| Fanny and Alexander <sub>tt0083922</sub> | Movie | 1982 | 188 | 8.1 | Top rated, Masters, Epics, Drama, European |
| Fantastic Planet (A) <sub>tt0070544</sub> | Movie | 1973 | 72 | 7.6 | 66–80 min, Sci-fi, Space, Animated film, European |
| Fargo (S) <sub>tt2802850</sub> | TV Series | 2014 | 60/ep | 8.8 | One episode, Crime (short) |
| Faust <sub>tt0016847</sub> | Movie | 1926 | 107 | 8.1 | Top rated, Horror, Fantasy, European, Early classic |
| Faust (A) <sub>tt0109781</sub> | Movie | 1994 | 97 | 7.3 | Horror, Animated film, Comedy: absurd, European, Cult |
| Final Space (S) (A) <sub>tt6317068</sub> | TV Series | 2018 | 30/ep | 8.2 | Short episodes, Comedy (short), Adventure (short), Animation (short), Space (short), Space |
| Fire and Ice (A) <sub>tt0085542</sub> | Movie | 1983 | 81 | 6.5 | Masters, Animated film, Cult |
| First Man <sub>tt1213641</sub> | Movie | 2018 | 141 | 7.3 | Space, Historical, Biopic |
| Flow (A) <sub>tt4772188</sub> | Movie | 2024 | 85 | 7.8 | Under 100 min, Animated film, European, Easy watch, New |
| Fools Rush In <sub>tt0119141</sub> | Movie | 1997 | 109 | 6.2 | Drama, Comedy: feel-good |
| For All Mankind (S) <sub>tt7772588</sub> | TV Series | 2019 | 60/ep | 8.1 | One episode, Space (short), Space |
| Foundation (S) <sub>tt0804484</sub> | TV Series | 2021 | 60/ep | 7.6 | One episode, Space (short), Space |
| Four Souls of Coyote (A) <sub>tt11736638</sub> | Movie | 2023 | 103 | 7.1 | Animated film, European |
| Frank <sub>tt1605717</sub> | Movie | 2014 | 95 | 6.9 | Music, Comedy: absurd |
| From Paris with Love <sub>tt1179034</sub> | Movie | 2010 | 92 | 6.4 | Action, Crime |
| Frontier (S) <sub>tt4686698</sub> | TV Series | 2016 | 60/ep | 7.1 | One episode, Adventure (short), Historical (short), Western |
| Gallipoli <sub>tt0082432</sub> | Movie | 1981 | 110 | 7.4 | War, Historical |
| Genius Party Beyond (A) <sub>tt1305678</sub> | Movie | 2008 | 85 | 7.0 | Sci-fi, Music, Anime film |
| Glass Onion <sub>tt11564570</sub> | Movie | 2022 | 139 | 7.1 | Crime, Mystery, Comedy: dark, Easy watch |
| Go <sub>tt0139239</sub> | Movie | 1999 | 102 | 7.2 | Crime, Comedy: dark |
| Golden Boy (S) (A) <sub>tt0159145</sub> | TV Mini Series | 1995 | 28/ep | 8.0 | Short episodes, Finishable, Comedy (short), Anime, 18+ erotic, Mini-series |
| Golgo 13 (S) (A) <sub>tt1166871</sub> | TV Series | 2008 | ~24/ep | 7.4 | Short episodes, Adventure (short), Anime, Crime (short) |
| Good Will Hunting <sub>tt0119217</sub> | Movie | 1997 | 126 | 8.4 | Top rated, Drama |
| Grave of the Fireflies (A) <sub>tt0095327</sub> | Movie | 1988 | 88 | 8.5 | Top rated, Masters, Under 100 min, War, Anime film |
| Great Balls of Fire! <sub>tt0097457</sub> | Movie | 1989 | 108 | 6.3 | Biopic, Music |
| Halston (S) <sub>tt9569546</sub> | TV Mini Series | 2021 | 45/ep | 7.4 | One episode, Historical (short), Mini-series |
| Hardware <sub>tt0099740</sub> | Movie | 1990 | 94 | 6.0 | Sci-fi, Horror, Cult |
| Heavy Metal (A) <sub>tt0082509</sub> | Movie | 1981 | 86 | 6.6 | Sci-fi, Animated film, Cult |
| Henry & June <sub>tt0099762</sub> | Movie | 1990 | 136 | 6.3 | Biopic, 18+ erotic |
| Heretic <sub>tt28015403</sub> | Movie | 2024 | 111 | 7.0 | Horror, New |
| Heroic Times (A) <sub>tt0847478</sub> | Movie | 1983 | 84 | 7.3 | War, Historical, Animated film, European |
| High Life <sub>tt4827558</sub> | Movie | 2018 | 113 | 5.7 | Sci-fi, Space, Horror, European, Low-rated |
| Hiroshima Mon Amour <sub>tt0052893</sub> | Movie | 1959 | 90 | 7.8 | Under 100 min, Drama, About Japan, European, Early classic |
| Honeydripper <sub>tt0829193</sub> | Movie | 2007 | 124 | 6.7 | Crime, Historical, Music |
| Hyena <sub>tt1837574</sub> | Movie | 2014 | 112 | 6.2 | Crime |
| Ikiru <sub>tt0044741</sub> | Movie | 1952 | 143 | 8.3 | Top rated, Masters, Drama, Japanese, Early classic |
| Immortal Beloved <sub>tt0110116</sub> | Movie | 1994 | 121 | 7.4 | Mystery, Historical, Biopic, Music, Drama |
| In the Realm of the Senses <sub>tt0074102</sub> | Movie | 1976 | 109 | 6.6 | Drama, Japanese, 18+ erotic |
| Independence Day <sub>tt0116629</sub> | Movie | 1996 | 145 | 7.0 | Masters, Sci-fi, Space, Action, Easy watch |
| Inferno <sub>tt3062096</sub> | Movie | 2016 | 121 | 6.2 | Action, Crime, Mystery |
| Interstella 5555 (A) <sub>tt0368667</sub> | Movie | 2003 | 68 | 7.8 | 66–80 min, Under 100 min, Sci-fi, Space, Music, Anime film |
| Into the West (S) <sub>tt0409572</sub> | TV Mini Series | 2005 | 92/ep | 8.0 | Historical, Western, Mini-series, Long episodes |
| Invincible (S) (A) <sub>tt6741278</sub> | TV Series | 2021 | 50/ep | 8.7 | One episode, Adventure (short), Animation (short), Futuristic (short) |
| Irreversible <sub>tt0290673</sub> | Movie | 2002 | 97 | 7.3 | Crime, Mystery, European, Cult |
| Isle of Dogs (A) <sub>tt5104604</sub> | Movie | 2018 | 101 | 7.8 | Masters, Sci-fi, Animated film, Comedy: animated, About Japan, Easy watch |
| Jamón Jamón <sub>tt0104545</sub> | Movie | 1992 | 95 | 6.4 | Drama, Comedy: dark, European, 18+ erotic |
| Jin-Roh: The Wolf Brigade (A) <sub>tt0193253</sub> | Movie | 1999 | 102 | 7.3 | Sci-fi, Anime film |
| Kagemusha <sub>tt0080979</sub> | Movie | 1980 | 162 | 7.9 | Masters, War, Historical, Japanese, Samurai |
| Kaiju No. 8 (S) (A) <sub>tt21975436</sub> | TV Series | 2024 | 24/ep | 8.2 | Short episodes, Adventure (short), Anime, Futuristic (short), New |
| Kalifornia <sub>tt0107302</sub> | Movie | 1993 | 117 | 6.7 | My collection, Crime |
| Killers of the Flower Moon <sub>tt5537002</sub> | Movie | 2023 | 206 | 7.5 | Masters, Epics, Crime, Historical, Western |
| Kingdom of Heaven <sub>tt0320661</sub> | Movie | 2005 | 144 | 7.3 | Masters, Action, War, Historical |
| Kizumonogatari Part 1: Tekketsu (A) <sub>tt3138698</sub> | Movie | 2016 | 64 | 7.3 | Under-1h features, Comedy (short), Anime, Horror (short), Horror, Drama, Anime film, Comedy: more |
| Koyaanisqatsi (D) <sub>tt0085809</sub> | Movie | 1982 | 86 | 8.2 | Top rated, Under 100 min, Music, Documentary |
| Kramer vs. Kramer <sub>tt0079417</sub> | Movie | 1979 | 105 | 7.8 | Drama |
| Kubo and the Two Strings (A) <sub>tt4302938</sub> | Movie | 2016 | 101 | 7.7 | Animated film, About Japan, Samurai, Easy watch |
| Kumaré (D) <sub>tt1865425</sub> | Movie | 2011 | 84 | 7.5 | Documentary, Featured, Comedy: satire |
| Kwaidan <sub>tt0058279</sub> | Movie | 1964 | 183 | 7.9 | Masters, Epics, Horror, Historical, Fantasy, Japanese, Samurai |
| La Bamba <sub>tt0093378</sub> | Movie | 1987 | 108 | 7.0 | Biopic, Music |
| La Dolce Vita <sub>tt0053779</sub> | Movie | 1960 | 174 | 8.0 | Top rated, Masters, Comedy: classic, European |
| La Jetée <sub>tt0056119</sub> | Short | 1962 | 28 | 8.2 | Short films, Futuristic (short), Arthouse (short), European |
| La Strada <sub>tt0047528</sub> | Movie | 1954 | 108 | 8.0 | Top rated, Masters, Drama, European, Early classic |
| Last Sentinel <sub>tt5153956</sub> | Movie | 2023 | 117 | 4.9 | Sci-fi, Space, Mystery, Horror, Low-rated |
| Lastman (S) (A) <sub>tt6296094</sub> | TV Series | 2016 | 11/ep | 8.4 | Very short series, Quick bites, Comedy (short), Adventure (short), Animation (short), Crime (short), Horror (short) |
| Lawrence of Arabia <sub>tt0056172</sub> | Movie | 1962 | 227 | 8.3 | Top rated, Epics, War, Historical, Biopic |
| Legend of the Galactic Heroes (S) (A) <sub>tt0096633</sub> | TV Series | 1988 | 25/ep | 9.0 | Short episodes, Anime, Space (short), Space |
| Lessons of Darkness (D) <sub>tt0104706</sub> | Movie | 1992 | 54 | 7.9 | Under-1h features, Historical (short), Documentary (short), Arthouse (short), War, Documentary, European |
| Little Buddha <sub>tt0107426</sub> | Movie | 1993 | 123 | 6.2 | Drama |
| Loki (S) <sub>tt9140554</sub> | TV Series | 2021 | 50/ep | 8.2 | One episode, Adventure (short), Futuristic (short), Easy watch |
| Lone Wolf and Cub: Sword of Vengeance <sub>tt0068815</sub> | Movie | 1972 | 84 | 7.6 | Action, Historical, Japanese, Samurai, Western |
| Lost Highway <sub>tt0116922</sub> | Movie | 1997 | 134 | 7.6 | Masters, Crime, Mystery |
| Love & Mercy <sub>tt0903657</sub> | Movie | 2014 | 121 | 7.4 | Biopic, Music |
| Love Lasts Three Years <sub>tt1638328</sub> | Movie | 2011 | 98 | 6.1 | Drama, Comedy: feel-good, European |
| Lust for Life <sub>tt0049456</sub> | Movie | 1956 | 122 | 7.3 | Historical, Biopic, Early classic |
| MacGruber <sub>tt1470023</sub> | Movie | 2010 | 90 | 5.7 | Action, Comedy: satire, Low-rated |
| Magnolia <sub>tt0175880</sub> | Movie | 1999 | 188 | 8.0 | Top rated, Epics, Drama |
| Malcolm X <sub>tt0104797</sub> | Movie | 1992 | 202 | 7.7 | Masters, Epics, Historical, Biopic |
| Man Seeking Woman (S) <sub>tt4189492</sub> | TV Series | 2015 | 21/ep | 7.8 | Short episodes, Comedy (short) |
| Maradisobis kanoni (The Law of Eternity) <sub>tt0284293</sub> | Movie | 1982 | 90 | 7.8 | Under 100 min, Crime, Georgian |
| Marathon Man <sub>tt0074860</sub> | Movie | 1976 | 125 | 7.4 | Crime |
| Martokhela monadire (The Lonely Hunter) <sub>tt0098013</sub> | Movie | 1989 | 145 | 6.8 | Drama, Georgian |
| Masters of the Universe <sub>tt0093507</sub> | Movie | 1987 | 106 | 5.4 | Sci-fi, Action, Fantasy, Cult, Low-rated |
| Maudie <sub>tt3721954</sub> | Movie | 2016 | 115 | 7.6 | Biopic, Drama |
| Max <sub>tt3369806</sub> | Movie | 2015 | 111 | 6.6 | War |
| Mediator <sub>tt1191128</sub> | Movie | 2008 | 92 | 8.0 | Top rated, Under 100 min, Crime, Georgian |
| Melancholia <sub>tt1527186</sub> | Movie | 2011 | 135 | 7.1 | Masters, Sci-fi, European |
| Memories (A) <sub>tt0113799</sub> | Movie | 1995 | 113 | 7.5 | Sci-fi, Horror, Anime film |
| Metropia (A) <sub>tt0985058</sub> | Movie | 2009 | 86 | 6.2 | Sci-fi, Animated film, European |
| Metropolis <sub>tt0017136</sub> | Movie | 1927 | 150 | 8.2 | Top rated, Sci-fi, European, Early classic |
| Metropolis (A) <sub>tt0293416</sub> | Movie | 2001 | 108 | 7.2 | Sci-fi, Anime film |
| MFKZ (A) <sub>tt4717402</sub> | Movie | 2017 | 94 | 6.7 | Sci-fi, Animated film, Comedy: animated, European, Cult |
| Mickey 17 <sub>tt12299608</sub> | Movie | 2025 | 137 | 6.7 | Sci-fi, Space, Fantasy, Comedy: absurd, New |
| Midnight Suns: Prequel Shorts (S) (A) <sub>tt22040014</sub> | TV Mini Series | 2022 | ~5/ep | 6.8 | Very short series, Quick bites, Animation (short), Mini-series |
| Mindhunter (S) <sub>tt5290382</sub> | TV Series | 2017 | 60/ep | 8.6 | One episode, Crime (short) |
| Minority Report <sub>tt0181689</sub> | Movie | 2002 | 145 | 7.6 | Sci-fi, Action, Crime, Mystery |
| Mishima: A Life in Four Chapters <sub>tt0089603</sub> | Movie | 1985 | 120 | 7.9 | Historical, Biopic, About Japan, Samurai |
| Mo' Better Blues <sub>tt0100168</sub> | Movie | 1990 | 130 | 6.7 | Masters, Music, Drama |
| Moneyball <sub>tt1210166</sub> | Movie | 2011 | 133 | 7.6 | Biopic |
| Monster (S) (A) <sub>tt0434706</sub> | TV Series | 2004 | 24/ep | 8.8 | Short episodes, Anime, Crime (short) |
| Monty Python and the Holy Grail <sub>tt0071853</sub> | Movie | 1975 | 91 | 8.1 | Top rated, Masters, Under 100 min, Fantasy, Comedy: classic, Easy watch |
| Moon Knight (S) <sub>tt10234724</sub> | TV Mini Series | 2022 | 50/ep | 7.3 | One episode, Adventure (short), Mini-series |
| More <sub>tt0064694</sub> | Movie | 1969 | 112 | 6.4 | Crime, Drama, European, Cult |
| Moses the Lawgiver (S) <sub>tt0072547</sub> | TV Mini Series | 1974 | 360/ep | 6.1 | Epics, Historical, Mini-series, Long episodes |
| Mulholland Drive <sub>tt0166924</sub> | Movie | 2001 | 147 | 7.9 | Masters, Crime, Mystery |
| My Left Foot <sub>tt0097937</sub> | Movie | 1989 | 103 | 7.8 | Biopic |
| Narc <sub>tt0272207</sub> | Movie | 2002 | 105 | 7.1 | My collection, Crime, Mystery |
| Nausicaä of the Valley of the Wind (A) <sub>tt0087544</sub> | Movie | 1984 | 117 | 8.0 | Top rated, Masters, Sci-fi, Anime film |
| Neo Tokyo (A) <sub>tt0185481</sub> | Movie | 1987 | 50 | 7.0 | Under-1h features, Adventure (short), Anime, Futuristic (short), Horror (short), Sci-fi, Horror, Anime film |
| Network <sub>tt0074958</sub> | Movie | 1976 | 121 | 8.0 | Top rated, Masters, Drama, Comedy: satire |
| Nightflyers (S) <sub>tt6903284</sub> | TV Series | 2018 | 60/ep | 5.9 | One episode, Space (short), Horror (short), Space, Low-rated |
| Nightmare Alley <sub>tt7740496</sub> | Movie | 2021 | 150 | 7.0 | Masters, Crime |
| Ninja Kamui (S) (A) <sub>tt28480255</sub> | TV Series | 2024 | 23/ep | 7.0 | Short episodes, Anime, Futuristic (short), Crime (short), Samurai, New |
| Nosferatu <sub>tt5040012</sub> | Movie | 2024 | 132 | 7.1 | Mystery, Horror, Fantasy, New |
| Notorious <sub>tt0038787</sub> | Movie | 1946 | 102 | 7.9 | Masters, Crime, Mystery, Drama, Early classic |
| O Lucky Man! <sub>tt0070464</sub> | Movie | 1973 | 178 | 7.6 | Music, Fantasy, Comedy: classic |
| Obi-Wan Kenobi (S) <sub>tt8466564</sub> | TV Mini Series | 2022 | 45/ep | 7.0 | One episode, Adventure (short), Futuristic (short), Mini-series |
| On the Silver Globe <sub>tt0093593</sub> | Movie | 1988 | 166 | 7.1 | Sci-fi, Space, Fantasy, European, Cult |
| Once Upon a Time in Mexico <sub>tt0285823</sub> | Movie | 2003 | 102 | 6.3 | Action, Crime, Western |
| Once Upon a Time There Was a Singing Blackbird <sub>tt0151035</sub> | Movie | 1970 | 85 | 7.6 | Masters, Music, Comedy: more |
| One + One (D) <sub>tt0063665</sub> | Movie | 1968 | 115 | 6.2 | Masters, Music, Documentary, Cult |
| One Hour Photo <sub>tt0265459</sub> | Movie | 2002 | 96 | 6.8 | Crime |
| One Hundred Years of Solitude (S) <sub>tt9892936</sub> | TV Series | 2024 | 60/ep | 8.3 | One episode, Historical (short), New |
| One Piece (S) <sub>tt11737520</sub> | TV Series | 2023 | 60/ep | 8.3 | One episode, Comedy (short), Adventure (short) |
| Orb: On the Movements of the Earth (S) (A) <sub>tt33044444</sub> | TV Series | 2024 | ~24/ep | 8.4 | Short episodes, Anime, Historical (short), Space (short), Space, New |
| Orpheus and Eurydice (A) <sub>tt0245336</sub> | Short | 1984 | 6 | 7.3 | Short films, Quick bites, Animation (short), Horror (short), Arthouse (short) |
| Ozark (S) <sub>tt5071412</sub> | TV Series | 2017 | 60/ep | 8.4 | One episode, Crime (short) |
| Pantheon (S) (A) <sub>tt11680642</sub> | TV Series | 2022 | 41/ep | 8.5 | One episode, Adventure (short), Animation (short), Futuristic (short), Tech |
| Paprika (A) <sub>tt0851578</sub> | Movie | 2006 | 90 | 7.7 | Masters, Under 100 min, Sci-fi, Anime film |
| Paranoia Agent (S) (A) <sub>tt0433722</sub> | TV Mini Series | 2004 | 25/ep | 7.9 | Short episodes, Anime, Horror (short), Mini-series |
| Paris, Texas <sub>tt0087884</sub> | Movie | 1984 | 145 | 8.0 | Top rated, Masters, Drama |
| Pastoral: To Die in the Country <sub>tt0071406</sub> | Movie | 1974 | 104 | 7.6 | Fantasy, Japanese, Cult |
| Pastorale (Pastorali) <sub>tt0124046</sub> | Movie | 1975 | 95 | 7.2 | Masters, Drama, Georgian |
| Paths of Glory <sub>tt0050825</sub> | Movie | 1957 | 88 | 8.4 | Top rated, Under 100 min, War, Historical, Early classic |
| Patlabor: The Movie (A) <sub>tt0100339</sub> | Movie | 1989 | 100 | 7.0 | Masters, Sci-fi, Anime film |
| Peace on Earth <sub>tt0008416</sub> | Movie | 1917 | 82 | 6.3 | War, European, Early classic |
| Persona <sub>tt0060827</sub> | Movie | 1966 | 83 | 8.0 | Top rated, Masters, Under 100 min, Crime, European |
| Pi <sub>tt0138704</sub> | Movie | 1998 | 84 | 7.3 | Sci-fi, Mystery, Horror, Tech, Cult |
| Pierrot le fou <sub>tt0059592</sub> | Movie | 1965 | 110 | 7.4 | Masters, Crime, Drama, European |
| Pink Floyd: The Wall <sub>tt0084503</sub> | Movie | 1982 | 95 | 8.0 | Top rated, Under 100 min, Music, Fantasy |
| Pirates of Silicon Valley <sub>tt0168122</sub> | TV Movie | 1999 | 95 | 7.2 | Historical, Biopic, Tech |
| Planet of the Apes <sub>tt0063442</sub> | Movie | 1968 | 112 | 8.0 | Top rated, Sci-fi, Space |
| Pluto (S) (A) <sub>tt26737616</sub> | TV Mini Series | 2023 | 62/ep | 8.1 | One episode, Anime, Futuristic (short), Mini-series |
| Ponyo (A) <sub>tt0876563</sub> | Movie | 2008 | 101 | 7.6 | Masters, Anime film, Comedy: animated, Easy watch |
| Possum <sub>tt6081670</sub> | Movie | 2018 | 85 | 5.8 | Mystery, Horror, Cult, Low-rated |
| Prisoners <sub>tt1392214</sub> | Movie | 2013 | 153 | 8.2 | Top rated, Crime, Mystery |
| Puparia (A) <sub>tt13680598</sub> | Short | 2020 | 3 | 7.4 | Short films, Quick bites, Anime |
| Ramayana: The Legend of Prince Rama (A) <sub>tt0259534</sub> | Movie | 1993 | 135 | 9.1 | Top rated, Anime film |
| Record of the Lodoss War (S) (A) <sub>tt0100044</sub> | TV Series | 1990 | 25/ep | 7.4 | Short episodes, Adventure (short), Anime |
| Redline (A) <sub>tt1483797</sub> | Movie | 2009 | 102 | 7.5 | Sci-fi, Anime film, Cult |
| Regression <sub>tt3319920</sub> | Movie | 2015 | 106 | 5.6 | Crime, Mystery, Low-rated |
| Rezo (A) (D) <sub>tt7526492</sub> | Movie | 2018 | 62 | 8.0 | Under-1h features, Comedy (short), Animation (short), Documentary (short), Arthouse (short), Top rated, Biopic, Animated film, Documentary, Comedy: more, Georgian |
| Ring of the Nibelungs <sub>tt0387541</sub> | TV Movie | 2004 | 184 | 6.6 | Epics, Action, Fantasy, European |
| Rise of Empires: Ottoman (S) (D) <sub>tt9244578</sub> | TV Series | 2020 | 45/ep | 8.0 | One episode, Historical (short), Documentary (short) |
| Robot Chicken (S) (A) <sub>tt0437745</sub> | TV Series | 2005 | 11/ep | 7.7 | Very short series, Quick bites, Comedy (short), Adventure (short), Animation (short), Futuristic (short) |
| Robot Dreams (A) <sub>tt13429870</sub> | Movie | 2023 | 103 | 7.6 | Animated film, Comedy: animated, European, Easy watch |
| Rock of Ages <sub>tt1336608</sub> | Movie | 2012 | 123 | 5.9 | Music, Drama, Comedy: feel-good, Low-rated |
| Rock Star <sub>tt0202470</sub> | Movie | 2001 | 105 | 6.3 | Music |
| Rogue One: A Star Wars Story <sub>tt3748528</sub> | Movie | 2016 | 133 | 7.8 | Sci-fi, Action |
| Rolling Loud <sub>tt33184695</sub> | Movie | 2026 | 95 | 5.4 | Comedy: feel-good, New, Low-rated |
| Roman Holiday <sub>tt0046250</sub> | Movie | 1953 | 118 | 8.0 | Top rated, Masters, Drama, Comedy: classic, Early classic, Easy watch |
| Room 8 <sub>tt2949338</sub> | Short | 2013 | 7 | 7.8 | Short films, Quick bites, Futuristic (short) |
| Rosencrantz & Guildenstern Are Dead <sub>tt0100519</sub> | Movie | 1990 | 117 | 7.3 | Comedy: absurd |
| Rurouni Kenshin (S) (A) <sub>tt0182629</sub> | TV Series | 1996 | 24/ep | 8.5 | Short episodes, Comedy (short), Adventure (short), Anime, Historical (short), Samurai |
| Rurouni Kenshin: Trust & Betrayal (S) (A) <sub>tt0203082</sub> | TV Mini Series | 1999 | 30/ep | 8.6 | Short episodes, Finishable, Adventure (short), Anime, Historical (short), Samurai, Mini-series |
| Russian Ark <sub>tt0318034</sub> | Movie | 2002 | 99 | 7.2 | Mystery, Historical, Fantasy, European |
| Sammas (A) <sub>tt1075394</sub> | Short | 1989 | 10 | 6.8 | Short films, Quick bites, Comedy (short), Animation (short), European |
| Samurai Fiction <sub>tt0170544</sub> | Movie | 1998 | 111 | 7.2 | Action, Historical, Comedy: absurd, Japanese, Samurai |
| Searching for Sugar Man (D) <sub>tt2125608</sub> | Movie | 2012 | 86 | 8.2 | Top rated, Under 100 min, Mystery, Biopic, Music, Documentary |
| Sense8 (S) <sub>tt2431438</sub> | TV Series | 2015 | 60/ep | 8.2 | One episode, Futuristic (short) |
| Severance (S) <sub>tt11280740</sub> | TV Series | 2022 | 50/ep | 8.6 | One episode, Futuristic (short) |
| Sex & Drugs & Rock & Roll (S) <sub>tt3594982</sub> | TV Series | 2015 | 21/ep | 7.1 | Short episodes, Comedy (short) |
| Sex, Drugs & Taxation <sub>tt2191400</sub> | Movie | 2013 | 110 | 6.5 | Biopic, European |
| Shakespeare in Love <sub>tt0138097</sub> | Movie | 1998 | 123 | 7.1 | Historical, Drama, Comedy: feel-good |
| Shallow Grave <sub>tt0111149</sub> | Movie | 1994 | 89 | 7.2 | Crime |
| Shigurui: Death Frenzy (S) (A) <sub>tt1233119</sub> | TV Mini Series | 2007 | 24/ep | 7.6 | Short episodes, Anime, Historical (short), Samurai, Mini-series |
| Short Cuts <sub>tt0108122</sub> | Movie | 1993 | 188 | 7.6 | Epics, Comedy: classic |
| Shutter <sub>tt0482599</sub> | Movie | 2008 | 85 | 5.2 | Mystery, Horror, About Japan, Low-rated |
| Sigur Rós: Inni (D) <sub>tt2011232</sub> | Movie | 2011 | 74 | 7.8 | 66–80 min, Under 100 min, Music, Documentary |
| Silo (S) <sub>tt14688458</sub> | TV Series | 2023 | 49/ep | 8.1 | One episode, Adventure (short), Futuristic (short) |
| Sinners <sub>tt31193180</sub> | Movie | 2025 | 137 | 7.5 | Horror, New |
| Slaughterhouse-Five <sub>tt0069280</sub> | Movie | 1972 | 104 | 6.8 | Sci-fi, War, Comedy: absurd |
| Sleep with Me <sub>tt0111218</sub> | Movie | 1994 | 86 | 5.7 | Drama, Comedy: feel-good, Low-rated |
| Solaris <sub>tt0069293</sub> | Movie | 1972 | 167 | 7.9 | Masters, Sci-fi, Space, Mystery, European |
| Solo Leveling (S) (A) <sub>tt21209876</sub> | TV Series | 2024 | 23/ep | 8.5 | Short episodes, Adventure (short), Anime, New |
| Song of the Sea (A) <sub>tt1865505</sub> | Movie | 2014 | 93 | 8.0 | Top rated, Masters, Under 100 min, Animated film, European, Easy watch |
| Sound of Metal <sub>tt5363618</sub> | Movie | 2019 | 120 | 7.7 | Music |
| Space Station 76 <sub>tt2369317</sub> | Movie | 2014 | 93 | 4.9 | Sci-fi, Space, Comedy: absurd, Low-rated |
| Spellbound <sub>tt0038109</sub> | Movie | 1945 | 111 | 7.5 | Masters, Crime, Mystery, Drama, Early classic |
| Spicy City (S) (A) <sub>tt0149524</sub> | TV Mini Series | 1997 | ~22/ep | 6.6 | Short episodes, Adventure (short), Animation (short), Futuristic (short), Crime (short), Cult, 18+ erotic, Mini-series |
| Spider <sub>tt0278731</sub> | Movie | 2002 | 98 | 6.7 | Masters, Crime, Mystery |
| Splinter Cell: Deathwatch (S) (A) <sub>tt12809802</sub> | TV Series | 2025 | 25/ep | 6.8 | Short episodes, Adventure (short), Animation (short), Futuristic (short), New |
| Staged (S) <sub>tt12369754</sub> | TV Series | 2020 | 22/ep | 8.5 | Short episodes, Comedy (short), Easy watch |
| Stalker <sub>tt0079944</sub> | Movie | 1979 | 162 | 8.0 | Top rated, Masters, Sci-fi, European |
| Stand by Me <sub>tt0092005</sub> | Movie | 1986 | 89 | 8.1 | Top rated, Masters, Under 100 min, Drama, Easy watch |
| Star Trek <sub>tt0796366</sub> | Movie | 2009 | 127 | 7.9 | Sci-fi, Space, Action, Easy watch |
| Star vs. the Forces of Evil (S) (A) <sub>tt2758770</sub> | TV Series | 2015 | 22/ep | 7.8 | Short episodes, Comedy (short), Adventure (short), Animation (short), Futuristic (short) |
| Stargate <sub>tt0111282</sub> | Movie | 1994 | 121 | 7.0 | Masters, Sci-fi, Space, Action, Easy watch |
| Stealing Beauty <sub>tt0117737</sub> | Movie | 1996 | 118 | 6.5 | Mystery, Drama, 18+ erotic |
| Steppenwolf <sub>tt0072206</sub> | Movie | 1974 | 107 | 6.0 | Drama, Cult |
| Steve Jobs <sub>tt2080374</sub> | Movie | 2015 | 122 | 7.2 | Biopic, Tech |
| Stripes <sub>tt0083131</sub> | Movie | 1981 | 106 | 6.8 | War, Comedy: classic, Easy watch |
| Succession (S) <sub>tt7660850</sub> | TV Series | 2018 | 60/ep | 8.8 | One episode, Comedy (short) |
| Superjail! (S) (A) <sub>tt1031283</sub> | TV Series | 2007 | 10/ep | 7.7 | Very short series, Quick bites, Comedy (short), Animation (short), Crime (short), Horror (short), Cult |
| Swordfish <sub>tt0244244</sub> | Movie | 2001 | 99 | 6.5 | My collection, Action, Crime, Tech |
| Talk to Her <sub>tt0287467</sub> | Movie | 2002 | 112 | 7.9 | Mystery, Drama, European |
| Tenet <sub>tt6723592</sub> | Movie | 2020 | 150 | 7.3 | Sci-fi, Action, Crime |
| Tetri bairagebi (White Flags) <sub>tt0848477</sub> | Movie | 1990 | 168 | 8.6 | Top rated, Drama, Georgian |
| Tetsuo: The Iron Man <sub>tt0096251</sub> | Movie | 1989 | 67 | 6.9 | 66–80 min, Sci-fi, Horror, Japanese, Cult |
| That Thing You Do! <sub>tt0117887</sub> | Movie | 1996 | 108 | 7.0 | Music, Comedy: feel-good, Easy watch |
| The 400 Blows <sub>tt0053198</sub> | Movie | 1959 | 99 | 8.0 | Top rated, Under 100 min, Crime, European, Early classic |
| The Abyss <sub>tt0096754</sub> | Movie | 1989 | 140 | 7.5 | Sci-fi, Crime, Mystery |
| The Adventures of Baron Munchausen <sub>tt0096764</sub> | Movie | 1988 | 126 | 7.1 | Masters, Fantasy, Comedy: absurd |
| The Adventures of Papyrus (S) (A) <sub>tt0416401</sub> | TV Series | 1998 | 22/ep | 6.7 | Short episodes, Adventure (short), Animation (short) |
| The Age of Innocence <sub>tt0106226</sub> | Movie | 1993 | 139 | 7.2 | Masters, Drama |
| The Amazing Screw-On Head (A) <sub>tt0468445</sub> | TV Movie | 2005 | 22 | 7.7 | Short films, Comedy (short), Adventure (short), Animation (short), Futuristic (short), Horror (short) |
| The Artist <sub>tt1655442</sub> | Movie | 2011 | 100 | 7.8 | Under 100 min, Drama, Comedy: classic, European |
| The Audition <sub>tt4016250</sub> | Short | 2015 | 16 | 6.6 | Short films, Comedy (short) |
| The Bad Sleep Well <sub>tt0054460</sub> | Movie | 1960 | 151 | 7.9 | Masters, Crime, Japanese |
| The Ballad of Narayama <sub>tt0084390</sub> | Movie | 1983 | 130 | 7.8 | Mystery, Japanese |
| The Billion Dollar Code (S) <sub>tt15392100</sub> | TV Mini Series | 2021 | 60/ep | 7.9 | One episode, Historical (short), Crime (short), Tech, Mini-series |
| The Blood of a Poet <sub>tt0021331</sub> | Movie | 1932 | 55 | 7.2 | Under-1h features, Arthouse (short), Mystery, Fantasy, European, Early classic |
| The Breakfast Club <sub>tt0088847</sub> | Movie | 1985 | 97 | 7.8 | Under 100 min, Comedy: classic, Easy watch |
| The Brothers Grimm <sub>tt0355295</sub> | Movie | 2005 | 118 | 5.9 | Masters, Action, Mystery, Horror, Fantasy, Comedy: absurd, Low-rated |
| The Buddy Holly Story <sub>tt0077280</sub> | Movie | 1978 | 114 | 7.2 | Biopic, Music |
| The Cat Returns (A) <sub>tt0347618</sub> | Movie | 2002 | 75 | 7.1 | 66–80 min, Drama, Anime film, Comedy: animated, Easy watch |
| The Cell <sub>tt0209958</sub> | Movie | 2000 | 107 | 6.4 | Sci-fi, Horror |
| The City of Lost Children <sub>tt0112682</sub> | Movie | 1995 | 112 | 7.4 | Sci-fi, Fantasy, European |
| The Color of Pomegranates <sub>tt0063555</sub> | Movie | 1969 | 79 | 7.5 | 66–80 min, Historical, Biopic, Music, European |
| The Counselor <sub>tt2193215</sub> | Movie | 2013 | 117 | 5.4 | Masters, Action, Crime, Mystery, Low-rated |
| The Count of Monte Cristo <sub>tt26446278</sub> | Movie | 2024 | 178 | 7.6 | Action, Crime, Historical, Drama, European, New |
| The Crabs (A) <sub>tt1945126</sub> | Short | 1976 | 12 | 7.2 | Short films, Quick bites, Animation (short), Futuristic (short), Horror (short), European |
| The Creator <sub>tt11858890</sub> | Movie | 2023 | 133 | 6.7 | Sci-fi, Action, Crime |
| The Darjeeling Limited <sub>tt0838221</sub> | Movie | 2007 | 91 | 7.2 | Masters, Comedy: absurd, Easy watch |
| The Day of the Jackal <sub>tt0069947</sub> | Movie | 1973 | 143 | 7.8 | Crime |
| The Day the Earth Stood Still <sub>tt0970416</sub> | Movie | 2008 | 104 | 5.5 | Sci-fi, Space, Crime, Low-rated |
| The Death of Dick Long <sub>tt9356952</sub> | Movie | 2019 | 100 | 6.4 | Crime, Comedy: dark |
| The Devil's Backbone <sub>tt0256009</sub> | Movie | 2001 | 106 | 7.3 | Masters, Horror, European |
| The Eagle <sub>tt1034389</sub> | Movie | 2011 | 114 | 6.2 | Action, Historical |
| The Edge <sub>tt0119051</sub> | Movie | 1997 | 117 | 7.0 | Action, Crime |
| The Elephant Man <sub>tt0080678</sub> | Movie | 1980 | 124 | 8.2 | Top rated, Masters, Historical, Biopic |
| The Endless <sub>tt3986820</sub> | Movie | 2017 | 111 | 6.5 | Sci-fi, Mystery, Horror, Cult |
| The Fall <sub>tt0460791</sub> | Movie | 2006 | 117 | 7.8 | Fantasy |
| The Fighter <sub>tt0964517</sub> | Movie | 2010 | 116 | 7.8 | Action, Biopic |
| The Fourth Dimension <sub>tt2006791</sub> | Movie | 2012 | 105 | 5.9 | Comedy: absurd, Cult, Low-rated |
| The Girl from the Other Side (A) <sub>tt14228078</sub> | Movie | 2022 | 70 | 6.8 | 66–80 min, Anime film |
| The Gunfighter <sub>tt0042531</sub> | Movie | 1950 | 85 | 7.7 | Under 100 min, Western, Early classic |
| The Holy Mountain <sub>tt0071615</sub> | Movie | 1973 | 114 | 7.7 | Masters, Fantasy, Cult |
| The Hot Spot <sub>tt0099797</sub> | Movie | 1990 | 130 | 6.4 | Crime, Drama, 18+ erotic |
| The Human Condition I <sub>tt0053114</sub> | Movie | 1959 | 208 | 8.5 | Top rated, Masters, Epics, War, Historical, Japanese, Early classic |
| The Internet's Own Boy (Aaron Swartz) (D) <sub>tt3268458</sub> | Movie | 2014 | 105 | 8.0 | Top rated, Crime, Biopic, Tech, Documentary |
| The Irishman <sub>tt1302006</sub> | Movie | 2019 | 209 | 7.8 | Masters, Epics, Crime, Historical, Biopic |
| The King of Comedy <sub>tt0085794</sub> | Movie | 1982 | 109 | 7.8 | Masters, Crime, Comedy: satire |
| The Last Emperor <sub>tt0093389</sub> | Movie | 1987 | 163 | 7.7 | Historical, Biopic |
| The Lawnmower Man <sub>tt0104692</sub> | Movie | 1992 | 108 | 5.5 | Sci-fi, Horror, Tech, Cult, Low-rated |
| The Laws of the Sun (A) <sub>tt5183240</sub> | Movie | 2000 | 104 | 6.6 | Anime film |
| The Leftovers (S) <sub>tt2699128</sub> | TV Series | 2014 | 60/ep | 8.3 | One episode, Crime (short) |
| The Limits of Control <sub>tt1135092</sub> | Movie | 2009 | 116 | 6.2 | Crime, Mystery |
| The Little Prince (A) <sub>tt1754656</sub> | Movie | 2015 | 108 | 7.6 | Sci-fi, Animated film, Comedy: animated, European, Easy watch |
| The Lives of Others <sub>tt0405094</sub> | Movie | 2006 | 137 | 8.4 | Top rated, Crime, Mystery, European |
| The Lord of the Rings (A) <sub>tt0077869</sub> | Movie | 1978 | 132 | 6.2 | Masters, Animated film |
| The Man from Earth <sub>tt0756683</sub> | Movie | 2007 | 87 | 7.8 | Under 100 min, Sci-fi, Mystery, Fantasy, Cult |
| The Man in the High Castle (S) <sub>tt1740299</sub> | TV Series | 2015 | 60/ep | 7.9 | One episode, Historical (short), Futuristic (short) |
| The Man Who Knew Infinity <sub>tt0787524</sub> | Movie | 2015 | 108 | 7.2 | Biopic, Tech |
| The Midnight Gospel (S) (A) <sub>tt11639414</sub> | TV Series | 2020 | 23/ep | 8.2 | Short episodes, Comedy (short), Adventure (short), Animation (short), Futuristic (short) |
| The Mirror <sub>tt0072443</sub> | Movie | 1975 | 107 | 7.9 | Masters, Biopic, European |
| The Ninth Gate <sub>tt0142688</sub> | Movie | 1999 | 133 | 6.7 | Crime, Mystery |
| The Onion Movie <sub>tt0392878</sub> | Movie | 2008 | 86 | 6.2 | Comedy: satire |
| The Orville (S) <sub>tt5691552</sub> | TV Series | 2017 | 45/ep | 8.0 | One episode, Comedy (short), Adventure (short), Space (short), Space |
| The Pillow Book <sub>tt0114134</sub> | Movie | 1996 | 126 | 6.5 | Drama, Cult, 18+ erotic |
| The Plague Dogs (A) <sub>tt0084509</sub> | Movie | 1982 | 103 | 7.7 | Animated film |
| The Platform 2 <sub>tt27729779</sub> | Movie | 2024 | 99 | 4.9 | Sci-fi, Horror, European, New, Low-rated |
| The Playlist (S) <sub>tt11564258</sub> | TV Mini Series | 2022 | 50/ep | 7.4 | One episode, Historical (short), Tech, Mini-series |
| The Polar Express (A) <sub>tt0338348</sub> | Movie | 2004 | 100 | 6.6 | Music, Animated film |
| The Prophecy <sub>tt0114194</sub> | Movie | 1995 | 98 | 6.4 | Action, Mystery, Horror, Fantasy |
| The Red Turtle (A) <sub>tt3666024</sub> | Movie | 2016 | 80 | 7.5 | 66–80 min, Drama, Animated film, European |
| The Return <sub>tt19861162</sub> | Movie | 2024 | 116 | 6.3 | Historical, New |
| The Right Stuff <sub>tt0086197</sub> | Movie | 1983 | 193 | 7.8 | Epics, Historical, Biopic |
| The Rutles: All You Need Is Cash <sub>tt0077147</sub> | TV Movie | 1978 | 76 | 7.3 | 66–80 min, Music, Comedy: satire |
| The Sacrifice <sub>tt0091670</sub> | Movie | 1986 | 149 | 7.8 | Masters, Drama, European |
| The Science of Sleep <sub>tt0354899</sub> | Movie | 2006 | 105 | 7.2 | Drama, Fantasy, Comedy: absurd, European |
| The Secret Life of Walter Mitty <sub>tt0359950</sub> | Movie | 2013 | 114 | 7.3 | Drama, Fantasy, Comedy: feel-good, Easy watch |
| The Secret of Kells (A) <sub>tt0485601</sub> | Movie | 2009 | 75 | 7.5 | 66–80 min, Masters, Animated film, European |
| The Spy (S) <sub>tt5952634</sub> | TV Mini Series | 2019 | 60/ep | 7.9 | One episode, Historical (short), Crime (short), Mini-series |
| The Studio (S) <sub>tt23649128</sub> | TV Series | 2025 | 30/ep | 8.0 | Short episodes, Comedy (short), Easy watch, New |
| The Summit of the Gods (A) <sub>tt7014378</sub> | Movie | 2021 | 95 | 7.5 | Animated film, European |
| The Tale of The Princess Kaguya (A) <sub>tt2576852</sub> | Movie | 2013 | 137 | 8.0 | Top rated, Masters, Drama, Anime film |
| The Thomas Crown Affair <sub>tt0063688</sub> | Movie | 1968 | 102 | 6.9 | Crime, Drama |
| The Tragedy of Man (A) <sub>tt0176694</sub> | Movie | 2011 | 166 | 7.9 | Sci-fi, Historical, Animated film, European |
| The Tree of Life <sub>tt0478304</sub> | Movie | 2011 | 139 | 6.8 | Fantasy |
| The Trial <sub>tt0057427</sub> | Movie | 1962 | 119 | 7.6 | Crime, Mystery, European |
| The Unbearable Lightness of Being <sub>tt0096332</sub> | Movie | 1988 | 171 | 7.2 | Drama, 18+ erotic |
| The Verdict <sub>tt0084855</sub> | Movie | 1982 | 129 | 7.7 | Masters, Drama |
| The Way of the Gun <sub>tt0202677</sub> | Movie | 2000 | 119 | 6.6 | Action, Crime |
| The Wind Rises (A) <sub>tt2013293</sub> | Movie | 2013 | 126 | 7.8 | Masters, War, Historical, Biopic, Drama, Anime film |
| The Wire (S) <sub>tt0306414</sub> | TV Series | 2002 | 60/ep | 9.3 | One episode, Crime (short) |
| The X-Files (S) <sub>tt0106179</sub> | TV Series | 1993 | 45/ep | 8.6 | One episode, Adventure (short), Futuristic (short), Crime (short) |
| There Will Come Soft Rains (A) <sub>tt0982856</sub> | Short | 1984 | 10 | 7.5 | Short films, Quick bites, Animation (short), Futuristic (short), Horror (short), European |
| This Boy's Life <sub>tt0108330</sub> | Movie | 1993 | 115 | 7.2 | Biopic |
| This Is 40 <sub>tt1758830</sub> | Movie | 2012 | 134 | 6.2 | Drama, Comedy: feel-good |
| This Is Spinal Tap <sub>tt0088258</sub> | Movie | 1984 | 82 | 7.9 | Masters, Under 100 min, Music, Comedy: classic, Comedy: satire, Easy watch |
| ¡Three Amigos! <sub>tt0092086</sub> | Movie | 1986 | 104 | 6.5 | Comedy: classic, Western, Easy watch |
| THX 1138 <sub>tt0066434</sub> | Movie | 1971 | 86 | 6.6 | Sci-fi, Crime, Cult |
| To Die For <sub>tt0114681</sub> | Movie | 1995 | 106 | 6.8 | Crime, Comedy: dark |
| To Kill a Mockingbird <sub>tt0056592</sub> | Movie | 1962 | 129 | 8.2 | Top rated, Crime |
| Tokyo Godfathers (A) <sub>tt0388473</sub> | Movie | 2003 | 92 | 7.8 | Masters, Under 100 min, Animated film, Comedy: more |
| Tomorrowland <sub>tt1964418</sub> | Movie | 2015 | 130 | 6.4 | Sci-fi, Action, Mystery, Fantasy |
| Tonite Let's All Make Love in London (D) <sub>tt0062379</sub> | Movie | 1967 | 70 | 6.9 | 66–80 min, Music, Documentary, Cult |
| Too Old to Die Young (S) <sub>tt6517320</sub> | TV Mini Series | 2019 | 76/ep | 7.3 | Mini-series, Long episodes |
| Triangle of Sadness <sub>tt7322224</sub> | Movie | 2022 | 147 | 7.2 | Comedy: satire, European |
| Trigun (S) (A) <sub>tt0251439</sub> | TV Series | 1998 | 24/ep | 8.2 | Short episodes, Comedy (short), Adventure (short), Anime, Space (short), Space, Western |
| True Romance <sub>tt0108399</sub> | Movie | 1993 | 119 | 7.9 | Crime, Drama |
| Twelve O'Clock High <sub>tt0041996</sub> | Movie | 1949 | 132 | 7.7 | War, Historical, Early classic |
| Twilight Q (S) (A) <sub>tt1262969</sub> | TV Mini Series | 1987 | 30/ep | 6.7 | Short episodes, Finishable, Anime, Futuristic (short), Mini-series |
| Two for the Money <sub>tt0417217</sub> | Movie | 2005 | 122 | 6.3 | Crime |
| Under the Silver Lake <sub>tt5691670</sub> | Movie | 2018 | 139 | 6.5 | Crime, Mystery, Cult |
| Undone (S) (A) <sub>tt8101850</sub> | TV Series | 2019 | 30/ep | 8.2 | Short episodes, Animation (short), Futuristic (short) |
| Unlawful Entry <sub>tt0105699</sub> | Movie | 1992 | 111 | 6.4 | Crime |
| Upload (S) <sub>tt7826376</sub> | TV Series | 2020 | 30/ep | 7.7 | Short episodes, Comedy (short), Futuristic (short), Tech, Easy watch |
| Uzumaki (S) (A) <sub>tt10905902</sub> | TV Mini Series | 2024 | 25/ep | 6.4 | Short episodes, Finishable, Anime, Horror (short), New, Mini-series |
| Vacation Friends <sub>tt3626476</sub> | Movie | 2021 | 103 | 6.3 | Comedy: feel-good, Easy watch |
| Vampire's Kiss <sub>tt0098577</sub> | Movie | 1988 | 103 | 6.1 | Horror, Fantasy, Comedy: absurd, Cult |
| Vertigo <sub>tt0052357</sub> | Movie | 1958 | 128 | 8.2 | Top rated, Masters, Crime, Mystery, Drama, Early classic |
| Vesper <sub>tt20225374</sub> | Movie | 2022 | 114 | 6.0 | Sci-fi, Crime, European |
| Vice <sub>tt6266538</sub> | Movie | 2018 | 132 | 7.2 | Historical, Biopic, Comedy: satire |
| Videodrome <sub>tt0086541</sub> | Movie | 1983 | 87 | 7.1 | Masters, Sci-fi, Horror, Tech, Cult |
| Wag the Dog <sub>tt0120885</sub> | Movie | 1997 | 97 | 7.1 | Comedy: satire |
| Waking Life (A) <sub>tt0243017</sub> | Movie | 2001 | 99 | 7.6 | Animated film |
| Walk the Line <sub>tt0358273</sub> | Movie | 2005 | 136 | 7.8 | Biopic, Music, Drama |
| Waltz with Bashir (A) (D) <sub>tt1185616</sub> | Movie | 2008 | 90 | 8.0 | Top rated, Under 100 min, War, Historical, Biopic, Animated film, Documentary |
| War and Peace <sub>tt0063794</sub> | Movie | 1965 | 373 | 8.3 | Top rated, Epics, War, Historical, Drama, European |
| War Horse <sub>tt1568911</sub> | Movie | 2011 | 146 | 7.2 | War, Historical |
| WarGames <sub>tt0086567</sub> | Movie | 1983 | 114 | 7.1 | Sci-fi, Action, Crime, Tech |
| Watership Down (A) <sub>tt0078480</sub> | Movie | 1978 | 92 | 7.5 | Animated film |
| Werwulf <sub>tt35514120</sub> | Movie | 2026 | 120 | — | Horror, New |
| Where the Buffalo Roam <sub>tt0081748</sub> | Movie | 1980 | 99 | 6.5 | Biopic, Comedy: absurd, Cult |
| Wild Strawberries <sub>tt0050986</sub> | Movie | 1957 | 92 | 8.1 | Top rated, Masters, Under 100 min, Drama, European, Early classic |
| Wings of Desire <sub>tt0093191</sub> | Movie | 1987 | 128 | 7.9 | Masters, Drama, Fantasy, European |
| Wizards (A) <sub>tt0076929</sub> | Movie | 1977 | 80 | 6.3 | 66–80 min, Masters, Sci-fi, Animated film, Cult |
| Wolf <sub>tt0111742</sub> | Movie | 1994 | 125 | 6.3 | Horror, Drama |
| Yellowstone (S) <sub>tt4236770</sub> | TV Series | 2018 | 60/ep | 8.6 | One episode, Other (short), Western |
| Zero (A) <sub>tt1549172</sub> | Short | 2010 | 13 | 7.3 | Short films, Quick bites, Animation (short) |
| Zero Day (S) <sub>tt23872886</sub> | TV Mini Series | 2025 | 50/ep | 7.0 | One episode, Crime (short), Tech, New, Mini-series |

---

<a id="part-9-top-picks"></a>

# 💡 Part 9: Top picks

[↑ Back to contents](#contents)

- **Comedy, under an hour:** Staged (S) (8.5, 22/ep) or The Studio (S) (8.0, 30/ep). Two episodes fit in an hour.
- **Dark and intense, under an hour:** Monster (S) (A) (8.8, 24/ep), Berserk (S) (A) (8.8, 23/ep) or Castlevania (S) (A) (8.3, 23/ep).
- **Something you can finish completely:** Rurouni Kenshin: Trust & Betrayal (S) (A) (8.6, 30/ep) or Paranoia Agent (S) (A) (7.9, 25/ep).
- **Short films in one hour:** La Jetée (8.2, 28), 8 Minutes (8.7, 13) and Room 8 (7.8, 7).
- **Newly added, for a free evening:** Good Will Hunting (8.4, 126), Dog Day Afternoon (8.0, 125), Tokyo Godfathers (A) (7.8, 92) or Walk the Line (7.8, 136).
- **A great film under 100 minutes:** Grave of the Fireflies (A) (8.5, 88), Paths of Glory (8.4, 88), Persona (8.0, 83) or Falling Leaves (Giorgobistve) (7.6, 91).
- **A masterpiece when you have 3 hours:** Solaris (7.9, 167), Stalker (8.0, 162), La Dolce Vita (8.0, 174) or The Human Condition I (8.5, 208).
