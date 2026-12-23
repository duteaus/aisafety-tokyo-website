# AI Safety Tokyo website

The public site of AI Safety Tokyo (一般社団法人AI Safety Tokyo). It is a plain static site: HTML pages, pictures, a little
JavaScript that runs in the visitor's browser, and no server code or database. Cloudflare serves the `public/` folder and
republishes it a minute or two after each push to `main`.

| Folder | What it holds |
|---|---|
| `public/` | The finished site, exactly as visitors get it. **Do not edit the pages here by hand**: they are rebuilt. |
| `public/assets/` | Shared CSS and JS, the logo, photos (people, events, conference, TAIS 2024 photo strip), outreach thumbnails |
| `src/build.py` | Builds every page into `public/`: shared head, navigation, footer and photo headers |
| `src/pages.py` | The content and page-specific CSS/JS of each page (the `PAGES` dict, one entry per page) |
| `src/data/events.json` | Past events listed on the event pages |
| `wrangler.jsonc` | Tells Cloudflare to serve `public/` as static files |

## Changing the site

1. Edit `src/pages.py` (content) or `src/build.py` (navigation, header, footer).
2. Run `python3 src/build.py`. It rewrites the HTML files in `public/`.
3. Commit both `src/` and `public/`, and push. Cloudflare publishes it.

New pictures go in `public/assets/`; pages refer to them as `assets/...`.

## Things to know

- The four outreach PDFs (academic and industry invitations, background brief, press release) live in
  `public/assets/docs/` and open in a new tab in the browser's own PDF viewer. To update one, replace the file with the
  same name. (`DRIVE_IDS` in `src/pages.py` holds copies on Google Drive; the site no longer links to them.)
- `public/viewer.html` and `public/assets/pdfjs/` are an older in-page PDF viewer, kept but not linked.
- The contact address is contact@aisafety.tokyo (`EMAIL` in `src/build.py` and `src/pages.py`).
- Look: Mt Fuji / Tokyo-at-dusk. Main font set in `public/assets/fonts.css` (DM Sans; see HANDOVER.md to switch to Halyard), Japanese in Zen Kaku Gothic New; accent amber.
- HANDOVER.md covers changing the font, deploying, and connecting aisafety.tokyo.
