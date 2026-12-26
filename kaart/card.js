// The birthday card: themes, wishes, fonts, drawing, the link and the print page.
// Used by the card maker in the app (index.html) and by the page the receiver opens (kaart.html). build.py puts it in both.
//
// A NEW THEME = one more entry in THEMES: backgrounds, picture groups, emoji, wishes in four languages, and how the
// card opens for the receiver ('sail' = blow the boat across the lake, 'gift' = tap the present open).
window.CARD = (function () {
  const W = 600, H = 800;
  const list = (p, n) => Array.from({ length: n }, (_, i) => p + (i + 1));

  const THEMES = {
    zeilen: {
      icon: '⛵', name: 'Zeilen', sub: 'Meer, bootjes en wind', lang: 'pl', open: 'sail', font: 'caveat', ink: '#ffffff',
      backs: list('z-bg-', 8),
      pics: [['Boten', list('z-a', 9)], ['Dieren', list('z-b', 9)], ['Feest', list('z-c', 9)], ['Buiten', list('z-d', 9)]],
      emoji: ['⛵', '⚓', '🌊', '🐟', '🦆', '🌲', '☀️', '🌬️', '🎈', '🎉', '🎁', '🎂', '⭐', '💖', '🌈', '👑'],
      wishes: {
        pl: ['Sto lat, Wujku! Stopy wody pod kilem!', 'Ahoj, Wujku! Zabierzesz mnie na łódkę?', 'Dziś Ty jesteś kapitanem, a ja pilnuję tortu!', 'Mniej komarów, więcej wiatru! Sto lat!',
             'Jeszcze jedna świeczka, a łódka dalej nie tonie!', 'Niech wiatr zawsze wieje tam, gdzie chcesz płynąć.', 'Kolejny rok na pokładzie! Płyń dalej, Kapitanie Wujku!'],
        nl: ['Gefeliciteerd, oom! Behouden vaart!', 'Ahoi, oom! Mag ik mee op je boot?', 'Vandaag ben jij de kapitein en bewaak ik de taart!', 'Minder muggen, meer wind! Hoera!',
             'Weer een kaarsje erbij, en de boot drijft nog steeds!', 'Dat de wind altijd waait waar jij heen wilt.', 'Weer een jaar aan boord! Vaar lekker door, kapitein!'],
        en: ['Happy birthday, uncle! Fair winds!', 'Ahoy, uncle! Will you take me sailing?', "Today you're the captain, and I'm guarding the cake!", 'Fewer mosquitoes, more wind! Hooray!',
             'One more candle, and the boat still floats!', 'May the wind always blow where you want to sail.', 'Another year on board! Sail on, Captain!'],
        sk: ['Všetko najlepšie, ujo! Dobrý vietor do plachiet!', 'Ahoj, ujo! Vezmeš ma na loďku?', 'Dnes si kapitán ty a ja strážim tortu!', 'Menej komárov, viac vetra! Hurá!',
             'Ešte jedna sviečka a loďka sa stále nepotápa!', 'Nech vietor vždy fúka tam, kam chceš plávať.', 'Ďalší rok na palube! Plávaj ďalej, kapitán!'],
      },
    },
    monsters: {
      icon: '👾', name: 'Monsters', sub: 'Verjaardag, feest of Halloween', lang: null, open: 'gift', font: 'baloo', ink: '#e8344e',
      backs: ['c-birthday', 'c-party', 'c-love', 'c-halloween', 'c-hotel', 'c-hotel2', 'hs-real', 'hs-3d', 'hs-comic', 'hs-cartoon', 'hs-water', 'hs-anime', 'hs-clay', 'hs-paper', 'hs-pixel', 'hs-poster'],
      pics: [['Monsters', ['mine', 'h-vampire', 'h-vampgirl', 'h-wolf', 'h-mummy', 'h-blob', 'h-big', 'h-invisible', 'mon-purple', 'mon-green', 'mon-blue', 'mon-orange', 'f-ghost', 'f-cat', 's-bat', 's-ghost', 's-cat', 's-owl', 's-spider']],
             // the same characters drawn in different styles (Nano Banana Pro)
             ['Echt', ['girl', 'vampire', 'mummy', 'giant', 'invisible', 'cat'].map(x => 'ch-real-' + x)],
             ...[['3d', '3D'], ['comic', 'Strip'], ['cartoon', 'Tekenfilm'], ['water', 'Waterverf'], ['anime', 'Anime'], ['clay', 'Klei'], ['paper', 'Papier'], ['pixel', 'Pixels'], ['poster', 'Oude poster']]
               .map(([k, n]) => [n, [`ch-${k}-girl`, `ch-${k}-wolf`]])],
      emoji: ['🎈', '🎉', '🎁', '🎂', '🧁', '🎊', '⭐', '✨', '💖', '🌈', '🎃', '👻', '🦇', '🕷️', '🍬', '🍭', '🍫', '🌙', '🔮', '💀', '🌸', '🦄', '👑', '🎀'],
      wishes: {
        nl: ['Gefeliciteerd!', 'Hiep hiep hoera!', 'Fijne verjaardag, monster!', 'Ik vind jou lief', 'Je bent een lief monster', 'Welkom in het monsterhotel!', 'Groetjes van je monster', 'Happy Halloween!', 'Boe!', 'Snoep of je leven!'],
        pl: ['Wszystkiego najlepszego!', 'Hip hip hurra!', 'Wesołych urodzin, potworze!', 'Lubię cię', 'Jesteś kochanym potworem', 'Witaj w hotelu potworów!', 'Pozdrowienia od twojego potwora', 'Wesołego Halloween!', 'Buu!', 'Cukierek albo psikus!'],
        en: ['Congratulations!', 'Hip hip hooray!', 'Happy birthday, monster!', 'I like you', "You're a sweet monster", 'Welcome to the monster hotel!', 'Love from your monster', 'Happy Halloween!', 'Boo!', 'Trick or treat!'],
        sk: ['Blahoželám!', 'Hip hip hurá!', 'Všetko najlepšie, príšerka!', 'Mám ťa rád', 'Si milá príšerka', 'Vitaj v hoteli príšer!', 'Pozdravy od tvojej príšerky', 'Veselý Halloween!', 'Bú!', 'Koledu alebo vyvediem!'],
      },
    },
  };

  // The fonts are our own copies (free, SIL Open Font License), with every Dutch, Polish and Slovak letter. up: optical size.
  const FONTS = {
    caveat: { name: 'Vlotte pen', family: 'CardCaveat', file: 'caveat', up: 1.25 },
    indie: { name: 'Kinderhand', family: 'CardIndie', file: 'indie', up: 1 },
    patrick: { name: 'Netjes', family: 'CardPatrick', file: 'patrick', up: 1.1 },
    playwrite: { name: 'Schoolschrift', family: 'CardPlaywrite', file: 'playwrite', up: .82 },
    baloo: { name: 'Vrolijk', family: 'CardBaloo', file: 'baloo', up: 1 },
  };
  const INKS = ['#e8344e', '#b05cff', '#2f6fd6', '#1c3f6e', '#2fb06c', '#ff9f43', '#2b2140', '#ffffff'];
  const BACK_STYLES = [['match', 'Zelfde als voorkant'], ['paper', 'Perkament'], ['night', 'Nacht'], ['white', 'Wit']];

  const css = document.createElement('style');
  css.textContent = Object.values(FONTS).map(f => `@font-face{font-family:${f.family};src:url(kaart/fonts/${f.file}.woff2) format("woff2");font-display:swap}`).join('');
  document.head.appendChild(css);
  const fontOf = k => FONTS[k] || FONTS.baloo;
  const fontCss = (k, px) => `${(px * fontOf(k).up).toFixed(1)}px ${fontOf(k).family}, "Baloo 2", "Comic Sans MS", system-ui, sans-serif`;
  const loadFont = k => document.fonts.load(`40px ${fontOf(k).family}`, 'AĄłČľ').catch(() => {});

  // --- pictures ---
  const pics = {};
  const src = (k, small) => k.startsWith('z-') ? `zeilen/${k.slice(2)}${small && k.startsWith('z-bg') ? '-s' : ''}.${k.startsWith('z-bg') ? 'jpg' : 'webp'}`
    : `pompoen/${k}.${/^([bc]|hs)-/.test(k) ? 'jpg' : 'webp'}`;
  function pic(k, then) {
    let p = pics[k];
    if (!p) { p = pics[k] = { im: new Image(), wait: [] }; p.done = new Promise(ok => { p.im.onload = p.im.onerror = () => { p.wait.splice(0).forEach(f => f()); ok(); }; }); p.im.src = src(k); }
    if (then && !p.im.complete && !p.wait.includes(then)) p.wait.push(then);
    return p.im;
  }
  // Waits until every picture and font of a card is there (before a photo, a print or opening the card)
  function ready(card) {
    const keys = [card.back, ...card.items.map(i => i.k)].filter(k => k && k !== 'mine');
    keys.forEach(k => pic(k));
    return Promise.all([...keys.map(k => pics[k].done), ...new Set([card.backFont, ...card.items.map(i => i.t === 'tx' && i.font)].filter(Boolean))].map(x => typeof x === 'string' ? loadFont(x) : x));
  }

  // --- words ---
  // A text on the front: at most 480 wide at size 48, so a long wish becomes two or three lines
  function textLines(ctx, it) {
    ctx.font = fontCss(it.font, 48);
    const out = [];
    for (const para of String(it.text).split('\n')) {
      let line = '';
      for (const word of para.split(/\s+/)) {
        const next = line ? line + ' ' + word : word;
        if (line && ctx.measureText(next).width > 480) { out.push(line); line = word; } else line = next;
      }
      out.push(line);
    }
    return { list: out, w: Math.max(...out.map(l => ctx.measureText(l).width)) + 20, lh: 58 };
  }
  // The long text on the back: letters as big as fit
  function wrap(ctx, text, font, maxW, maxH) {
    for (let size = 50; ; size -= 2) {
      const lh = size * 1.3, out = [];
      ctx.font = fontCss(font, size);
      for (const para of text.split('\n')) {
        if (!para.trim()) { out.push(''); continue; }
        let line = '';
        for (const word of para.split(/\s+/)) {
          const next = line ? line + ' ' + word : word;
          if (line && ctx.measureText(next).width > maxW) { out.push(line); line = word; } else line = next;
        }
        out.push(line);
      }
      const h = out.reduce((sum, l) => sum + (l ? lh : lh * .55), 0);
      if (h <= maxH || size <= 14) return { list: out, font: fontCss(font, size), lh, h };
    }
  }

  // --- drawing (always in 600 × 800 units; scale the canvas for a sharper picture) ---
  function size(ctx, it, mine) {
    ctx.save(); ctx.noTranslate = true;
    let r;
    if (it.t === 'tx') { const t = textLines(ctx, it); r = [t.w * it.s, (t.list.length * t.lh + 6) * it.s]; }
    else if (it.e) r = [120 * it.s, 120 * it.s];
    else {
      const im = it.k === 'mine' ? mine : pic(it.k), w = 220 * it.s, w0 = im && (im.naturalWidth || im.width), h0 = im && (im.naturalHeight || im.height);
      r = [w, w0 ? w * h0 / w0 : w];
    }
    ctx.noTranslate = false; ctx.restore();
    return r;
  }
  function backdrop(ctx, card, again) {
    const bg = pic(card.back, again);
    if (bg.naturalWidth) {                               // fills the card, cut evenly at the sides if the shape differs
      const k = Math.max(W / bg.naturalWidth, H / bg.naturalHeight), w = bg.naturalWidth * k, h = bg.naturalHeight * k;
      ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.clip(); ctx.drawImage(bg, (W - w) / 2, (H - h) / 2, w, h); ctx.restore();
    } else { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#bfe6ff'); g.addColorStop(.6, '#fff0d0'); g.addColorStop(.61, '#5aa9d6'); g.addColorStop(1, '#2f7fb5'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
  }
  function front(ctx, card, o = {}) {
    backdrop(ctx, card, o.again);
    card.items.forEach((it, n) => {
      ctx.save(); ctx.noTranslate = true; ctx.translate(it.x, it.y); ctx.rotate(it.r || 0); if (it.flip) ctx.scale(-1, 1);
      if (it.t === 'tx') {
        const t = textLines(ctx, it);
        ctx.scale(it.s, it.s); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
        ctx.lineWidth = 9; ctx.strokeStyle = it.ink === '#ffffff' ? '#1c3f6e' : '#ffffff'; ctx.fillStyle = it.ink;
        const y = i => (i - (t.list.length - 1) / 2) * t.lh;
        t.list.forEach((l, i) => ctx.strokeText(l, 0, y(i))); t.list.forEach((l, i) => ctx.fillText(l, 0, y(i)));
      } else if (it.e) {
        ctx.font = `${Math.round(110 * it.s)}px system-ui, "Apple Color Emoji", sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#000';
        ctx.fillText(it.e, 0, 0);
      } else {
        const im = it.k === 'mine' ? o.mine : pic(it.k, o.again), [w, h] = size(ctx, it, o.mine);
        if (im && (im.naturalWidth || im.width)) ctx.drawImage(im, -w / 2, -h / 2, w, h);
      }
      ctx.noTranslate = false; ctx.restore();
      if (n === o.sel) {
        const [w, h] = size(ctx, it, o.mine);
        ctx.save(); ctx.translate(it.x, it.y); ctx.rotate(it.r || 0);
        ctx.strokeStyle = '#4aa3ff'; ctx.lineWidth = 4; ctx.setLineDash([12, 8]); ctx.strokeRect(-w / 2 - 6, -h / 2 - 6, w + 12, h + 12); ctx.restore();
      }
    });
  }
  // The back: the front picture made pale (or paper, night, white) with the text in the middle
  function back(ctx, card, o = {}) {
    const st = card.backStyle;
    if (st === 'match') {
      backdrop(ctx, card, o.again);
      ctx.fillStyle = 'rgba(255,255,255,.45)'; ctx.fillRect(0, 0, W, H);
      ctx.fillStyle = 'rgba(255,255,255,.9)'; ctx.beginPath(); ctx.roundRect(40, 50, W - 80, H - 100, 28); ctx.fill();
    } else if (st === 'paper') {
      ctx.fillStyle = '#f6ecd6'; ctx.fillRect(0, 0, W, H);
      ctx.strokeStyle = '#c9a86a'; ctx.lineWidth = 6; ctx.strokeRect(24, 24, W - 48, H - 48); ctx.lineWidth = 2; ctx.strokeRect(38, 38, W - 76, H - 76);
    } else if (st === 'night') {
      const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#12234a'); g.addColorStop(1, '#2b4a86'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
      ctx.strokeStyle = 'rgba(255,255,255,.35)'; ctx.lineWidth = 3; ctx.strokeRect(24, 24, W - 48, H - 48);
    } else { ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, W, H); ctx.strokeStyle = '#ddd'; ctx.lineWidth = 3; ctx.strokeRect(24, 24, W - 48, H - 48); }
    const text = card.backText.trim() || o.hint || ''; if (!text) return;
    ctx.save(); ctx.noTranslate = true; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillStyle = !card.backText.trim() ? '#9a8fb0' : st === 'night' && card.backInk === '#2b2140' ? '#ffffff' : st !== 'night' && card.backInk === '#ffffff' ? '#2b2140' : card.backInk;
    const t = wrap(ctx, text, card.backFont, W - 140, H - 160);
    ctx.font = t.font;
    let y = H / 2 - t.h / 2;
    for (const l of t.list) { if (l) ctx.fillText(l, W / 2, y + t.lh / 2); y += l ? t.lh : t.lh * .55; }
    ctx.noTranslate = false; ctx.restore();
  }
  function picture(card, side, k, mine) {
    const c = document.createElement('canvas'); c.width = W * k; c.height = H * k;
    const ctx = c.getContext('2d'); ctx.scale(k, k);
    (side === 'back' ? back : front)(ctx, card, { mine });
    return c;
  }

  // --- the link: the whole card sits behind the # of the address, so it never reaches a server ---
  const b64 = u => { let s = ''; for (const x of u) s += String.fromCharCode(x); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); };
  const unb64 = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
  const pipe = async (u, stream) => new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(stream)).arrayBuffer());
  const r2 = n => Math.round(n * 100) / 100;
  async function encode(card, from) {
    const data = [card.theme, card.lang, card.back, from || '',
      card.items.filter(i => i.k !== 'mine').map(i => [i.t === 'tx' ? 't' : i.e ? 'e' : 'k', i.text || i.e || i.k, Math.round(i.x), Math.round(i.y), r2(i.s), r2(i.r || 0), i.flip ? 1 : 0, ...(i.t === 'tx' ? [i.ink, i.font] : [])]),
      card.backText, card.backStyle, card.backInk, card.backFont];
    const u = new TextEncoder().encode(JSON.stringify(data));
    try { return '1' + b64(await pipe(u, new CompressionStream('deflate-raw'))); } catch (e) { return '0' + b64(u); }
  }
  // Anyone can make a link, so everything in it is checked against the lists above
  async function decode(s) {
    let u = unb64(s.slice(1)); if (s[0] === '1') u = await pipe(u, new DecompressionStream('deflate-raw'));
    const [theme, lang, bg, from, items, text, style, ink, font] = JSON.parse(new TextDecoder().decode(u));
    const T = Object.hasOwn(THEMES, theme) ? THEMES[theme] : null; if (!T) throw new Error('theme');
    const num = (n, a, b, d) => Number.isFinite(n) ? Math.min(b, Math.max(a, n)) : d, known = new Set(T.pics.flatMap(p => p[1]));
    const inkOk = c => INKS.includes(c) ? c : '#2b2140', fontOk = f => Object.hasOwn(FONTS, f) ? f : 'baloo';
    return { theme, lang: ['nl', 'pl', 'en', 'sk'].includes(lang) ? lang : 'en', back: T.backs.includes(bg) ? bg : T.backs[0], from: String(from || '').slice(0, 30),
      items: (Array.isArray(items) ? items : []).slice(0, 80).map(([t, v, x, y, s, r, f, c, fo]) => {
        const it = { x: num(x, -300, 900, 300), y: num(y, -300, 1100, 400), s: num(s, .25, 4, 1), r: num(r, -99, 99, 0), flip: !!f };
        if (t === 't') return { ...it, t: 'tx', text: String(v).slice(0, 200), ink: inkOk(c), font: fontOk(fo) };
        if (t === 'e') return T.emoji.includes(v) ? { ...it, t: 'pic', e: v } : null;
        return known.has(v) ? { ...it, t: 'pic', k: v } : null;
      }).filter(Boolean),
      backText: String(text || '').slice(0, 2000), backStyle: BACK_STYLES.some(b => b[0] === style) ? style : 'match', backInk: inkOk(ink), backFont: fontOk(font) };
  }

  // --- print: A4 on its side, folded once to A5. Page 1: outside (front on the right). Page 2: inside (the text on the right). ---
  async function printPdf(card, mine, from) {
    await ready(card);
    const PW = 2808, PH = 1986, mm = PW / 297;            // 240 dots per inch
    const page = draw => {
      const c = document.createElement('canvas'); c.width = PW; c.height = PH;
      const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, PW, PH); draw(x);
      x.strokeStyle = '#bbb'; x.lineWidth = 2;                // two small marks: fold here
      for (const [a, b] of [[4, 9], [201, 206]]) { x.beginPath(); x.moveTo(148.5 * mm, a * mm); x.lineTo(148.5 * mm, b * mm); x.stroke(); }
      const url = c.toDataURL('image/jpeg', .9); c.width = c.height = 0;
      return Uint8Array.from(atob(url.split(',')[1]), ch => ch.charCodeAt(0));
    };
    const right = (x, f) => { const h = 184 * mm, k = h / H; x.save(); x.translate(148.5 * mm + (148.5 * mm - W * k) / 2, 13 * mm); x.scale(k, k); x.beginPath(); x.rect(0, 0, W, H); x.clip(); f(x, card, { mine }); x.restore(); };
    const pages = [page(x => {
      right(x, front);
      if (from) { x.noTranslate = true; x.font = fontCss(card.backFont, 5.5 * mm); x.textAlign = 'center'; x.fillStyle = '#8a8a8a'; x.fillText('♥ ' + from, 74 * mm, 190 * mm); }
    })];
    if (card.backText.trim()) pages.push(page(x => right(x, back)));
    return pdf(pages, PW, PH);
  }
  function pdf(jpgs, w, h) {
    const enc = new TextEncoder(), parts = [], at = []; let len = 0;
    const put = x => { const u = typeof x === 'string' ? enc.encode(x) : x; parts.push(u); len += u.length; };
    const obj = (n, head, data) => { at[n] = len; put(`${n} 0 obj\n${head}\n`); if (data) { put('stream\n'); put(data); put('\nendstream\n'); } put('endobj\n'); };
    const A = 841.89, B = 595.28;
    put('%PDF-1.4\n');
    obj(1, '<</Type/Catalog/Pages 2 0 R/ViewerPreferences<</Duplex/DuplexFlipShortEdge>>>>');
    obj(2, `<</Type/Pages/Count ${jpgs.length}/Kids[${jpgs.map((_, i) => `${3 + i * 3} 0 R`).join(' ')}]>>`);
    jpgs.forEach((j, i) => {
      const n = 3 + i * 3, draw = `q ${A} 0 0 ${B} 0 0 cm /I Do Q`;
      obj(n, `<</Type/Page/Parent 2 0 R/MediaBox[0 0 ${A} ${B}]/Contents ${n + 1} 0 R/Resources<</XObject<</I ${n + 2} 0 R>>>>>>`);
      obj(n + 1, `<</Length ${draw.length}>>`, draw);
      obj(n + 2, `<</Type/XObject/Subtype/Image/Width ${w}/Height ${h}/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length ${j.length}>>`, j);
    });
    const x = len, count = at.length;
    put(`xref\n0 ${count}\n0000000000 65535 f \n${at.slice(1).map(o => String(o).padStart(10, '0') + ' 00000 n \n').join('')}trailer\n<</Size ${count}/Root 1 0 R>>\nstartxref\n${x}\n%%EOF`);
    return new Blob(parts, { type: 'application/pdf' });
  }

  return { W, H, THEMES, FONTS, INKS, BACK_STYLES, fontCss, loadFont, pic, src, ready, size, front, back, picture, encode, decode, printPdf };
})();
