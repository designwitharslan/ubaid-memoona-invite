# Ubaid weds Memoona: digital wedding invitation

Two designs of the same invitation, each at its own address:

- `/portrait/` — line portrait of the couple on ivory
- `/marble/` — Mughal marble inlay arch

The root address forwards to `/portrait/`.

## Hosting

The site is served by GitHub Pages from the `main` branch, root folder:

- https://designwitharslan.github.io/ubaid-memoona-invite/portrait/
- https://designwitharslan.github.io/ubaid-memoona-invite/marble/

The link-preview tags carry that address. To host somewhere else, run `SITE_URL=https://your-address python3 build.py` and publish the folder. `netlify.toml` does this automatically on Netlify.

## Editing

Edit `src/invitation.html`, then run `python3 build.py` to regenerate `portrait/index.html` and `marble/index.html`.

- Mehndi and Barat timings in the clock are placeholders. Search for `PLACEHOLDER timings`.
- Mehndi and Barat time and venue on the event cards still read "To be confirmed".
- `music.mp3` is the background track, `open.mp3` the envelope sound.
