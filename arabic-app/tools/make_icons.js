/**
 * Render the app icons from the logo's own drawing (tools/logo/full.svg, the owner's choice of 24 Dec 2026: an open book that is also the letter ق),
 * so the shape and the colours live in one place and every size is the same drawing.
 *
 *   NODE_PATH=<node_modules> CHROMIUM_PATH=<chrome> node tools/make_icons.js [--android android/app/src/main/res]
 *
 * Without --android it writes prototype/icons/*.png (favicon.svg stands beside them and is drawn by hand: it follows the dark theme). Re-run only when
 * the design changes; the PNGs are committed, because a build that needs a browser to produce an icon is a build that breaks on someone else's machine.
 *
 * tools/logo: full.svg (the square icon, full bleed), mark.svg (the mark alone, one colour), lockup.svg (the mark with the two words).
 */
const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');

const OUT = path.resolve(__dirname, '..', 'prototype', 'icons');
const FULL = fs.readFileSync(path.join(__dirname, 'logo', 'full.svg'), 'utf8');
const GROUND = /<path fill="#0f5c4a" d="M0 0H512V512H0Z"\/>\s*/;
if (!GROUND.test(FULL)) throw new Error('tools/logo/full.svg: the green ground is not its first path');
const MARK = FULL.replace(GROUND, '');          // cream and gold on nothing: Android's adaptive foreground (its ground is values/ic_launcher_background.xml)

// The mark's corners lie on a circle of 472 of the drawing's 512 units. Android shows for certain only the middle 66 of an adaptive icon's 108 dp.
const FG = 62 / 108 * 512 / 472;
const page = (svg, k, round) => `<!doctype html><meta charset="utf-8"><style>html,body{margin:0;height:100%;background:transparent;overflow:hidden}body{display:grid;place-items:center}
  svg{display:block;width:${100 * k}vmin;height:${100 * k}vmin;${round ? 'border-radius:50%' : ''}}</style>${svg}`;

const ANDROID = (() => { const i = process.argv.indexOf('--android'); return i > 0 ? path.resolve(process.argv[i + 1]) : null; })();
const DENS = [['mdpi', 48, 108], ['hdpi', 72, 162], ['xhdpi', 96, 216], ['xxhdpi', 144, 324], ['xxxhdpi', 192, 432]];

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  const draw = async (file, size, html, clear) => { const p = await browser.newPage({ viewport: { width: size, height: size } });
    await p.setContent(html); await p.screenshot({ path: file, omitBackground: !!clear }); await p.close(); console.log('wrote ' + path.relative(process.cwd(), file)); };
  if (ANDROID) {
    for (const [d, launcher, fg] of DENS) {
      const dir = path.join(ANDROID, 'mipmap-' + d); fs.mkdirSync(dir, { recursive: true });
      await draw(path.join(dir, 'ic_launcher.png'), launcher, page(FULL, 1));
      await draw(path.join(dir, 'ic_launcher_round.png'), launcher, page(FULL, 1, true), true);
      await draw(path.join(dir, 'ic_launcher_foreground.png'), fg, page(MARK, FG), true);
    }
  } else {
    fs.mkdirSync(OUT, { recursive: true });
    for (const [file, size] of [['icon-192.png', 192], ['icon-512.png', 512], ['icon-maskable-512.png', 512], ['apple-touch-icon.png', 180]]) await draw(path.join(OUT, file), size, page(FULL, 1));
  }
  await browser.close();
})();
