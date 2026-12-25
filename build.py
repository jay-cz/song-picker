"""Build docs/index.html from songs.csv and template.html.

Run: python3 build.py   (GitHub also runs it whenever songs.csv changes)
"""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
REQUIRED = ["Lang", "Autor", "Name", "Genre", "Capo", "Chords", "Youtube", "Misc", "Tagged by"]


def main():
    with open(HERE / "songs.csv", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"songs.csv is missing these columns: {', '.join(missing)}")
        songs = []
        for row in reader:
            if None in row or None in row.values():
                sys.exit(
                    f"songs.csv line {reader.line_num}: wrong number of columns. "
                    'A value that contains a comma needs "quotes" around it.'
                )
            song = {c: row[c].strip() for c in REQUIRED}
            if not any(song.values()):
                continue
            if not song["Name"]:
                sys.exit(f"songs.csv line {reader.line_num}: the song has no Name.")
            songs.append(song)

    # "<" is escaped so that no cell can close the <script> tag.
    data = json.dumps(songs, ensure_ascii=False).replace("<", "\\u003c")
    template = (HERE / "template.html").read_text(encoding="utf-8")
    (HERE / "docs" / "index.html").write_text(
        template.replace("/*SONGS*/[]", data), encoding="utf-8"
    )
    print(f"Built docs/index.html with {len(songs)} songs")


if __name__ == "__main__":
    main()
