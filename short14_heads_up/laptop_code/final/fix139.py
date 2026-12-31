import json, os, shutil, sys
from PIL import Image
R = 'SHORT14_FOLDER/'
if sys.argv[1] == 'light':
    p = R + 'src/ClipsA.luau'; t = open(p, encoding='utf8', newline='').read()
    for a, b in [('arms = {RH = lt}}) bellLight(1.8) do', 'arms = {RH = lt}}) bellLight(.5) do'), ('C3(226, 214, 240), 1.5, 13, 75) end E.ev(.30) C.flush() local q = lin(f, 5092, 5124)', 'C3(226, 214, 240), 1.2, 13, 75) end E.ev(.12) C.flush() local q = lin(f, 5092, 5124)'), ('C3(236, 226, 226), .45, 18, 34)', 'C3(236, 226, 226), .28, 18, 34)')]:
        assert t.count(a) == 1, (t.count(a), a); t = t.replace(a, b)
    open(p, 'w', encoding='utf8', newline='').write(t)
    os.makedirs(R + 'film/k4_white', exist_ok=True)
    for n in range(5092, 5124): os.replace(R + 'film/k4/%05d.jpg' % n, R + 'film/k4_white/%05d.jpg' % n)
    q = open(R + 'look/queue.txt').read(); assert q.count('END') == 1; open(R + 'look/queue.txt', 'w').write(q.replace('END', '5092-5123\nEND')); print('light changed, 32 pictures queued again')
    c = json.load(open(R + 'final/heads_up_full_clips.json', encoding='utf8')); c = c if isinstance(c, list) else list(c.values())[0]; print([x for x in c if '4648' <= str(x) or 1][:1])
    print([x for x in c if any(isinstance(v, (int, float)) and (4600 <= v <= 4680 or 153.3 <= v <= 156) for v in (x.values() if isinstance(x, dict) else x))])
else:
    a, b = int(sys.argv[2]), int(sys.argv[3])
    for n in range(a, b + 1):
        q = Image.open(R + 'film/k4/%05d.jpg' % n); W, H = q.size; q.crop((W - round(W * .955), 0, W, round(H * .955))).resize((W, H), Image.LANCZOS).save(R + 'film/k4fix/%05d.jpg' % n, quality=96, subsampling=2)
    print('fixed', a, b)
