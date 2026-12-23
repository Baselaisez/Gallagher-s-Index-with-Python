/* (v377-ML) THE LATE FILES OF THE MODELS (tools/ml/web/pack_web.py writes this list; --check proves it). They belong to the hosted copy only: the
   one-file reader, the APK and the test suite never ask for one. Each is named by its content and kept by the page in the cache «qissa-model»,
   which no update empties; a file of an older name goes when its successor is in. */
const MODEL377 = {};
const Files377 = {
  can(){ return Late374.on && /^https?:$/.test(location.protocol) && typeof DecompressionStream === "function"; },
  saver(){ const c = navigator.connection; return !!(c && (c.saveData || /(^|-)[23]g$/.test(c.effectiveType || ""))); },
  async cache(){ try { return window.caches ? await caches.open("qissa-model") : null; } catch (e) { return null; } },
  async has(...ks){ const c = await this.cache(); if (!c) return false; for (const k of ks) if (!(await c.match(MODEL377[k][0]).catch(() => null))) return false; return true; },
  // the bytes of one file: from the device, else from the site (told as they come), and then kept
  async get(k, on, signal){ const [n, size] = MODEL377[k], c = await this.cache(), hit = c && await c.match(n).catch(() => null); if (hit) { const b = await hit.arrayBuffer(); if (b.byteLength === size) { if (on) on(size); return b; } }
    const r = await fetch(n, { signal }); if (!r.ok || !r.body) throw new Error(n + " " + r.status); const u = new Uint8Array(size), rd = r.body.getReader(); let at = 0;
    for (;;) { const { done, value } = await rd.read(); if (done) break; if (at + value.length > size) throw new Error("not the file " + n); u.set(value, at); at += value.length; if (on) on(at); } if (at !== size) throw new Error("cut off " + n);
    if (c) { try { await c.put(n, new Response(u, { headers: { "content-type": /\.js$/.test(n) ? "text/javascript" : "application/octet-stream" } })); const stem = "/model/" + k + "-"; for (const q of await c.keys()) if (q.url.includes(stem) && !q.url.endsWith(n)) await c.delete(q); } catch (e) {} }
    return u.buffer; },
};
/* the second table: asked for once the whole shelf is in, never on data-saver. Until it is there, and wherever it cannot be, the first table answers alone. */
New374.late = async function(){ if (this.D || this.asked || !MODEL377.second || !Files377.can() || (Files377.saver() && !(await Files377.has("second")))) return; this.asked = true;
  try { const b = await Files377.get("second"); this.take(JSON.parse(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("gzip"))).text())); window.__second377 = performance.now(); } catch (e) { this.asked = false; addEventListener("online", () => this.late(), { once: true }); } };
if (Late374.on) { const go = () => setTimeout(() => New374.late(), 1500); if (BODY341.ready()) go(); else BODY341.wait(go, undefined, "count:second377"); }
