import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from netflix_catalog import COLUMNS, analyze, summarize


def record(**changes):
    row = {column: "" for column in COLUMNS}
    row.update(changes)
    return row


class CatalogChecks(unittest.TestCase):
    def test_durations_and_multi_value_queries_are_unit_aware(self):
        shows = [
            record(Category="Movie", Title="House of Cards", Cast="A. Actor, Tom Cruise",
                   Type="Dramas, Comedies", Duration="312 min", Country="Canada, United Kingdom", Rating="TV-14"),
            record(Category="TV Show", Duration="16 Seasons", Country="India, United Kingdom",
                   Type="Kids' TV", Rating="R", Release_Date=" January 1, 2020"),
            record(Category="Movie", Duration="99 min", Cast="Tom Cruiseman"),
        ]
        result = summarize(shows)
        self.assertEqual(result["maximum_movie_minutes"],312)
        self.assertEqual(result["maximum_tv_seasons"],16)
        self.assertEqual(result["matching_titles"]["tom_cruise_cast_titles"],1)
        self.assertEqual(result["matching_titles"]["uk_comedy_movies"],1)
        self.assertEqual(result["matching_titles"]["drama_movies_or_kids_tv_shows"],2)
        self.assertEqual(result["matching_titles"]["r_tv_shows_after_2018"],1)

    def test_full_row_duplicates_and_empty_catalog(self):
        with TemporaryDirectory() as folder:
            path = Path(folder)/"catalog.csv"
            movie = record(Show_Id="s1", Category="Movie", Duration="95 min")
            with path.open("w", newline="", encoding="utf-8-sig") as stream:
                writer = csv.DictWriter(stream, fieldnames=COLUMNS)
                writer.writeheader()
                writer.writerows([movie, movie, dict(movie,Title="Different")])
            result = analyze(path)
        self.assertEqual((result["input_rows"],result["duplicate_rows"],result["distinct_rows"]),(3,1,2))
        self.assertIsNone(summarize([])["maximum_tv_seasons"])

    def test_category_unit_mismatch_fails(self):
        with self.assertRaisesRegex(ValueError,"duration"):
            summarize([record(Category="Movie",Duration="16 Seasons")])


if __name__ == "__main__":
    unittest.main()
