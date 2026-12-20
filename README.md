# TubaChristmas Set Lists

A phone-friendly site for following TubaChristmas music, upright or sideways.

## Using it

- **Home** lists the concert set lists (like *Denver 2026*), your own set lists, and every song.
- Open a set list, pick your part (Euph 1, Euph 2, Tuba 1, Tuba 2), and tap a song. Swipe left or right (or use ‹ ›) to move through the list, and ☀ to keep the screen on.
- **New set list:** add songs, reorder them with ▲ ▼, remove them with ✕, and add notes between songs (like "Intermission" or "Sing-along"). Notes show up as their own page in the viewer.
- **Copy** makes an editable copy of a concert set list.
- **Share** sends a link. Opening a shared link for one of your own set lists saves a copy on the other person's phone.

- Tap the part name under the song title (like **Euph 2 ▾**) to switch parts without leaving the song.
- **123** (in the viewer, on songs with fingerings) moves the numbers above or below the staff, hides them, or changes their size. Each phone remembers its choice.

Your own set lists are saved in the browser on that phone. They aren't in this repo.

## Adding a song

1. Make a folder in `music/`, like `music/10-up-on-the-housetop/`.
2. Add the photos: `original.jpg` for the full score, plus a file for each part that has its own page (`euph2.jpg`, or `tuba1-1.jpg` and `tuba1-2.jpg` for two pages).
3. Add the song to `songs` in `songs.json`:

```json
{
  "id": "up-on-the-housetop",
  "title": "Up on the Housetop",
  "fingerings": ["euph2"],
  "pages": {
    "original": ["music/10-up-on-the-housetop/original.jpg"],
    "euph2": ["music/10-up-on-the-housetop/euph2.jpg"]
  }
}
```

`fingerings` lists the parts whose pages have fingerings written in. A part with no page of its own falls back to `original`.

4. To put it in a concert set list, add `{ "song": "up-on-the-housetop" }` to that list's `items` in `setlists`. Notes are `{ "note": "Intermission" }`.

## Fingerings

Fingerings aren't drawn into the photos. They live in `fingerings.json` and are drawn on top of the clean page:

```json
"silent-night": { "euph2": [ { "w": 1500, "h": 2000, "size": 22.4,
  "marks": [ [x, yBelow, yAbove, "12"], ... ] } ] }
```

There's one entry per page, in the same order as that part's images. `x`/`y` are pixels in the page image, `yBelow` is the top of the number when it sits under the staff, and `yAbove` is its baseline when it sits over the chord. To fix a wrong fingering, change its text.

After replacing or editing a photo, run `python3 tools/version_images.py` so phones download the new copy.

## Publishing

Settings → Pages → Deploy from a branch → `main` / root.
