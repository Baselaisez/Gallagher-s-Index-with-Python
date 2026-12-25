/* (v377-ML) the vowelling model on the learner's own device, off the page's main thread. The page (Harekele377 in reader.html) fetches and keeps the
   files and hands their bytes over; nothing is fetched here but the runtime's own module, and nothing leaves the device.
   in:  { k: "open", net, rt }  → { k: "ready", ms } · { k: "read", id, words: [bare words], offers: [the page's own readings of an open word, or null], t, counts: [the books' counts of an open word, or null] }
   → { k: "read", id, f: [forms], s: [the same with their sukūns, to be shown], p: [lowest letter's probability], r: [[the word's likeliest office, its probability] …] or null when the net has no such head, ms }  (raw: true adds d, the letters' probabilities, for harekele_equal.py)
   any fault → { k: "fail", id?, why } */
let W377 = null;
const unzip377 = async b => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer());
async function open377(m) {
  const t0 = performance.now(), rt = await unzip377(m.rt); m.rt = null; let u = await unzip377(m.net); m.net = null;
  if (String.fromCharCode(...u.subarray(0, 4)) !== "Q377") throw new Error("not the model"); const n = new DataView(u.buffer).getUint32(4, true), h = JSON.parse(new TextDecoder().decode(u.subarray(8, 8 + n))), a = 8 + n, b = a + h.vocab;
  if (u.length !== b + h.onnx) throw new Error("not whole");
  ort.env.wasm.numThreads = 1; ort.env.wasm.wasmBinary = rt; ort.env.logLevel = "error";
  const P = new FtWeb.Pieces(FtWeb.loadVocab(new TextDecoder().decode(u.subarray(a, b))), h.meta), s = await ort.InferenceSession.create(u.subarray(b), { executionProviders: ["wasm"], graphOptimizationLevel: "all" });
  ort.env.wasm.wasmBinary = undefined; u = null; W377 = { P, s, meta: h.meta }; return Math.round(performance.now() - t0); }
let line377 = Promise.resolve();   // one at a time, in the order asked
onmessage = e => { const m = e.data; line377 = line377.then(async () => { try {
  if (m.k === "open") postMessage({ k: "ready", ms: await open377(m) });
  else if (m.k === "read" && m.words) { const t0 = performance.now(), { probs } = await FtWeb.readRow(W377.s, ort, W377.P, m.words, W377.meta), r = FtWeb.forms(m.words, probs.diac, W377.meta.labels.diac, W377.meta.calibration_T.diac, m.offers, m.t, m.counts);
    postMessage({ k: "read", id: m.id, f: r.map(x => x.f), s: r.map(x => FtWeb.dress(x.f).replace(/^\u0628(?=\u0646)/, '\u0628\u0652')), p: r.map(x => x.p), r: probs.role ? probs.role.map(q => FtWeb.best(q, W377.meta.labels.role, W377.meta.calibration_T.role)) : null, ms: Math.round(performance.now() - t0), d: m.raw ? probs.diac : undefined }); }
} catch (x) { postMessage({ k: "fail", id: m.id, why: String(x && x.message || x) }); } }); };
