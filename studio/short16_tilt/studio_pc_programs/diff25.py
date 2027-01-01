# which Studio modules differ from the kit r25, and how
import zipfile, glob, os, re, difflib
S = r'C:\Users\HP\Downloads\roblox_studio_short16'; z = zipfile.ZipFile(S + r'\film_in\r25.zip'); stem = lambda p: re.split(r'[\\/]', p)[-1].split('.')[0].lower(); fx = lambda b: b.decode('utf8', 'replace').replace('\r\n', '\n').strip()
print([(i.filename, i.file_size) for i in z.infolist()][:80])
k = {stem(i.filename): fx(z.read(i)) for i in z.infolist() if re.search(r'\.(lua|luau|txt)$', i.filename)}
n = {stem(p): (p, fx(open(p, 'rb').read())) for p in glob.glob(S + r'\tools\film\*.luau') + [S + rf'\tools\{x}.luau' for x in ('stage16', 'place16', 'kit16')]}
for s, (p, t) in n.items():
    if s not in k: print('NOT IN KIT', os.path.basename(p), len(t)); continue
    if t == k[s]: print('same', os.path.basename(p)); continue
    a, b = k[s].split('\n'), t.split('\n'); d = [l for l in difflib.unified_diff(a, b, lineterm='', n=0) if l[:1] in '+-' and l[:3] not in ('+++', '---')]; print('CHANGED', os.path.basename(p), sum(l[0] == '-' for l in d), 'lines out', sum(l[0] == '+' for l in d), 'in')
