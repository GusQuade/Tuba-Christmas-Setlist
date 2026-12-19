# TubaChristmas Set List

A phone-friendly site for following our TubaChristmas music, upright or sideways.

- Pick your part (Euph 1, Euph 2, Tuba 1, Tuba 2) at the top. The site remembers your choice.
- Tap a song to open it. Use ‹ › to move through the set list, and ☀ to keep the screen on while you play.
- Pinch to zoom. Turn the phone sideways to make the page fill the width.
- A link like `.../#song=1&part=euph2` opens that song and part directly.

## Adding a song

1. Make a folder: `music/NN-song-name/` (for example `music/02-angels-we-have-heard/`).
2. Put the photos in it: `original.jpg` for the plain page, and one file per marked-up part, such as `euph2.jpg`.
3. Add an entry to `songs.json`:

```json
{
  "number": 2,
  "title": "Angels We Have Heard On High",
  "pages": {
    "original": ["music/02-angels-we-have-heard/original.jpg"],
    "euph2": ["music/02-angels-we-have-heard/euph2.jpg"]
  }
}
```

A song that runs over several pages lists each image in order. If a part has no marked-up page yet, the site shows the original.

## Publishing

Settings → Pages → Deploy from a branch → `main` / root.
