// Measures the light in one picture. Same code runs in a browser page (on a YouTube frame) and in Node (on our render),
// so SensBlox and our video are always measured the same way.  px = RGBA bytes, w*h pixels (use 90x120).
// Luma is 0-100 as seen on screen. a = green(-) to magenta(+), b = blue(-) to yellow(+), chroma = strength of colour.
function lightStats(px, w, h) {
  const n = w * h, Y = new Float32Array(n), A = new Float32Array(n), B = new Float32Array(n);
  const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; };
  const f = t => t > .008856 ? Math.cbrt(t) : 7.787 * t + 16 / 116;
  let black = 0, white = 0, chroma = 0, cen = 0, cn = 0, edge = 0, en = 0;
  const third = [0, 0, 0];
  for (let i = 0; i < n; i++) {
    const r = px[i * 4], g = px[i * 4 + 1], b = px[i * 4 + 2], R = lin(r), G = lin(g), Q = lin(b);
    const y = (.299 * r + .587 * g + .114 * b) / 2.55;
    const X = f((.4124 * R + .3576 * G + .1805 * Q) / .9505), V = f(.2126 * R + .7152 * G + .0722 * Q), Z = f((.0193 * R + .1192 * G + .9505 * Q) / 1.089);
    Y[i] = y; A[i] = 500 * (X - V); B[i] = 200 * (V - Z);
    chroma += Math.hypot(A[i], B[i]);
    if (y < 5) black++; if (y > 96) white++;
    const x = i % w, k = (i / w) | 0;
    if (x > w * .25 && x < w * .75 && k > h * .25 && k < h * .8) { cen += y; cn++; } else { edge += y; en++; }
    third[Math.min(2, (k * 3 / h) | 0)] += y;
  }
  const o = Array.from(Y.keys()).sort((p, q) => Y[p] - Y[q]), P = q => Y[o[Math.min(n - 1, (q * n) | 0)]];
  const tint = (s, e) => { let a = 0, b = 0; for (let i = (s * n) | 0; i < ((e * n) | 0); i++) { a += A[o[i]]; b += B[o[i]]; } const m = ((e * n) | 0) - ((s * n) | 0); return [a / m, b / m]; };
  const R1 = v => Math.round(v * 10) / 10;
  return { p5: R1(P(.05)), p25: R1(P(.25)), p50: R1(P(.5)), p75: R1(P(.75)), p95: R1(P(.95)), black: R1(black / n * 100), white: R1(white / n * 100), chroma: R1(chroma / n),
    dark: tint(0, .25).map(R1), light: tint(.75, 1).map(R1), centre: R1(cen / cn - edge / en), top: R1(third[0] / (n / 3)), mid: R1(third[1] / (n / 3)), low: R1(third[2] / (n / 3)) };
}
if (typeof module !== 'undefined') module.exports = { lightStats };
