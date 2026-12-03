# Extra Eyes website

Static site for extraeyes.app. Cloudflare publishes it from this repository, and GitHub Pages still publishes a copy until the move is finished (see [Publishing at extraeyes.app](#publishing-at-extraeyesapp)). There is no JavaScript and no analytics.

## What is here

| Path | What it is |
| --- | --- |
| `index.html` | Homepage |
| `support.html`, `privacy-policy.html`, `terms-of-service.html` | Support and legal pages |
| `404.html` | Shown for any missing address. Its `<base>` tag names the GitHub Pages path; the Cloudflare build changes it to `/`. |
| `site.css` | The one stylesheet. Colors and type are set as tokens at the top. |
| `assets/` | Published images and fonts, already resized and compressed |
| `_source/` | Full-size masters, `build_assets.py`, `switch_to_2_2.py` and `cloudflare-build.sh`. Not published. |
| `docs/` | Working notes. Not published (see `_config.yml`). |
| `wrangler.jsonc` | Cloudflare settings: the Worker's name and the folder it publishes. Not published. |

The header and footer are written out in each of the five pages. A change to one needs the same change in the others.

## Which app version the site describes

The pages describe Extra Eyes 2.0, the version on the App Store on 2026-11-30: 12 free stories out of 85, 38 free sleep sounds, and a free trial that starts from monitor setup. The app's `main` branch is already at 2.2, where those facts change (16 free stories out of 69, a trial that starts from a locked story, My Voice in five languages). The App Store name also changes with that release, from Extra Eyes Travel Baby Monitor to Extra Eyes: Bedtime Stories.

On the day 2.2 is live on the App Store:

1. Run `python3 _source/switch_to_2_2.py --check` from the repository root. It reports what would change and writes nothing.
2. Read the five items under "Confirm before running" at the top of that script. The fifth covers the free first recording agreed on 2026-11-30, which the script does not claim.
3. Run `python3 _source/switch_to_2_2.py`, then commit `index.html` and `support.html`.

The script names the app source file behind each fact. It refuses to write anything if a line it expects has been edited, so the pages cannot end up half 2.0 and half 2.2.

Emma, the narrator of the built-in library, is a synthetic voice. Keep that stated wherever the site mentions her. Generated voices (Emma and My Voice) share one look on the homepage: a dashed outline and a plum label. A real recording has a solid outline.

## How the homepage is put together

- **The story (`#how`).** Three scenes in order: record before you go, the reading waits at home, someone taps play. Each scene pairs a picture with one real control cut from the app's Stories screen. The recording card and the "Your reading" bar drawn over the pictures are illustrations, hidden from screen readers.
- **The evening effect.** As the page scrolls, the section's background goes from dusk to night, the stars come out, the nursery picture brightens and its lamp glows. It is CSS only, in the last block of `site.css`. It runs where the browser supports scroll-driven animations (Safari 26 and current Chrome) and the visitor has not asked for reduced motion. Everywhere else the finished state shows: lamp on, bar visible. Nothing on the page depends on it.
- **The shelf.** Under 768 px the three covers scroll sideways. From 768 px they sit in a row.
- **Tap to open.** Longer explanations sit in `<details class="more">` blocks: My Voice, how the monitor works, the privacy details and how the trial works. Every fact from the longer first version of the page is still here, one tap away.
- **The maker's note.** The note in the closing section is the owner's own account, edited for length. Change it only with him.

If the Stories screenshot is replaced, check the three crop boxes named `ui-record`, `ui-saved-readings` and `ui-play` in `build_assets.py`, since they are positions in that image. The same goes for the nursery picture: the lamp's position is written next to its crop and in `site.css` (`.glow`).

## Replacing an image, font or icon

1. Put the new master in `_source/assets/` under the same file name.
2. Run `python3 _source/build_assets.py .` from the repository root. It needs Pillow, fonttools, brotli and segno.
3. Commit the regenerated files in `assets/`.

The build gives the same bytes each time it runs, so a rebuild with unchanged masters leaves `git status` clean.

`owl-1024.png` is the app's own 1024 px icon, and every icon size is made from it. The app screenshots (`stories.webp`, `playlist.webp`) are 564 px wide, which is slightly soft on 3x phones. Replace them when sharper screens exist.

## Publishing at extraeyes.app

Cloudflare builds and publishes the site from this repository. A push to `main` goes live once Cloudflare's build finishes. A push to any other branch only makes a preview version, and extraeyes.app stays as it was.

The settings, made once in the Cloudflare dashboard (Workers & Pages, Create application, Import a repository):

| Setting | Value |
| --- | --- |
| Worker name | `extraeyes`, the same as `name` in `wrangler.jsonc`, or the build fails |
| Build command | `sh _source/cloudflare-build.sh` |
| Deploy command | `npx wrangler deploy` |
| Custom domain | `extraeyes.app`, added in the Worker's Settings, Domains & Routes |

Keep two Cloudflare extras switched off, since the site says it loads no trackers and uses no analytics: Email Address Obfuscation (extraeyes.app, Security, Settings) and Web Analytics (Manage site, Disable).

To finish the move from GitHub Pages:

1. Point the Extra Eyes support and privacy policy addresses in App Store Connect at extraeyes.app.
2. Turn off GitHub Pages for this repository (Settings, Pages).
3. Set `<base href="/">` in `404.html`, and delete the base-address lines at the end of `_source/cloudflare-build.sh`.

## What gets published

GitHub Pages builds this repository with Jekyll. Jekyll skips any folder that starts with an underscore, and `_config.yml` also excludes `docs/`, this file and `wrangler.jsonc`. `_source/cloudflare-build.sh` copies the same set into `dist/` for Cloudflare. After a deploy, a request for anything under `/docs/` should return the 404 page.

## Addresses that must stay stable

Keep the addresses of `support.html`, `privacy-policy.html` and `terms-of-service.html`, since an App Store listing points at pages like these. The ids `access` and `bedtime` on the homepage keep older section links working.
