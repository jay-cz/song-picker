# Song Picker

Helps choose which song to practise, by genre or at random.

## Use it

Once GitHub Pages is turned on (**Settings > Pages**, branch `main`, folder `/docs`), open the site address shown there.

Without Pages, open `docs/index.html` on GitHub, press the download button, and open the downloaded file in your browser. Download it again after you change the list.

## Change the songs

1. Open `songs.csv` on GitHub and press the pencil icon.
2. Edit a line, or add one at the end with the same columns:
   `Lang,Autor,Name,Genre,Capo,Print,Chords,Youtube,Misc,Active,Date Added,Tagged by`
3. Press **Commit changes**. GitHub rebuilds `docs/index.html` in about a minute.

Example: `En,Oasis,Wonderwall,Alternative,Capo 2,FALSE,https://example.com/chords,,,FALSE,25.12.2026,Lukáš`

- Put a value that contains a comma in quotes: `"Kuba, Lukáš"`.
- Separate several genres with a semicolon: `Rock; Campfire`.
- A new genre appears in the picker by itself. Just type it in the Genre column.
- If the page doesn't update, the **Actions** tab says which line of the list has a problem.

## Change the look

Edit `template.html`. The colours of each theme (Stage, Campfire, Notebook, Vinyl, Festival) are at the top. The fonts in `fonts/` are free to use under the Open Font License.
