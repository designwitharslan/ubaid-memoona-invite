# Ubaid weds Memoona: digital wedding invitation

Two designs of the same invitation, each at its own address:

- `/portrait/` — line portrait of the couple on ivory
- `/marble/` — Mughal marble inlay arch

The root address forwards to `/portrait/`.

## Deploying on Netlify

1. Add new site, import this repository.
2. Leave the settings as they are. `netlify.toml` sets the publish folder to the repository root and runs one command that writes the site's own address into the link-preview tags.
3. After the first deploy the two links are `https://YOUR-SITE.netlify.app/portrait/` and `https://YOUR-SITE.netlify.app/marble/`.

If you deploy by drag and drop instead, the build command does not run. Replace `__SITE__` in the three `index.html` files with your site address so the link previews show their image.

## Editing

Edit `src/invitation.html`, then run `python3 build.py` to regenerate `portrait/index.html` and `marble/index.html`.

- Mehndi and Barat timings in the clock are placeholders. Search for `PLACEHOLDER timings`.
- Mehndi and Barat time and venue on the event cards still read "To be confirmed".
- `music.mp3` is the background track, `open.mp3` the envelope sound.
