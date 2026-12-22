// Clip planner: decides where each clip changes, from word timings.
// Pure function, no imports: the same code runs in Node (plan_clips.mjs) and in the browser,
// where it was tuned against Baseplate's real cuts (see BASEPLATE_CLIP_RULES.md).
//
// words: [{ t: startSeconds, w: "word,", line, cut }]  punctuation kept: it marks the phrases.
//        line = script line number (optional): each script line gets its own picture.
//        cut  = true forces a clip change on this word (optional).
// end:   when the last clip ends (seconds).
function planClips(words, end, opts) {
  const o = Object.assign({
    target: 1.1,         // seconds a clip should last
    min: 0.45, max: 3.0, // hard limits
    lead: 0,             // cut this many seconds before the word is spoken
    wLen: 1.0,           // how strongly clips are pulled to the target length
    cSentence: 0, cPhrase: 0.05, cJoin: 0.2, cMid: 0.9, cBad: 1.4, // price of cutting there
    cMiss: 0.8,          // price of letting a new sentence start inside a running clip
    cLine: 3,            // price of running a clip on into the next script line
    targetAt: null,      // optional function(seconds) -> target length
  }, opts || {});
  const JOIN = /^(and|but|so|because|when|until|then|with|without|except|nobody|like|for|all)$/i;
  const HANG = /^(the|a|an|my|his|her|their|our|your|of|to|in|on|at|for|with|from|into|and|but|or|so|is|was|are|were|i|he|she|they|we|it|if|that|who|every|no|not|be|by|as|under|than)$/i;
  const n = words.length;
  const clean = s => s.replace(/[^\w']/g, '');
  const kind = i => {
    if (i === 0) return 'sentence';
    const p = words[i - 1].w;
    if (/[.?!]["”’']?$/.test(p)) return 'sentence';
    if (/[,;:—–-]["”’']?$/.test(p)) return 'phrase';
    if (HANG.test(clean(p))) return 'bad';
    return JOIN.test(clean(words[i].w)) ? 'join' : 'mid';
  };
  const K = words.map((_, i) => kind(i));
  const price = { sentence: o.cSentence, phrase: o.cPhrase, join: o.cJoin, mid: o.cMid, bad: o.cBad };
  const T = i => i === 0 ? 0 : i >= n ? end : Math.max(0, words[i].t - o.lead);
  const best = new Array(n + 1).fill(Infinity), from = new Array(n + 1).fill(-1);
  best[0] = 0;
  for (let j = 1; j <= n; j++) {
    let miss = 0;
    for (let i = j - 1; i >= 0; i--) {
      const d = T(j) - T(i);
      if (d > o.max && i < j - 1) break;
      const tg = o.targetAt ? o.targetAt(T(i)) : o.target;
      const len = Math.log(Math.max(d, 0.05) / tg);
      let c = best[i] + o.wLen * len * len + miss + (j < n && !words[j].cut ? price[K[j]] : 0);
      if (d < 0.3) c += 4; else if (d < o.min) c += 1;
      if (c < best[j]) { best[j] = c; from[j] = i; }
      if (words[i].cut) miss += 100;
      else if (i && words[i].line !== undefined && words[i].line !== words[i - 1].line) miss += o.cLine;
      else if (K[i] === 'sentence') miss += o.cMiss;
    }
  }
  const cuts = [];
  for (let j = n; j > 0; j = from[j]) cuts.unshift(from[j]);
  return cuts.map((i, k) => {
    const j = k + 1 < cuts.length ? cuts[k + 1] : n;
    return { n: k + 1, start: T(i), end: T(j), dur: T(j) - T(i), cutOn: K[i], first: i, last: j - 1,
             text: words.slice(i, j).map(w => w.w).join(' ') };
  });
}
