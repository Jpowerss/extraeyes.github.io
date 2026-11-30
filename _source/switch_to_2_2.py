#!/usr/bin/env python3
"""Switch the website's facts from Extra Eyes 2.0 to Extra Eyes 2.2.

The site describes the version people can download. Run this once, on the day 2.2 is
live on the App Store, then commit index.html and support.html.

    python3 _source/switch_to_2_2.py --check   # report what would change, write nothing
    python3 _source/switch_to_2_2.py           # apply

Each replacement must match the page exactly once (twice for the two description tags).
If any does not match, nothing is written and the script names the line, so the pages
can never end up half 2.0 and half 2.2.

Where the 2.2 facts come from: the app repository (Jpowerss/Extra-Eyes), main at 63e6a35,
2026-11-28, version 2.2 build 39 plus later merges.

  16 free of 69 stories        Packages/StoryContent/.../core/manifest.json
  37 sounds, 20 music (2 free) Extra Eyes/Models/SleepAidAudioTrack.swift, BedtimeMusicRecording.swift
  trial from a locked story    Extra Eyes/Views/Screens/PaywallScreen.swift, Localizable.xcstrings
                               (paywall.storyTrial.try, paywall.storyTrial.detail, planStatus.trialEligible)
  five My Voice languages      Extra Eyes/Services/VoicePack/AssetPackDownloading.swift
  5 GB memory for My Voice     Extra Eyes/Services/Narration/StoryDeviceSupport.swift
  saved readings stay playable Extra Eyes/Views/SleepAid/Live/SleepAidAccessGate.swift
  new App Store name           Docs/APP_OVERVIEW.md, Current Product Contract (owner decision, 2026-11-24)

Confirm before running:
  1. The numbers above still match the build you released.
  2. A reading recorded during the trial still plays after the trial ends, on a real device.
     The code says it does. If it does not, change the two "keep playing" lines below first.
  3. If the release has the new Tonight, Library and Monitor tabs, replace the two app
     screenshots (see README) and check the "open Sleep Stories" and "open Settings" steps
     in support.html, which this script leaves alone.
  4. The App Store listing is now named "Extra Eyes: Bedtime Stories". If it still says
     "Extra Eyes Travel Baby Monitor", delete the two replacements marked "listing name"
     below before running, and make them by hand on the day the name changes.
  5. The offer agreed on 2026-11-30 (app repository, Docs/RELEASE_2.2_SUBMISSION_NOTES.md)
     gives every family one free saved recording. This script does not claim it, because it
     was not built when the script was written. If the release has it, the hero note, the
     first story scene and the two plans need new wording by hand: recording is then free
     for one reading, and Lifetime Access is for the second one onward.
"""
import pathlib
import sys

# (text on the 2.0 site, text for 2.2, how many times it must appear)
INDEX = [
    (  # listing name
        '"alternateName": "Extra Eyes Travel Baby Monitor",',
        '"alternateName": "Extra Eyes: Bedtime Stories",',
        1,
    ),
    (  # listing name: the reassurance about the old name is no longer needed
        "On the App Store the full name is Extra Eyes Travel Baby Monitor. It is the same app. The monitor is part of Lifetime Access and the free trial.",
        "The monitor is part of Lifetime Access and the free trial.",
        1,
    ),
    (
        "Free library of 12 stories and 38 sleep sounds.",
        "Free library of 16 stories and 37 sleep sounds.",
        2,
    ),
    (
        """Recording your own readings is <a href="#pricing">$9.99 once (US price), with no subscription</a>.""",
        """Recording your own readings is <a href="#pricing">free to try for 7 days, then $9.99 once (US price)</a>. No subscription.""",
        1,
    ),
    (
        "English only, on supported devices, after a free extra download called the Voice Pack.",
        "It works in English, Spanish, French, German and Italian, on supported devices, after a free extra download called the Voice Pack.",
        1,
    ),
    (
        """<h2 id="free-title">12 stories and 38 sleep sounds, free.</h2>""",
        """<h2 id="free-title">16 stories and 37 sleep sounds, free.</h2>""",
        1,
    ),
    (
        """<p class="shelf-note">Three of the 85 titles in the library. Twelve are free, and Lifetime Access opens them all.</p>""",
        """<p class="shelf-note">Three of the 16 free titles. Lifetime Access opens all 69.</p>""",
        1,
    ),
    (
        "<li>12 stories in Emma’s synthetic voice</li>",
        "<li>16 stories in Emma’s synthetic voice</li>",
        1,
    ),
    (
        "<li>All 38 built-in sleep sounds</li>",
        "<li>37 sleep sounds and 2 music tracks</li>",
        1,
    ),
    (
        "<li>All 85 titles in the library</li>",
        "<li>All 69 titles in the library</li>",
        1,
    ),
    (
        """            <li>Add your own sleep sounds</li>
""",
        """            <li>Add your own sleep sounds</li>
            <li>All 20 classical and jazz recordings</li>
""",
        1,
    ),
    (  # the line under the trial heading, always visible
        "<p>Choose it while you set up the monitor. It ends on its own, and you are not charged.</p>",
        "<p>Start it from Record a reading, any locked story or monitor setup. It ends on its own, and you are not charged.</p>",
        1,
    ),
    (
        "<dd>Choose the trial while you set up the monitor. The seven days begin with your first paired monitoring session, so starting it takes two iPhones or iPads.</dd>",
        "<dd>Tap Record a reading, or any locked story, and choose “Try everything free for 7 days.” It starts right away, on one device. You can also choose it during monitor setup, where it begins with your first paired session.</dd>",
        1,
    ),
    (
        "<dd>Everything in Lifetime Access: the recorder, all 85 titles, your own stories and sounds, My&nbsp;Voice and the monitor.</dd>",
        "<dd>Everything in Lifetime Access: the recorder, all 69 titles, your own stories and sounds, all the music, My&nbsp;Voice and the monitor.</dd>",
        1,
    ),
    (
        "<dd>On its own. You are not charged and there is nothing to cancel. You keep the 12 free stories and 38 sleep sounds.</dd>",
        "<dd>On its own. You are not charged and there is nothing to cancel. You keep the free library, and readings you recorded keep playing.</dd>",
        1,
    ),
]

SUPPORT = [
    (
        "You can play 12 English titles read by Emma and all 38 built-in sounds for free. With full access, you can play all 85 titles.",
        "You can play 16 English titles read by Emma, 37 sleep sounds and 2 music tracks for free. With full access, you can play all 69 titles and all 20 classical and jazz recordings.",
        1,
    ),
    (
        "With their permission, use their voice to read your English story aloud.",
        "With their permission, use their voice to read your story aloud.",
        1,
    ),
    (
        "In Extra Eyes 2.0, My Voice narration works in English and requires at least 5 GB of built-in memory (RAM).",
        "My Voice narration works in English, Spanish, French, German and Italian, and requires at least 5 GB of built-in memory (RAM).",
        1,
    ),
    (
        "If you opt into the 7-day trial when setting up the Camera or Viewer, it starts when you begin your first paired monitoring session. Because it begins with a paired session, starting the trial takes two devices. The trial covers the full app: live monitoring, all 85 titles, the reading recorder, your own stories, your own sleep sounds and My Voice.",
        "To start the 7-day trial, tap Record a reading or any locked story and choose “Try everything free for 7 days.” It starts right away on that device. You can also opt in when setting up the Camera or Viewer, where it starts when you begin your first paired monitoring session. The trial covers the full app: live monitoring, all 69 titles, the reading recorder, your own stories, your own sleep sounds, all the music and My Voice.",
        1,
    ),
    (
        "You can keep playing the 12 free titles and 38 built-in sounds.",
        "You can keep playing the 16 free titles and the free sounds, and readings you recorded keep playing.",
        1,
    ),
]


def switch(path, replacements):
    text = path.read_text(encoding="utf-8")
    problems = []
    for old, new, expected in replacements:
        found = text.count(old)
        if found != expected:
            problems.append(f"{path.name}: expected {expected} match(es), found {found}: {old[:72]!r}")
            continue
        text = text.replace(old, new)
    return text, problems


def main(argv):
    check_only = "--check" in argv
    paths = [a for a in argv if not a.startswith("--")]
    site = pathlib.Path(paths[0]) if paths else pathlib.Path(__file__).resolve().parent.parent
    jobs = [(site / "index.html", INDEX), (site / "support.html", SUPPORT)]

    results, problems = [], []
    for path, replacements in jobs:
        text, found = switch(path, replacements)
        results.append((path, text, len(replacements)))
        problems.extend(found)

    if problems:
        print("Nothing was written. These lines no longer match the pages:")
        for line in problems:
            print("  " + line)
        return 1

    for path, text, count in results:
        if not check_only:
            path.write_text(text, encoding="utf-8")
        print(f"{'would update' if check_only else 'updated'} {path.name}: {count} replacements")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
