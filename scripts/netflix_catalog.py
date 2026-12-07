"""Summarize a local copy of the eleven-column Netflix catalog used in the 2021 notebook."""
import argparse
import csv
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re


COLUMNS = ("Show_Id", "Category", "Title", "Director", "Cast", "Country", "Release_Date",
           "Rating", "Duration", "Type", "Description")


def read_catalog(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if len(reader.fieldnames or ()) != len(COLUMNS) or set(reader.fieldnames) != set(COLUMNS):
            raise ValueError("Expected the columns listed in scripts/netflix_catalog.py")
        unique = {}
        total = 0
        for line, row in enumerate(reader, 2):
            if None in row or any(row[key] is None for key in COLUMNS):
                raise ValueError(f"Unexpected number of fields at CSV row {line}")
            total += 1
            unique.setdefault(tuple(row[key] for key in COLUMNS), row)
    return total, list(unique.values())


def items(value):
    return [entry.strip() for entry in value.split(",") if entry.strip()]


def summarize(rows):
    counts, dates, directors, countries = Counter(), Counter(), Counter(), Counter()
    missing = {k: sum(not r[k].strip() for r in rows) for k in COLUMNS}
    queries = Counter(dict.fromkeys(("house_of_cards_exact_titles", "tom_cruise_cast_titles", "uk_comedy_movies",
                                      "india_tv_shows", "canada_tv14_movies", "r_tv_shows_after_2018",
                                      "movies_in_2010", "drama_movies_or_kids_tv_shows"), 0))
    minutes, seasons = [], []
    for row in rows:
        category = row["Category"].strip()
        counts[category] += 1
        raw_date = row["Release_Date"].strip()
        year = datetime.strptime(raw_date, "%B %d, %Y").year if raw_date else None
        if year is not None:
            dates[year] += 1
        directors.update(set(items(row["Director"])))
        genre = {x.casefold() for x in items(row["Type"])}
        country = set(items(row["Country"]))
        if category == "TV Show":
            countries.update(country)
        movie, show = category == "Movie", category == "TV Show"
        queries["house_of_cards_exact_titles"] += row["Title"].strip().casefold() == "house of cards"
        queries["tom_cruise_cast_titles"] += "tom cruise" in {x.casefold() for x in items(row["Cast"])}
        queries["uk_comedy_movies"] += movie and "United Kingdom" in country and "comedies" in genre
        queries["india_tv_shows"] += show and "India" in country
        queries["canada_tv14_movies"] += movie and row["Rating"] == "TV-14" and "Canada" in country
        queries["r_tv_shows_after_2018"] += show and row["Rating"] == "R" and year is not None and year > 2018
        queries["movies_in_2010"] += movie and year == 2010
        queries["drama_movies_or_kids_tv_shows"] += (movie and "dramas" in genre) or (show and "kids' tv" in genre)
        duration = row["Duration"].strip()
        if duration:
            match = re.fullmatch(r"(\d+)\s+(min|seasons?)", duration, flags=re.IGNORECASE)
            if not match or (movie and match[2].lower() != "min") or (show and not match[2].lower().startswith("season")):
                raise ValueError(f"Unexpected {category} duration {duration!r}")
            if movie:
                minutes.append(int(match[1]))
            elif show:
                seasons.append(int(match[1]))
    return {"categories": dict(counts), "years_in_date_field": dict(sorted(dates.items())),
            "missing_values": missing, "matching_titles": dict(queries),
            "top_directors_by_credited_titles": sorted(directors.items(), key=lambda kv: (-kv[1],kv[0]))[:10],
            "tv_country_credits": sorted(countries.items(), key=lambda kv: (-kv[1],kv[0]))[:10],
            "maximum_movie_minutes": max(minutes, default=None), "maximum_tv_seasons": max(seasons, default=None)}


def analyze(path):
    total, rows = read_catalog(path)
    return {"source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "input_rows": total,
            "duplicate_rows": total-len(rows), "distinct_rows": len(rows), **summarize(rows)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="Path to the eleven-column catalog CSV")
    args = parser.parse_args()
    print(json.dumps(analyze(args.csv), ensure_ascii=True, indent=2))
