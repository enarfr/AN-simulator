# Reading a YouTube video

Steps for the built-in browser (`mcp__Claude_Browser__*`). They worked with ten videos on 23 December 2026. YouTube changes its page often, so if something returns nothing, look at the page with a screenshot and fix `scripts/youtube.js`.

**Keep the tab in front.** YouTube does not finish loading a tab that is behind another one, and then there is no transcript or description. If you open other pages, for example the sources, call `tabs_select` on the video's tab before going on.

## 1. Open the video and read its text

Open the first video with `preview_start`. If the cookie notice appears, choose "Reject all". If YouTube asks for a CAPTCHA or a sign-in, stop and ask the user to do it.

Paste the whole of [scripts/youtube.js](../scripts/youtube.js) in `javascript_tool` once. The tab remembers it. Then run this:

```js
const text = await v2r.transcript(); v2r.scan();   // the scan goes on while you read
({ ...v2r.details(), text })
```

For the next videos, `navigate` in the same tab and put `(0, eval)(sessionStorage.v2r);` before those lines. `tabs_select`, `navigate` and the script fit in one `browser_batch`.

It returns the title, author, date, duration, description (it usually links the sources), chapters and the whole transcript. Check that its last line is close to the end of the video.

- `asr` in `captions` means automatic captions: expect wrong names.
- YouTube translates the titles in its lists and searches. Use the title that `details()` gives.

## 2. See every slide

What is on screen for two seconds and never mentioned can be the best part of the video, so look at all of it, not only at the moments that the speech points to. `scan()` goes through the video second by second and keeps the images that stay still and have detail: slides, tables, cards. It takes about 0.1 s per second of video.

**Ads.** The scan waits for them, and `ready()` answers `ad: true` meanwhile. Some last several minutes. When the "Skip" button appears ("Saltar" in Spanish), look for it with `find` and press it with `computer`, because YouTube ignores the clicks that a script makes.

Send this as one `browser_batch`, with a `screenshot` after each `sheet` and after `show`:

```js
await v2r.ready()      // waits up to 25 s; repeat it until done is true (4 to 6 times)
v2r.sheet(0, 5, 6)     // 30 slides per page, each with its minutes; then sheet(1, 5, 6)...
await v2r.show(178, 186, 261, 472)   // up to 4 moments, in seconds, large enough to read a table
```

A sheet is enough to recognise the cards. Use `show` for tables, charts and lists. Slides are often complete only a few seconds after they appear, so ask for a second near the end of the range. If a label says `FAILED`, ask for that moment again.

If a video has a still background and slides are missing, repeat with `v2r.scan({ same: 0.85 })`. Close the tabs when you finish.

## If there are no captions, or the browser is not available

Both alternatives download files, so ask the user first and say what will be saved:

- **Captions only:** `yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs en,es <URL>`, run in the session's temporary folder.
- **No captions at all:** download the audio with `yt-dlp -x` and transcribe it locally with Whisper, which has to be installed first.
