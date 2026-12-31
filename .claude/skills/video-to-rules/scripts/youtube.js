// Helper to read a YouTube video, in the built-in browser or in Chrome. How to use it: references/youtube.md
// It only reads the page that is open: nothing is downloaded or sent anywhere.
(function install() {
window.v2r = (() => {
  const W = 128, H = 72, B = 8, NX = W / B, NY = H / B;   // size to compare frames, in blocks of 8x8
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const video = () => document.querySelector('video.html5-main-video');
  const player = () => document.querySelector('#movie_player');
  const info = () => player()?.getPlayerResponse?.() || window.ytInitialPlayerResponse;
  const length = () => +info().videoDetails.lengthSeconds;
  const clock = t => {
    const s = Math.floor(t), two = n => String(n).padStart(2, '0');
    return (s >= 3600 ? Math.floor(s / 3600) + ':' + two(Math.floor(s % 3600 / 60)) : Math.floor(s / 60)) + ':' + two(s % 60);
  };
  const state = { t: 0, done: false, slow: 0, error: null };
  let slides = [];

  // --- Text of the page ---------------------------------------------------------------
  // Claude in Chrome cuts each text at 1,000 characters, so the long ones are returned in pieces.
  function pieces(lines, size = 900) {
    const out = [];
    for (const l of lines.flatMap(l => l.match(new RegExp(`[^]{1,${size}}`, 'g')) || [])) {
      if (out.length && out.at(-1).length + l.length < size) out[out.length - 1] += '\n' + l;
      else out.push(l);
    }
    return out;
  }

  function details() {                       // `by` is the author: Chrome hides any key with "auth" in it
    const p = info(), v = p.videoDetails, m = p.microformat?.playerMicroformatRenderer || {};
    const chapters = [...document.querySelectorAll('ytd-macro-markers-list-item-renderer')]
      .map(e => e.innerText.split('\n').map(x => x.trim()).filter(Boolean))
      .map(l => (l.find(x => /^\d+(:\d\d)+$/.test(x)) || '') + ' ' + l[0]);
    return {
      status: p.playabilityStatus?.status, title: v.title, by: v.author, channel: m.ownerProfileUrl?.replace('http:', 'https:'),
      url: 'https://www.youtube.com/watch?v=' + v.videoId, published: m.publishDate?.slice(0, 10),
      duration: clock(v.lengthSeconds), seconds: +v.lengthSeconds, description: pieces(v.shortDescription.split('\n')),
      captions: (p.captions?.playerCaptionsTracklistRenderer?.captionTracks || []).map(t => t.languageCode + ' ' + (t.kind || 'manual')),
      chapters: [...new Set(chapters)],
    };
  }

  async function spoken() {                  // the whole transcript, as lines like '1:49 text'
    const lines = () => [...document.querySelectorAll('ytd-transcript-segment-renderer, transcript-segment-view-model')];
    if (!lines().length) document.querySelectorAll('video').forEach(v => v.pause());
    for (let i = 0; i < 8 && !lines().length; i++) {
      document.querySelector('#description-inline-expander #expand')?.click();
      await wait(1000);
      document.querySelector('ytd-video-description-transcript-section-renderer button')?.click();
      await wait(1500);
    }
    return lines().map(e => {
      const l = e.innerText.split('\n').map(x => x.trim()).filter(Boolean);
      return l[0] + ' ' + l.at(-1).replace(/\s+/g, ' ');
    });
  }

  const none = () => 'NO TRANSCRIPT: this tab has to be in front (now it is ' + document.visibilityState + ')';

  async function transcript(page = 0) {      // about 20 minutes of speech in each page
    const text = await spoken(), all = pieces(text);
    if (!text.length) return none();
    return {
      lines: text.length, last: text.at(-1).split(' ')[0], of: clock(length()), page, pages: Math.ceil(all.length / 20),
      text: all.slice(page * 20, (page + 1) * 20),
    };
  }

  // What is said around some moments, in seconds, to check a finished file against the video.
  async function near(...times) {
    const text = await spoken(), at = l => l.split(' ')[0].split(':').reduce((s, x) => 60 * s + +x, 0);
    if (!text.length) return none();
    return pieces(times.flatMap(t => ['--- ' + clock(t), ...text.filter(l => at(l) > t - 8 && at(l) < t + 22)]));
  }

  // --- Moving through the video ---------------------------------------------------------
  // Ads play in the same element as the video, and the player is left empty when the video ends.
  const ad = () => document.querySelector('#movie_player.ad-showing, #movie_player.ad-interrupting');
  async function noAd(seconds = 120) {       // lets it play, without sound: a paused ad never ends
    for (let i = 0; i < seconds && ad(); i++) {
      video().muted = true;
      if (video().paused) player().playVideo();
      await wait(1000);
    }
    return !ad();
  }

  async function seekTo(t) {
    const v = video();
    const ready = () => !ad() && !v.seeking && v.readyState >= 2 && Math.abs(v.currentTime - t) < 1.5;
    for (let tries = 0; tries < 4; tries++) {
      await noAd();
      const moved = new Promise(r => { v.addEventListener('seeked', r, { once: true }); setTimeout(r, 2000); });
      if (tries) { player().seekTo(t, true); player().playVideo(); } else v.currentTime = t;
      await moved;
      for (let i = 0; i < 10 && !ready(); i++) await wait(200);
      v.pause();
      if (ready()) return true;
      state.slow++;
    }
    return false;
  }

  // The player keeps the last quality as the user's choice for every other video, so it is put back.
  // It stops with an error if it is asked for one that the video does not have: then, the next one up.
  const LEVELS = ['tiny', 'small', 'medium', 'large', 'hd720', 'hd1080', 'hd1440', 'hd2160', 'highres'];
  async function quality(name, width) {      // 'large' is 480p, 'hd720' is 720p
    const v = video(), key = 'yt-player-quality', chosen = localStorage.getItem(key);
    await noAd();
    v.muted = true;
    const has = player().getAvailableQualityLevels?.() || [];
    const level = LEVELS.slice(LEVELS.indexOf(name)).find(l => has.includes(l));
    try { if (level) player().setPlaybackQualityRange(level, level); } catch (e) { /* keeps the current one */ }
    player().playVideo();
    for (let i = 0; i < 20 && !(v.videoWidth >= width && v.readyState >= 2); i++) await wait(400);
    v.pause();
    if (chosen === null) localStorage.removeItem(key); else localStorage.setItem(key, chosen);
  }

  // --- Slides: areas with detail that stay still, unlike a person who moves ---------------
  function read(ctx, t) {
    const v = video();
    ctx.drawImage(v, 0, 0, W, H);
    const d = ctx.getImageData(0, 0, W, H).data, g = new Float32Array(W * H);
    for (let i = 0; i < g.length; i++) g[i] = (d[4 * i] * 3 + d[4 * i + 1] * 6 + d[4 * i + 2]) / 10;
    const detail = new Uint8Array(NX * NY);
    for (let k = 0; k < detail.length; k++) {
      let s = 0, s2 = 0;
      eachPixel(k, i => { s += g[i]; s2 += g[i] * g[i]; });
      detail[k] = s2 / (B * B) - (s / (B * B)) ** 2 > 144;
    }
    const image = new OffscreenCanvas(320, 180);
    image.getContext('2d').drawImage(v, 0, 0, 320, 180);
    return { t, g, detail, image };
  }
  function eachPixel(k, use) {
    const x0 = (k % NX) * B, y0 = Math.floor(k / NX) * B;
    for (let y = y0; y < y0 + B; y++) for (let x = x0; x < x0 + B; x++) use(y * W + x);
  }
  function change(a, b, k) {
    let s = 0;
    eachPixel(k, i => { s += Math.abs(a.g[i] - b.g[i]); });
    return s / (B * B);
  }
  function part(a, b) {                      // part of the still blocks of a frame that are equal in another
    let equal = 0;
    for (const k of a.still) equal += change(a, b, k) < 7;
    return equal / a.still.length;
  }

  // Goes through the video once, one frame per `step` seconds. Takes about 0.1 s per frame.
  // `same` is how alike two frames must be to count as one slide: raise it if slides are missing
  // (a still background, with only a small part that changes), lower it if there are too many.
  // `keep` is how much of a slide must still be there: when some of it goes away, a new slide starts.
  async function scan({ step = 1, same = 0.6, keep = 0.85, from = 0, to = length() } = {}) {
    Object.assign(state, { t: 0, done: false, slow: 0, error: null });
    slides = [];
    try {
      await quality('large', 640);
      const ctx = new OffscreenCanvas(W, H).getContext('2d', { willReadFrequently: true });
      let before = null, frame = null, current = null, failed = 0;
      const place = (f, next) => {
        f.still = [];
        for (let k = 0; k < f.detail.length; k++) {
          if (f.detail[k] && ((before && change(f, before, k) < 3) || (next && change(f, next, k) < 3))) f.still.push(k);
        }
        if (f.still.length < 6) { current = null; return; }
        const alike = (s, has) => part(f, s.frame) >= has && part(s.frame, f) >= keep;
        if (!(current && alike(current, same))) {
          const known = slides.find(s => alike(s, Math.max(0.75, same)));
          if (known) known.again = true;
          current = known || { start: f.t, end: f.t, frame: f };
          if (!known) slides.push(current);
        }
        current.end = f.t;
        if (f.still.length >= current.frame.still.length) current.frame = f;   // the most complete
      };
      for (let t = from + 0.5; t < Math.min(to, length() - 1); t += step) {
        if (!(await seekTo(t))) {
          if (++failed > 5) throw new Error('the player is stuck at ' + clock(t));
          continue;
        }
        const next = read(ctx, t);
        if (frame) place(frame, next);
        before = frame;
        frame = next;
        state.t = t;
      }
      if (frame) place(frame, null);
    } catch (e) { state.error = String(e); }
    await seekTo(0);                         // from the last second, YouTube would go on to another video
    state.done = true;
  }

  // For the parts that the transcript leaves out: goes through them with the automatic captions on, and keeps what they
  // say. It does not play them, because some extensions skip the credits. The user's choice of captions is put back.
  const heard = { t: 0, done: true, error: null, lines: [] };
  async function listen(from, to = length() - 1, language = 'en') {
    const keys = ['yt-player-caption-persistence', 'yt-player-caption-sticky-language'];
    const chosen = keys.map(k => localStorage.getItem(k)), shown = () => [...document.querySelectorAll('.caption-visual-line')];
    Object.assign(heard, { t: from, done: false, error: null, lines: [] });
    try {
      await seekTo(from);
      player().loadModule('captions');
      await wait(1000);
      player().setOption('captions', 'track', { languageCode: language, kind: 'asr' });
      for (let i = 0; i < 20 && !shown().length; i++) await wait(200);
      await wait(7000);                      // at first a notice takes the place of the captions
      for (let t = from; t < to; t++) {
        if (await seekTo(t)) await wait(150);
        const now = shown().map(e => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean), last = heard.lines.at(-1);
        const at = last ? now.findLastIndex(text => text.startsWith(last.text)) : -1;
        if (at >= 0) last.text = now[at];      // the line was still being written
        for (const text of now.slice(at + 1)) {                          // the ones before it have been said already
          if (!heard.lines.slice(-30).some(l => l.text.startsWith(text))) heard.lines.push({ t, text });
        }
        heard.t = t;
      }
    } catch (e) { heard.error = String(e); }
    player().unloadModule('captions');
    keys.forEach((k, i) => { if (chosen[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, chosen[i]); });
    await seekTo(0);
    heard.done = true;
  }

  async function wait4captions(seconds = 25) {
    for (let i = 0; i < seconds && !heard.done; i++) await wait(1000);
    const { t, done, error, lines } = heard;
    return { t: clock(t), done, error, text: done ? pieces(lines.map(l => clock(l.t) + ' ' + l.text)) : lines.length + ' lines' };
  }

  // --- What is shown for the screenshot ---------------------------------------------------
  // The images are as large as the window allows, with their label under them, so nothing is hidden.
  const GAP = 4, LABEL = 16;
  const cellWidth = (columns, rows) =>
    Math.floor(Math.min((innerWidth - GAP) / columns - GAP, ((innerHeight - GAP) / rows - GAP - LABEL) * 16 / 9));

  function board(columns, rows, items) {
    close();
    const o = document.createElement('div'), width = cellWidth(columns, rows);
    o.id = 'v2r-board';
    o.style.cssText = `position:fixed;inset:0;z-index:99999;background:#111;display:grid;gap:${GAP}px;padding:${GAP}px;align-content:start;grid-template-columns:repeat(${columns},${width}px)`;
    for (const [label, image, w, h] of items) {
      const cell = document.createElement('div'), c = document.createElement('canvas'), l = document.createElement('div');
      c.width = w; c.height = h; c.style.cssText = 'display:block;width:100%';
      c.getContext('2d').drawImage(image, 0, 0, w, h);
      l.textContent = label;
      l.style.cssText = `background:#ff0;color:#000;font:bold 13px/${LABEL}px sans-serif;padding:0 4px`;
      cell.append(c, l);
      o.append(cell);
    }
    document.body.append(o);
  }
  const close = () => document.getElementById('v2r-board')?.remove();

  // Page `n` of the slides found by scan(). A "+" means that it appears again later.
  function sheet(n = 0, columns = 6) {
    const rows = Math.max(1, Math.floor((innerHeight - GAP) / (cellWidth(columns, 1) * 9 / 16 + LABEL + GAP)));
    const size = columns * rows;
    board(columns, rows, slides.slice(n * size, (n + 1) * size)
      .map(s => [clock(s.start) + '-' + clock(s.end) + (s.again ? ' +' : ''), s.frame.image, 320, 180]));
    return { slides: slides.length, page: n, pages: Math.ceil(slides.length / size), state };
  }

  // Up to 4 moments (in seconds) large enough to read a table; one moment fills the screen.
  async function show(...times) {
    if (!(await noAd(20))) return 'AD PLAYING: try again in a few seconds';
    await quality('hd720', 1200);
    const items = [];
    for (const t of times) {
      const ok = await seekTo(t), c = new OffscreenCanvas(1280, 720);
      c.getContext('2d').drawImage(video(), 0, 0, 1280, 720);
      items.push([clock(t) + (ok ? '' : ' FAILED'), c, 1280, 720]);
    }
    const columns = times.length > 1 ? 2 : 1;
    board(columns, Math.ceil(times.length / columns), items);
    return items.map(i => i[0]);
  }

  async function wait4scan(seconds = 25) {   // a call cannot wait much longer than this
    for (let i = 0; i < seconds && !state.done; i++) await wait(1000);
    return { ...state, of: length(), slides: slides.length, ad: !!ad() };
  }

  return { details, transcript, near, scan, ready: wait4scan, listen, captions: wait4captions, sheet, show, close, state };
})();
  sessionStorage.setItem('v2r', `(${install})()`);   // to reload it in the next video of this tab
})();
