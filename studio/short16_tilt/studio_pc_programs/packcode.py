# packs the final text of the changed Studio modules and of my own programs as base64 text, and writes abi_changes.txt. Refuses anything that looks like a secret or an address of the home network
import zipfile, base64, hashlib, os, re, io, glob
S = r'C:\Users\HP\Downloads\roblox_studio_short16'; T = S + r'\tools'; O = S + r'\tilt_4k\code_out'; os.makedirs(O, exist_ok=True)
studio = [rf'film\{x}.luau' for x in 'TiltStage TiltClipsA TiltClipsB TiltClipsC TiltGlide TiltFilm Base Cast14 Street14 Street16 S5Props2 Kit16'.split()] + ['stage16.luau', 'place16.luau', 'kit16.luau']
prog = '''film16.py patch26.py patch27.py patch28.py patch29.py merge25.py start16.ps1 stopplay.ps1 save.ps1 lua.ps1 stills.ps1 guard2.ps1 missing.py places.txt rec_in4k.luau rec4k.ps1 film4k.ps1 rec_out4k.py work4k.py
queue4k.ps1 queue4kb.ps1 queue4kc.ps1 queue4kd.ps1 join_final.py final_check.py final_check2.py qcopy.py lightcheck.py singles.py gain4k.py recsheet2.py looksheet.py hands29.luau post29.luau touch24.luau joins24.luau carrytest.luau diff25.py packcode.py share4k_named.py'''.split()
txt = """Tilt (Short 16), final code from Studio PC, 1 January 2027. Base: kit r25 (sha256 85784598...).
The finished film: 2160 x 3840, 4,680 pictures, sha256 C815F3D6995FE0A4B82823BFFE57521FFABCB75A4E23ABE5EB4F98635BF2E1D7.

STUDIO MODULES (folder studio). film16.py makes them from the kit; its list PATCH holds every change to the kit, line by line.
TiltStage.luau    changed: a handover between two clips moves each person as one whole body and can go round the lamp post (E.carry, E.STAY, E.DETOUR). Why: arms and legs came apart and people went through the post. At 2482 Lily goes down first (-3, 0, -3.2), so that the boy's legs stay clear of her.
TiltClipsB.luau   changed: clip 72 Lily slides in from below (she popped up at 2393). Clip 73 Lily slides 2.1 farther out, clip 74 she hangs below the boy at z 28.4, his hand is a fist at W(LX - .45, 3.9, 31.9). Why: both grips must be seen; the post leans back, so the hand has to follow it.
TiltClipsC.luau   changed: clip 21 in the light "sunrise" instead of "day", as in the approved review. Clip 133 the row steps aside softly from 4539 (two people jumped).
Cast14.luau       changed: loads TiltCast. Street14.luau changed: names of the new day sky. Base.luau changed: one line, the hair mesh is loaded from our own content folder.
TiltClipsA, TiltGlide, TiltFilm: the same as in the kit, here only for completeness.
Street16, S5Props2, Kit16 (kit16), stage16, place16: ours, not in the kit. stage16: in the far views of the whole town the plant model puts its own arms, hands and fingers away (nohands), because the two big limbs of those views are there already and it had four. place16: the houses with straps by day are chosen by name, not by their order. Why: the order changes, and straps flashed for one picture at 622, 985 and 987.

PROGRAMS (folder programs)
start16, stopplay, save, lua, stills: load the film into Studio, stop Play, save, run a script, take still pictures.
film4k.ps1 > rec4k.ps1 > rec_in4k.luau: film a range in 4K in Play, streets and rooms apart, then once more what is missing. Stops if the film did not load cleanly.
missing.py: changed. Short later takes get a run-up of 12 pictures. Why: pictures filmed right after a camera jump can be too bright. The recorder skips pictures that are there, so for a real run-up they must be moved aside first.
work4k.py, rec_out4k.py: unpack the takes (pictures that are there are kept) and encode each piece once, captions in.
qcopy, lightcheck, singles, gain4k: small check copies; each clip's colour against the review; brightness of single pictures; one small gain for a first picture after a cut (used for 258, 1374 and 4231).
join_final.py: joins without encoding again and refuses missing, short or outdated pieces. The film was then joined a second time with exact 1/30 s time stamps:
  ffmpeg -f concat -safe 0 -i join_list.txt -i tilt_sound.m4a -map 0:v -map 1:a -c copy -bsf:v "setts=pts=round(PTS*TB*30)/(TB*30):dts=round(DTS*TB*30)/(TB*30):duration=1/(TB*30)" -video_track_timescale 15360 -t 156 -movflags +faststart tilt_final.mp4
final_check, final_check2: decode the whole film: number, black, repeated, right picture, colours, loudness.
share4k_named.py: the small home link; address, port and folder are given when it starts and are not in here.

KNOWN: the stone wall changes its tint at 2707 and 2746, the same in both takes; it comes from the engine.
NOT IN HERE: voice, music, sounds, meshes, pictures, passwords, the link.
"""
bad = re.compile(r'/[a-z0-9]{40,64}/|172\.20\.|192\.168\.|@gmail|ROBLOSECURITY|bearer |api[_-]?key|password\s*[=:]', re.I); b = io.BytesIO()
with zipfile.ZipFile(b, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.writestr('abi_changes.txt', txt)
    for d, l in (('studio', studio), ('programs', prog)):
        for f in l:
            if not os.path.exists(T + '\\' + f): print('not there', f); continue
            t = open(T + '\\' + f, 'rb').read(); m = bad.search(t.decode('utf8', 'replace'))
            if m and f != 'packcode.py': print('LEFT OUT, looks private:', f, m[0]); continue
            z.writestr(d + '/' + os.path.basename(f), t)
d = b.getvalue(); e = base64.encodebytes(d); open(O + r'\abi_final_code.zip', 'wb').write(d); open(O + r'\abi_final_code.b64.txt', 'wb').write(e); open(O + r'\abi_changes.txt', 'w', encoding='utf8', newline='\n').write(txt)
z = zipfile.ZipFile(io.BytesIO(base64.b64decode(e))); print('test', z.testzip(), len(z.namelist()), 'files'); print('zip', len(d), hashlib.sha256(d).hexdigest().upper()); print('b64', len(e), hashlib.sha256(e).hexdigest().upper()); print('changes', hashlib.sha256(open(O + r'\abi_changes.txt', 'rb').read()).hexdigest().upper())
for x in ('stage16', 'place16'): print(x, hashlib.sha256(open(T + rf'\{x}.luau', 'rb').read()).hexdigest()[:12], open(T + rf'\{x}.luau', encoding='utf8').read()[:110].replace('\n', ' | '))
