# Reflection (400-600 words)

## From first prompt to launch
My first plan changed several times before the launch. I began by asking Claude to explain the assignment, and I first intended to have code generated and pasted into Bolt.new. After discussion I decided to use only Claude, to add Pashto, my mother tongue, to the three required languages, and to take the colours from the Claude interface. The first prompt therefore asked for a small static site with four text dictionaries and a build script instead of one hand-written page per language.

The first usable version appeared quickly and looked finished, but the engineering process showed that looking finished was not enough. The automated contrast test found that the grey secondary text had a ratio of 4.15:1, below the 4.5:1 limit, on a page that looked fine to my eyes. A separate Claude agent that had not written the code then reviewed it and reported eleven findings. I checked each one against the code or in Chrome. Four were real defects and I fixed them: long Russian or Pashto messages produced email links too long for many mail programs; anchor links landed underneath the sticky header; the header filled the whole screen at 400% zoom; and form borders were too faint. I corrected two suggestions: one because a print-only fix would leave a flicker that my test had exposed, so I removed the scroll animation, and one because the first version of a translation check rejected correct Pashto text. I rejected two suggestions and wrote down why. The reviewer's line numbers were partly wrong, which reminded me that AI findings must be verified and never simply trusted.

## What I verified
31 automated browser tests pass in Chromium. They cover navigation, switching between languages, five screen sizes, links, the form, accessibility, contrast read from the real stylesheet, a privacy scan, security rules, the markers required by the course checker and the absence of third-party requests. A negative test proves that the translation check really rejects Russian text placed in the Kazakh file. Every acceptance criterion is mapped to a test in `docs/04_testing.md` and `docs/tests.csv`.

The public launch was still pending when this file was written: the release was built, tested locally and tagged, but not yet uploaded to InfinityFree, so no claim about the hosted site is made here.

## Remaining limitations
The Kazakh, Russian and Pashto texts were drafted by AI. The automatic checks verify script and completeness but not wording quality, so a native reader still has to proofread them, and I must confirm the sentence about teaching at a learning center. The tests ran in Chromium only, not in Firefox or Safari. The contact form depends on the visitor's mail program and gives no delivery confirmation, and the email address is protected only against the simplest scrapers. A free host also gives limited control over headers.

## Next improvement
Ask a native speaker or teacher to proofread the Kazakh and Pashto, run the test suite automatically on every commit, add a dark mode, and publish the Viborithm project here once its source can be shared safely.
