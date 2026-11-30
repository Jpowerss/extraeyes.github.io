# Extra Eyes bedtime website plan

## What the homepage should help a parent decide

Can my child hear a story they like? What stays private? What can we keep using for free? Answer all three on one mobile-friendly page. A download should be a natural next step after a parent has heard the narrator.

The existing page has original artwork, three real app screens and clear privacy and purchase terms. Its main gap is that the first-time visitor can see playback controls only in screenshots. It also puts a family member’s saved reading inside playlist copy, and its pricing section requires reading several paragraphs in sequence.

## Research and design decisions

| First-party reference | What the website actually does | Decision for Extra Eyes |
| --- | --- | --- |
| [Apple Books](https://www.apple.com/apple-books/) | Opens with reading and listening, shows named books and real player screens, then answers practical questions. | Put actual titles and playable openings ahead of the screen tour. Keep pairing, compatibility and pricing within the same scroll. |
| [Headspace Sleepcasts](https://www.headspace.com/sleep/sleepcasts) | Offers a named sample, Desert Campfire, within its explanation of the listening experience. | Let a parent hear Emma’s actual narration. Make playback intentional and give each clip a text equivalent. |
| [Calm Kids](https://support.calm.com/hc/en-us/articles/360008169513-What-is-Calm-Kids-Meditations-Sleep-Stories-for-Children) | Explains bedtime through several kinds of content and describes how families can listen away from home. | Offer a rhyme, a woodland tale and a fable. Explain how bundled narration and a familiar family recording fit a night away. |
| [Bear](https://bear.app/) | Connects its privacy claim to a specific feature, then lists what its free and paid editions include. | Describe what happens to a reading and to a live check-in. Compare the free library, optional trial and one-time purchase together. |
| [Extra Eyes on the App Store](https://apps.apple.com/app/id6760570046) | The US listing for version 2.0 describes 12 free narrated titles, 38 free sounds, 85 titles with full access, and the first paired monitoring session as the optional trial’s starting point. | Match the downloadable version. Use its screenshots and short excerpts from the app’s Emma recordings. |

These are observations about what visitors can see and do. The references do not provide conversion or retention data.

## Build sequence

1. **Open the book.** In `index.html` and `site.css`, use the existing fox illustration as a moonlit opening spread. Offer two clear actions, listening on the page and downloading from the App Store. Preserve a short privacy promise at the first decision.
2. **Let families listen.** Add three original website illustrations and local audio excerpts in `assets/`. Cut complete opening passages from the bundled recordings. Publish their transcripts, authors and durations. In `bedtime.js`, prevent simultaneous playback. Keep native playback and transcripts usable with JavaScript disabled.
3. **Show the rest of bedtime.** Use the existing app screens to explain a saved family reading, a bedtime playlist and a sound after the last story. Explain the optional nearby Camera and Viewer, local encryption, supervision and the app’s data practices. Preserve existing support links and section anchors.
4. **Put the costs side by side.** Present what’s free, when the optional trial starts and ends, and what the US one-time purchase buys. Explicitly state that the trial ends without billing or cancellation. Add the App Store link and OS requirement at the decision point.
5. **Verify and publish.** Check the mobile and desktop layouts, image and audio decoding, transcript boundaries, keyboard operation, no-script access, reduced-motion behavior, internal links and external requests. Compare the published files to the release. Keep the existing GitHub Pages address and support, privacy and terms URLs.

Use semantic HTML, local CSS, and progressive JavaScript on the existing static site. Use the site’s own typefaces and artwork. All playback, fonts and images load from the site itself. No accounts, embeds, analytics or advertising scripts are needed.
