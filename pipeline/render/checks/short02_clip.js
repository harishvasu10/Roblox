// Pairs of visible characters closer than a body width (root distance, same floor level) = clipping candidates.
const A = DBG.ALL.filter(c => { let o = c.root; while (o) { if (!o.visible) return false; o = o.parent; } return true; });
const names = new Map(Object.entries(DBG.C).map(([k, v]) => [v, k]));
const r = [];
for (let i = 0; i < A.length; i++) for (let j = i + 1; j < A.length; j++) {
  const a = A[i].root.position, b = A[j].root.position;
  const d = Math.hypot(a.x - b.x, a.z - b.z);
  if (d < 0.8 && Math.abs(a.y - b.y) < 1.2) r.push(`${names.get(A[i]) || 'extra'}~${names.get(A[j]) || 'extra'} ${d.toFixed(2)}`);
}
return r.join('; ');
