// Helper to read a YouTube video in the built-in browser. How to use it: references/youtube.md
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
  function details() {
    const p = info(), v = p.videoDetails, m = p.microformat?.playerMicroformatRenderer || {};
    const chapters = [...document.querySelectorAll('ytd-macro-markers-list-item-renderer')]
      .map(e => e.innerText.split('\n').map(x => x.trim()).filter(Boolean))
      .map(l => (l.find(x => /^\d+(:\d\d)+$/.test(x)) || '') + ' ' + l[0]);
    return {
      status: p.playabilityStatus?.status, title: v.title, author: v.author, channel: m.ownerProfileUrl?.replace('http:', 'https:'),
      url: 'https://www.youtube.com/watch?v=' + v.videoId, published: m.publishDate?.slice(0, 10),
      duration: clock(v.lengthSeconds), seconds: +v.lengthSeconds, description: v.shortDescription,
      captions: (p.captions?.playerCaptionsTracklistRenderer?.captionTracks || []).map(t => t.languageCode + ' ' + (t.kind || 'manual')),
      chapters: [...new Set(chapters)],
    };
  }

  async function transcript() {
    document.querySelectorAll('video').forEach(v => v.pause());
    const lines = () => [...document.querySelectorAll('ytd-transcript-segment-renderer, transcript-segment-view-model')];
    for (let i = 0; i < 8 && !lines().length; i++) {
      document.querySelector('#description-inline-expander #expand')?.click();
      await wait(1000);
      document.querySelector('ytd-video-description-transcript-section-renderer button')?.click();
      await wait(1500);
    }
    const text = lines().map(e => {
      const l = e.innerText.split('\n').map(x => x.trim()).filter(Boolean);
      return l[0] + ' ' + l.at(-1);
    });
    if (!text.length) return 'NO TRANSCRIPT: bring this tab to the front with tabs_select and try again';
    return text.join('\n') + `\n[${text.length} lines, the video lasts ${clock(length())}]`;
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

  async function quality(name, width) {      // 'large' is 480p, 'hd720' is 720p
    const v = video();
    await noAd();
    v.muted = true;
    try { player().setPlaybackQualityRange(name, name); } catch (e) { /* keeps the current one */ }
    player().playVideo();
    for (let i = 0; i < 20 && !(v.videoWidth >= width && v.readyState >= 2); i++) await wait(400);
    v.pause();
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
  function likeness(f, slide) {              // part of the still blocks that the slide already had
    let equal = 0;
    for (const k of f.still) equal += change(f, slide.frame, k) < 7;
    return equal / f.still.length;
  }

  // Goes through the video once, one frame per `step` seconds. Takes about 0.1 s per frame.
  // `same` is how alike two frames must be to count as one slide: raise it if slides are missing
  // (a still background, with only a small part that changes), lower it if there are too many.
  async function scan({ step = 1, same = 0.6, from = 0, to = length() } = {}) {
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
        if (!(current && likeness(f, current) >= same)) {
          const known = slides.find(s => likeness(f, s) >= Math.max(0.75, same));
          if (known) known.again = true;
          current = known || { start: f.t, end: f.t, frame: f };
          if (!known) slides.push(current);
        }
        current.end = f.t;
        if (f.still.length >= current.frame.still.length * 0.8) current.frame = f;   // the most complete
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
    state.done = true;
  }

  // --- What is shown for the screenshot ---------------------------------------------------
  function board(columns, items) {
    close();
    const o = document.createElement('div');
    o.id = 'v2r-board';
    o.style.cssText = `position:fixed;inset:0;z-index:99999;background:#111;display:grid;gap:4px;padding:4px;align-content:start;grid-template-columns:repeat(${columns},1fr)`;
    for (const [label, image, w, h] of items) {
      const cell = document.createElement('div'), c = document.createElement('canvas'), l = document.createElement('div');
      cell.style.cssText = 'position:relative;line-height:0';
      c.width = w; c.height = h; c.style.width = '100%';
      c.getContext('2d').drawImage(image, 0, 0, w, h);
      l.textContent = label;
      l.style.cssText = 'position:absolute;left:0;top:0;background:#ff0;color:#000;font:bold 13px/16px sans-serif;padding:0 4px';
      cell.append(c, l);
      o.append(cell);
    }
    document.body.append(o);
  }
  const close = () => document.getElementById('v2r-board')?.remove();

  // Page `n` of the slides found by scan(), 20 per page. A "+" means that it appears again later.
  function sheet(n = 0, columns = 4, rows = 5) {
    const size = columns * rows;
    board(columns, slides.slice(n * size, (n + 1) * size)
      .map(s => [clock(s.start) + '-' + clock(s.end) + (s.again ? ' +' : ''), s.frame.image, 320, 180]));
    return { slides: slides.length, pages: Math.ceil(slides.length / size), state };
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
    board(times.length > 1 ? 2 : 1, items);
    return items.map(i => i[0]);
  }

  async function wait4scan(seconds = 25) {   // a call cannot wait much longer than this
    for (let i = 0; i < seconds && !state.done; i++) await wait(1000);
    return { ...state, of: length(), slides: slides.length, ad: !!ad() };
  }

  return { details, transcript, scan, ready: wait4scan, sheet, show, close, state };
})();
  sessionStorage.setItem('v2r', `(${install})()`);   // to reload it in the next video of this tab
})();
