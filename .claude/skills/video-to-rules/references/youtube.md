# Reading a YouTube video

Steps for two browsers. The built-in one (`mcp__Claude_Browser__*`) worked with ten videos on 23 December 2026, and the user's Chrome (`mcp__claude-in-chrome__*`) with twelve on 31 December 2026. YouTube changes its page often, so if something returns nothing, look at the page with a screenshot and fix `scripts/youtube.js`.

A browser that runs inside a cloud session does not work, because YouTube asks it for a CAPTCHA. Do not solve it or go around it: use one of these two, and ask the user if neither is connected.

| | Built-in browser | Chrome |
| --- | --- | --- |
| Open the first video | `preview_start` | `tabs_context_mcp`, then `navigate` in a tab of your own |
| Go to the next one | `tabs_select`, `navigate` and the script fit in one `browser_batch` | `navigate` is a call of its own. The script goes in the next one |
| Wait for the scan | 4 to 6 `ready()` in one batch | 3 at most. If the call ends with a timeout, the page goes on: call `tabs_context_mcp` and continue |
| Long texts | They arrive whole | Each text is cut at 1,000 characters, so the helper returns them in pieces |

**Keep the tab in front.** YouTube does not finish loading a tab that is behind another one, and then there is no transcript or description. If you open other pages, for example the sources, call `tabs_select` on the video's tab before going on. Chrome has no such tool: ask the user if they have gone to another tab.

**Chrome has the user's own account.** Do not touch anything in it: no likes, comments, subscriptions or settings. The helper puts back the quality and the captions that the user had chosen, and it never plays the last second, because YouTube would go on to another video. The videos stay in the user's history, so say it when you report.

## 1. Open the video and read its text

If the cookie notice appears, choose "Reject all". If YouTube asks for a CAPTCHA or a sign-in, stop and ask the user to do it.

Paste the whole of [scripts/youtube.js](../scripts/youtube.js) in `javascript_tool` once. The tab remembers it. Then run this:

```js
const text = await v2r.transcript(); v2r.scan();   // the scan goes on while you read
({ ...v2r.details(), text })
```

For the next videos, `navigate` in the same tab and put `(0, eval)(sessionStorage.v2r);` before those lines. YouTube accepts only one `eval` in each call, so write any other function directly in it.

It returns the title, author, date, duration, description (it usually links the sources), chapters and the transcript.

- The transcript comes in pages of about 20 minutes. If `pages` is more than 1, ask for `await v2r.transcript(1)`, and so on.
- **Compare `last` with `of`.** Some transcripts leave out a part, often the end. For those seconds, `v2r.listen(1088, 1125)` reads the captions on the screen, and `await v2r.captions()` gives them when it has finished.
- `asr` in `captions` means automatic captions: expect wrong names. In the `manual` ones they are usually right.
- YouTube translates the titles in its lists and searches. Use the title that `details()` gives.
- If Chrome shows `[BLOCKED: ...]` in the place of a text, it is protecting something that looks private, such as an address. Read it on the page, with `get_page_text` or a screenshot. Do not change the text to get it through.

## 2. See every slide

What is on screen for two seconds and never mentioned can be the best part of the video, so look at all of it, not only at the moments that the speech points to. `scan()` goes through the video second by second and keeps the images that stay still and have detail: slides, tables, cards. It takes about 0.1 s per second of video.

**Ads.** The scan waits for them, and `ready()` answers `ad: true` meanwhile. Some last several minutes. When the "Skip" button appears ("Saltar" in Spanish), look for it with `find` and press it with `computer`, because YouTube ignores the clicks that a script makes.

Send this in a `browser_batch`, with a `screenshot` after each `sheet` and after `show`:

```js
await v2r.ready()      // waits up to 25 s; repeat it until done is true
v2r.sheet(0)           // the slides that fit in the window, each with its minutes; then sheet(1)... up to `pages`
await v2r.show(178, 186, 261, 472)   // up to 4 moments, in seconds, large enough to read a table
```

A sheet is enough to recognise the cards, and `v2r.sheet(0, 4)` makes them larger, with four in each row. Use `show` for tables, charts and lists, with one moment if the text is small. Slides are often complete only a few seconds after they appear, so ask for a second near the end of the range. If a label says `FAILED`, ask for that moment again.

If a video has a still background and slides are missing, repeat with `v2r.scan({ same: 0.85 })`. If there are too many of the same slide, lower `keep`, which is 0.85. Close the tabs when you finish.

## 3. Check a finished file

`await v2r.near(109, 205, 413)` gives what is said around each moment, from 8 seconds before to 22 after. Do it with all the minutes that the file cites, and compare each rule with it. It finds a wrong minute, and a number or a condition that you did not remember well.

## Lists of the author

If the description links a deck in Archidekt, `https://archidekt.com/api/decks/<number>/` gives the public list, with the number of the address. Compare it with what the video says and shows. The list may have changed since then, so look at its date and at its versions.

## If there are no captions, or the browser is not available

Both alternatives download files, so ask the user first and say what will be saved:

- **Captions only:** `yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs en,es <URL>`, run in the session's temporary folder.
- **No captions at all:** download the audio with `yt-dlp -x` and transcribe it locally with Whisper, which has to be installed first.
