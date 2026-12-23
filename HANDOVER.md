# AI Safety Tokyo website: handover

This package is the complete new website for aisafety.tokyo. It's a plain static site: HTML pages, pictures, CSS and a
little JavaScript. There's no server code and no database, so any static host can serve it. The steps below use
Cloudflare, which is free for a site like this.

Preview of the current version: https://aisafety-tokyo-website.nguyenthanhvan161.workers.dev

## What's in the package

| Folder / file | What it is |
|---|---|
| `public/` | **The finished website.** This folder is what gets uploaded. Open `public/index.html` to start. |
| `public/assets/fonts.css` | The site's main font, set in one place (see "Changing the font"). |
| `public/assets/docs/` | The four outreach PDFs (academic and industry invitations, background brief, press release). |
| `src/` | The scripts that build the pages (`build.py`, `pages.py`) and the event archive (`data/events.json`). |
| `wrangler.jsonc` | Cloudflare settings: serve `public/` as static files. |
| `README.md` | How the site is put together, for whoever edits it next. |

## 1. Changing the font to Halyard

The old aisafety.tokyo uses **Halyard Display** from Adobe Fonts. The new site currently uses DM Sans, a free font
that looks similar. To switch:

1. Sign in at **fonts.adobe.com** with the Creative Cloud account.
2. Open **Halyard Display**, click **Add to Web Project**, and create a project, e.g. "AI Safety Tokyo website".
   Include the weights **Light, Regular, Medium and Bold**.
3. If it asks for domains, add `aisafety.tokyo` and `www.aisafety.tokyo`.
4. Save, and copy two things from the project page:
   - the CSS address in the embed code, which looks like `https://use.typekit.net/abc1234.css`
   - the font's CSS name, usually `halyard-display`
5. Open `public/assets/fonts.css` in any text editor and change two lines:

   ```css
   @import url("https://use.typekit.net/abc1234.css");      /* your address instead of the Google Fonts one */
   :root{--brand-font:"halyard-display"}                    /* instead of "DM Sans" */
   ```

6. Optional: the old homepage used the **Light** weight. To match it exactly, remove the `/*` and `*/` around the last
   line of `fonts.css`.

That's all: every page reads the font from this one file. Japanese text keeps using Zen Kaku Gothic New, and the
glowing event titles keep DotGothic16.

## 2. Putting the site online

Choose one of the two ways.

**A. Upload the folder (no tools needed)**
1. Create a free account at **dash.cloudflare.com** (ideally with an AI Safety Tokyo email, so the organization
   owns it).
2. Go to **Workers & Pages → Create → Pages → Upload assets**.
3. Name the project, e.g. `aisafety-tokyo`, and drag in the **`public`** folder. Click **Deploy**.
4. To update the site later, open the project and upload the folder again.

**B. Connect a GitHub repository (best if people will keep editing it)**
1. Create a repository on GitHub and upload everything in this package (not just `public`).
2. In Cloudflare: **Workers & Pages → Create application → Import a repository**, and choose it.
3. Settings: **Project name** must match `"name"` in `wrangler.jsonc` (currently `aisafety-tokyo-website`; change
   either one so they match). **Build command:** leave empty. **Deploy command:** `npx wrangler deploy`.
4. Every change saved to GitHub is then published automatically.

## 3. Connecting aisafety.tokyo

Today the domain and its DNS are with **Squarespace**, the address points to the old Squarespace website, and
**email for @aisafety.tokyo runs on Google Workspace**. The email settings must be kept, or mail stops arriving.

1. In Cloudflare, click **Add a domain**, enter `aisafety.tokyo`, choose the **Free** plan. Cloudflare copies the
   existing DNS records.
2. **Check the email records came across** (add any that are missing):

   | Type | Name | Value |
   |---|---|---|
   | MX | `aisafety.tokyo` | `1 aspmx.l.google.com` |
   | MX | `aisafety.tokyo` | `5 alt1.aspmx.l.google.com` |
   | MX | `aisafety.tokyo` | `5 alt2.aspmx.l.google.com` |
   | MX | `aisafety.tokyo` | `10 alt3.aspmx.l.google.com` |
   | MX | `aisafety.tokyo` | `10 alt4.aspmx.l.google.com` |
   | TXT | `aisafety.tokyo` | `v=spf1 include:_spf.google.com ~all` |
   | TXT | `_dmarc` | `v=DMARC1; p=none;` |

   If Google Workspace shows a DKIM record (Admin console → Apps → Gmail → Authenticate email), make sure it's there too.
3. In **Squarespace → Domains → aisafety.tokyo → DNS → Nameservers**, choose custom nameservers and enter the two that
   Cloudflare shows. It takes effect within minutes to a few hours; Cloudflare emails when the domain is active.
4. In Cloudflare **DNS**, delete the old website records: the four `A` records for `aisafety.tokyo`
   (198.185.159.144, 198.185.159.145, 198.49.23.144, 198.49.23.145) and the `CNAME` for `www`
   (`ext-sq.squarespace.com`). Leave the MX and TXT records alone.
5. Open the website project → **Custom domains** (or **Settings → Domains & Routes**) → add `aisafety.tokyo`, then
   `www.aisafety.tokyo`. HTTPS is set up automatically.
6. Check the site at https://aisafety.tokyo and send a test email to contact@aisafety.tokyo.
7. Afterwards, in Squarespace: keep the **domain** (with auto-renew on) but you can cancel the **website** plan.

## Editing content later

- Page text and layout live in `src/pages.py`; the shared header, menu and footer in `src/build.py`. After editing,
  run `python3 src/build.py` to rewrite the pages in `public/`, then upload or push again.
- Small text fixes can also be made directly in the HTML files in `public/`, but a later rebuild from `src/` would
  overwrite them, so make the same change in `src/` too.
- To replace an outreach PDF, put the new file in `public/assets/docs/` with the same file name.
