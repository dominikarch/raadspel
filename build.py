# Builds the stand-alone iPad app page (docs/) from the game (index.html).
# index.html stays the one source; run this after every change: python3 build.py
from pathlib import Path
import time
here = Path(__file__).parent
game = (here / 'index.html').read_text()
head = '''<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, user-scalable=no">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Lily's spelletjes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#fff7e8">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" href="icon-192.png">
<link rel="manifest" href="manifest.webmanifest">
<style>[hidden]{display:none!important} body{padding-top:max(16px, env(safe-area-inset-top))!important}</style>
<script>
''' + (here / 'lang.js').read_text() + '''
</script>
<script>
''' + (here / 'help.js').read_text() + '''
</script>
<script>
''' + (here / 'kaart' / 'card.js').read_text() + '''
</script>
'''
tail = '''
<script>
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
</script>
</body>
</html>
'''
# One version stamp for the page (shown on the welcome screen) and the offline helper
version = time.strftime('%Y%m%d%H%M%S')
game = game.replace('__VERSION__', time.strftime('%d-%m %H.%M'))

# The game's <style> block ends the head; everything after it is the body
cut = game.index('</style>') + len('</style>')
page = head + game[:cut] + '\n</head>\n<body>\n' + game[cut:] + tail
(here / 'docs' / 'index.html').write_text(page)

# The hand pictures of the Nagelsalon
import shutil
(here / 'docs' / 'hands').mkdir(exist_ok=True)
hands = sorted(p.name for p in (here / 'hands').glob('*.jpg'))
for name in hands:
    shutil.copy(here / 'hands' / name, here / 'docs' / 'hands' / name)

# The Wirusy card pictures
(here / 'docs' / 'cards').mkdir(exist_ok=True)
cards = sorted(p.name for p in (here / 'cards').glob('*.jpg'))
for name in cards:
    shutil.copy(here / 'cards' / name, here / 'docs' / 'cards' / name)

# The Halloween pumpkin pictures
(here / 'docs' / 'pompoen').mkdir(exist_ok=True)
pompoen = sorted(p.name for p in (here / 'pompoen').glob('*') if p.suffix in ('.webp', '.jpg'))
for name in pompoen:
    shutil.copy(here / 'pompoen' / name, here / 'docs' / 'pompoen' / name)

# The Gwint card pictures (not kept offline in advance: there are many; the iPad keeps the ones it has shown)
(here / 'docs' / 'gwint').mkdir(exist_ok=True)
for f in (here / 'gwint').glob('*.webp'):
    shutil.copy(f, here / 'docs' / 'gwint' / f.name)

# The Spookkaarten pictures
(here / 'docs' / 'kleur').mkdir(exist_ok=True)
kleur = sorted(p.name for p in (here / 'kleur').glob('*.jpg'))
for name in kleur:
    shutil.copy(here / 'kleur' / name, here / 'docs' / 'kleur' / name)

# The Spookbom pictures
(here / 'docs' / 'bom').mkdir(exist_ok=True)
bom = sorted(p.name for p in (here / 'bom').glob('*.jpg'))
for name in bom:
    shutil.copy(here / 'bom' / name, here / 'docs' / 'bom' / name)
(here / 'docs' / 'bom2').mkdir(exist_ok=True)
bom2 = sorted(p.name for p in (here / 'bom2').glob('*.jpg'))
for name in bom2:
    shutil.copy(here / 'bom2' / name, here / 'docs' / 'bom2' / name)

# The Vrolijke kaarten pictures
(here / 'docs' / 'fun').mkdir(exist_ok=True)
funimg = sorted(p.name for p in (here / 'fun').glob('*.jpg'))
for name in funimg:
    shutil.copy(here / 'fun' / name, here / 'docs' / 'fun' / name)

# The Sinterklaas picture
(here / 'docs' / 'sint').mkdir(exist_ok=True)
shutil.copy(here / 'sint' / 'sint.jpg', here / 'docs' / 'sint' / 'sint.jpg')
shutil.copy(here / 'sint' / 'run.jpg', here / 'docs' / 'sint' / 'run.jpg')

# Chica and Lucy in their cars (Uitparkeren)
(here / 'docs' / 'park').mkdir(exist_ok=True)
for name in ('chica.jpg', 'lucy.jpg'):
    shutil.copy(here / 'park' / name, here / 'docs' / 'park' / name)

# The reken-maatjes of Cijferen
(here / 'docs' / 'maatjes').mkdir(exist_ok=True)
maatjes = sorted(p.name for p in (here / 'maatjes').glob('*.jpg'))
for name in maatjes:
    shutil.copy(here / 'maatjes' / name, here / 'docs' / 'maatjes' / name)

# Kaarten maken: the page that opens a card from a link, its fonts, and the pictures of the sailing theme
(here / 'docs' / 'kaart.html').write_text((here / 'kaart' / 'kaart.html').read_text().replace('/*CARD*/', (here / 'kaart' / 'card.js').read_text()))
(here / 'docs' / 'kaart' / 'fonts').mkdir(parents=True, exist_ok=True)
kaartfonts = sorted(p.name for p in (here / 'kaart' / 'fonts').glob('*'))
for name in kaartfonts:
    shutil.copy(here / 'kaart' / 'fonts' / name, here / 'docs' / 'kaart' / 'fonts' / name)
(here / 'docs' / 'zeilen').mkdir(exist_ok=True)
zeilen = sorted(p.name for p in (here / 'zeilen').glob('*'))
for name in zeilen:
    shutil.copy(here / 'zeilen' / name, here / 'docs' / 'zeilen' / name)

# The voices of the Cijferen tutorials (not kept offline in advance: they load when played)
if (here / 'tut').exists():
    shutil.copytree(here / 'tut', here / 'docs' / 'tut', dirs_exist_ok=True, ignore=shutil.ignore_patterns('*.py', '*.json'))

# The chess piece pictures
(here / 'docs' / 'pieces').mkdir(exist_ok=True)
pieces = sorted(p.name for p in (here / 'pieces').glob('*.png'))
for name in pieces:
    shutil.copy(here / 'pieces' / name, here / 'docs' / 'pieces' / name)

(here / 'docs' / 'manifest.webmanifest').write_text('''{
  "name": "Lily's spelletjes",
  "short_name": "Lily's spelletjes",
  "start_url": "./",
  "display": "standalone",
  "background_color": "#fff7e8",
  "theme_color": "#fff7e8",
  "icons": [
    {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
    {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"}
  ]
}
''')

# Offline: keep a copy of the game on the iPad. A new version number makes the iPad fetch the update.
(here / 'docs' / 'sw.js').write_text(f'''const CACHE = 'raadspel-{version}';
const FILES = ['./', 'index.html', 'manifest.webmanifest', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png', {', '.join(repr('hands/' + h) for h in hands)}, {', '.join(repr('pieces/' + x) for x in pieces)}, {', '.join(repr('cards/' + x) for x in cards)}, {', '.join(repr('pompoen/' + x) for x in pompoen)}, {', '.join(repr('kleur/' + x) for x in kleur)}, {', '.join(repr('bom/' + x) for x in bom)}, {', '.join(repr('bom2/' + x) for x in bom2)}, {', '.join(repr('fun/' + x) for x in funimg)}, 'sint/sint.jpg', 'sint/run.jpg', 'park/chica.jpg', 'park/lucy.jpg', {', '.join(repr('maatjes/' + x) for x in maatjes)}, 'kaart.html', {', '.join(repr('kaart/fonts/' + x) for x in kaartfonts if x.endswith('.woff2'))}, {', '.join(repr('zeilen/' + x) for x in zeilen if x != 'og.jpg')}];
self.addEventListener('install', e => {{
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
}});
self.addEventListener('activate', e => {{
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
}});
// Online first, so updates arrive; the saved copy when there is no internet.
// 'no-cache' makes the iPad ask GitHub whether the game changed, instead of reusing a copy for 10 minutes.
self.addEventListener('fetch', e => {{
  if (e.request.method !== 'GET') return;
  const sameSite = new URL(e.request.url).origin === self.location.origin;
  e.respondWith((sameSite ? fetch(e.request.url, {{ cache: 'no-cache' }}) : fetch(e.request)).then(r => {{
    const copy = r.clone();
    caches.open(CACHE).then(c => c.put(e.request, copy));
    return r;
  }}).catch(() => caches.match(e.request, {{ ignoreSearch: true }})));
}});
''')
print('built docs/')
