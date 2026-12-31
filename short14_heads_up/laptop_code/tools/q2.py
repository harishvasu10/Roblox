import re,glob
for f in sorted(glob.glob('SHORT14_FOLDER/src/S13[c-f].luau')):
    s=open(f,encoding='utf-8').read()
    for q in re.split(r'(?=\n\tS\[\d+\] = )',s):
        m=re.match(r'\n\tS\[(\d+)\]',q)
        if not m or int(m[1]) not in (17,24,27,41,42,46,47,48,49,52,53,54,55,56,60,70,78,79,80): continue
        q=q.split('\n\t---')[0]; z=re.findall(r'local \w+(?:, ?\w+)* = [^=]{0,60}?(?:snap|clamp|back|over)\((?:[^()]|\([^()]*\))*\)|snap\([^()]*\)|back\([^()]*\)|t [<>] [\d.]+|t - [\d.]+|K\.shake\([^)]*\)|for _, \w+ in \{[\d., ]+\}|\{[\d.]+(?:, [\d.]+)+\}',q)
        print('##',m[1],' ; '.join(dict.fromkeys(z))[:900])
