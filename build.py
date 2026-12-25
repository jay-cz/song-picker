"""Build docs/index.html from songs.csv and template.html.

Run: python3 build.py   (GitHub also runs it whenever songs.csv changes)
"""
import base64
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
REQUIRED = ["Lang", "Autor", "Name", "Genre", "Capo", "Chords", "Youtube", "Misc", "Tagged by"]

# Fonts are stored inside the page so that it also works as a single downloaded file.
FONTS = [
    ("Bricolage", "200 800", "bricolage"),
    ("Young Serif", "400", "young-serif"),
]


def font_css():
    css = []
    for family, weight, name in FONTS:
        for part, chars in (("latin-ext", "U+0100-02FF,U+1E00-1EFF"), ("latin", "U+0000-00FF,U+2000-206F")):
            data = base64.b64encode((HERE / "fonts" / f"{name}-{part}.woff2").read_bytes()).decode()
            css.append(
                f'@font-face{{font-family:"{family}";font-weight:{weight};font-display:swap;'
                f'src:url(data:font/woff2;base64,{data}) format("woff2");unicode-range:{chars}}}'
            )
    return "\n".join(css)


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
        template.replace("/*FONTS*/", font_css()).replace("/*SONGS*/[]", data), encoding="utf-8"
    )
    print(f"Built docs/index.html with {len(songs)} songs")


if __name__ == "__main__":
    main()
