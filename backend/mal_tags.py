DEMOGRAPHIC_IDS = {
    15,  # Kids
    25,  # Shoujo
    27,  # Shounen
    42,  # Seinen
    43,  # Josei
}

GENRE_IDS = {
    1,   # Action
    2,   # Adventure
    4,   # Comedy
    5,   # Avant Garde
    7,   # Mystery
    8,   # Drama
    9,   # Ecchi
    10,  # Fantasy
    12,  # Hentai
    14,  # Horror
    22,  # Romance
    24,  # Sci-Fi
    26,  # Girls Love
    28,  # Boys Love
    30,  # Sports
    36,  # Slice of Life
    37,  # Supernatural
    41,  # Suspense
    46,  # Award Winning
    47,  # Gourmet
    49,  # Erotica
}

RATING_MAP = {
    "g": "G - All Ages",
    "pg": "PG - Children",
    "pg-13": "PG-13 - Teens 13 or Older",
    "r": "R - 17+",
    "r+": "R+ - Mild Nudity",
    "rx": "RX - Hentai",
}

def split_mal_tags(raw_genre: list[dict] | None) -> tuple[list[dict], list[dict]]:
    genre, themes, demographic = [], [], []
    for tag in raw_genre or []:
        item = {"mal_id": int(tag["id"]), "name": tag["name"]}
        if item["mal_id"] in DEMOGRAPHIC_IDS:
            demographic.append(item)
        elif item["mal_id"] in GENRE_IDS:
            genre.append(item)
        else:
            themes.append(item)
    return genre, themes, demographic