---
name: roblox-real-motion
description: Use when planning, animating, filming or checking any Roblox Studio Short, so people, faces, gravity, backgrounds, sceneries and camera move like imzuppo.
---

# Real motion style (learned from @imzuppo)

Makes our Roblox Studio Shorts move and look like @imzuppo's: characters, faces, backgrounds, sceneries, camera, and real gravity for everything that falls.

**What stays ours, always:** our captions, our background song, our voice settings, our family and our stories. Never copy his people (crown hoodie), places, stories, words or logos. Learn HOW it moves, not WHAT it shows.

**How sure each number is:** [M] = measured on his pictures, [E] = read by eye, [G] = our guess. Status 2 Jan 2027: first Studio test filmed on HP HK (Short 18 sample, 10.3 s); gravity, throws, walk and faces worked there, see part 12. Harish's answer on it is still open. The scenery recipe and scenery pack are not tested in Studio.

Sources: six of his Shorts, mainly train lbKDfiNy6J0 (23M), Whatever You Bury nyHcMWtp4-A, WINGS or GILLS bofZk0-i-EI, Every Man Disappeared mcfMXMbffdM.

## Order of work
1. Read the project's newest rules first (camera, captions, song, voice, final checks). Harish's rules win over this style; see "Where his style and our rules differ".
2. For each clip write one line: who moves, what falls or swings, what moves in the background, the face on each key word, the camera move.
3. Compute all motion with the code below into the film data, one finished position per picture, 30 a second. Never use Roblox physics or TweenService for the film: every picture must be repeatable.
4. Run the checks at the end on the numbers, then film one 2 second test, put it beside his Short, then film the rest.

## 1. Real gravity (the most important part)
- Everything that falls speeds up at **6.5 hero heights per second²** [M, 6.3 to 6.8 from a cliff jump]. Our boy is 5.6 studs high, so **36 studs/s²**. NOT Roblox's 196.2, which looks far too fast at this size. Same number for people, stones, cups and bags, in every scene.
- Fall times: 1 stud 0.23 s, 3 studs 0.41 s, 5.6 studs 0.55 s, 11 studs 0.78 s, 22 studs 1.10 s. If a clip is too short for the fall, start it already falling (use a start speed) or cut the height. Never speed gravity up.
- A thrown body flies a curve, tumbles about 3 turns a second with loose limbs [E], lands, keeps about 0.37 of its speed in the first bounce [E], bounces lower each time, slides or rolls on, then rests. Nothing stops dead in the air or on the ground.
- Light flat things (petals, paper, leaves, feathers) fall slowly and swing sideways, each one different [E].
- Into water: the body disappears at the surface, a small splash, white rings widen for about 1 s [M]. After that heavy things slow down hard and sink steadily; wood bobs up and floats [G, physics].
- A hanging thing that is let go, a hat blown off, a dropped cup: same gravity, no exceptions.
- In the fall itself arms, hair and clothes trail upward, because they come late.

## 2. How bodies move
- Turning head and body takes about 0.3 s; the head leads, arms follow a few pictures later [M].
- Calm walk: left plus right step about 0.87 s, clear knee bend, slight lean forward, hair swings [M].
- Stomp: foot up 0.40 s, down 0.13 s. Body squashes a little, picture shakes and the lamp sways, all gone after about 0.25 s. The other person reacts just AFTER the hit [M].
- Lying down about 0.8 s, arms land last [M].
- Every move: tiny wind-up, fast middle, slightly too far, settle. Never the same speed from start to end.
- Nobody is ever frozen. Someone who only listens still breathes, blinks and shifts.
- Hair, strings, braids, lamps and ears come late and swing out.
- Poses are big and clear: arms wide, leaning, one knee high.

## 3. Faces
- Flat black-line drawing on the head, slightly uneven like a pen.
- Eyes: white ovals with thin black ring, about 0.23 of head width; angry 0.3 wide and flatter. Pupil tiny, 0.2 of the eye, white dot in it.
- Mouth SMALL most of the time (0.1 to 0.25 of head width), often off centre toward the side he looks to. HUGE only at the peak.
- Scream: mouth about half the face high, two rows of teeth, tongue; eyes shrink to dots beside the mouth; the whole head swings 5 times a second, side ±4 % of picture width, up ±1.5 % [M].
- Talking: new mouth shape about every 0.1 s [M], only while that person speaks.
- Blink: half, shut, half, open in 0.2 to 0.27 s [M]. Different times for each person.
- The expression changes ON the key word, within 2 pictures [M]. The face slides over the head toward where he looks.

## 4. Characters
Use the one locked character style of the project (our family: teal jacket, pure white skin, black hair with gold streaks).
- Plain boxes, flat sides, small soft edges. NO modelled wrinkles or folds. Folds only painted, very soft, 5 to 10 % darker, few.
- Arm = one long box to the hand; the end is skin colour. No fingers. Knees and elbows bend as a smooth tube with no gap.
- Head about 0.63 of torso width, no neck. Skin one colour, dull, no pores.
- Hair: chunky modelled locks with fine painted strands; casts a shadow on the forehead.

## 5. Backgrounds move in every picture
- Grass and leaves sway all the time, each blade group at its own moment. Sea shimmers, rings travel.
- Clouds stand still inside one clip [M].
- People in a crowd each do their own thing at their own time. Never one shared loop.
- Anything that passes (train, bird, wave) goes on moving behind the talking person.
- Background slightly soft when the camera is near a person; sharp in wide views.

## 6. Scenery recipe
Always five layers: something near the camera, the person, a middle place, far land, sky.
- Big view: camera high on a hill. Near: rocky slope with grass patches and loose brown stones. A road or rail curves from the near corner into the depth. Then town with many small houses and one landmark, forest made of thousands of trees, a lake, very large misty mountains with a band of cloud across them.
- Cliff: tall dark angular rock pillars of different heights, sea at the foot, thin strip of sky.
- Room: wooden floor and ceiling with beams, warm lamp, shelf with things, dark blue evening in the window.
- No empty ground, no single-colour hills, no repeated tree in a row.

## 7. Light and colour
- ONE sun or one main lamp, clear shadows with soft edges, warm side and bluish shade side.
- Sky deep saturated blue at the top, lighter at the horizon.
- Strong contrast. Aim for the whole picture, 0 to 255 [M]: mean about 85 to 98, darkest 5 % about 6 to 21, brightest 5 % about 178 to 184. Not pale, not grey.
- Danger: the whole scene in one colour family (orange, red or cold blue).

## 8. Camera
- His camera almost never rests: about half of the clips push in, some slide or pull out, few stand still [M]. Usual speed 15 to 27 % of the picture width per second.
- Often low and a little tilted (up to about 5°), from the floor for a stomp, from high for scenery.
- It flies WITH a falling or thrown person in one take (train Short 6.07 to 8.9 s).
- Clip length: middle about 1.1 to 1.4 s, longest 3.6 to 10 s [M].

## 9. Where his style and our rules differ (ours win)
| His | Ours |
|---|---|
| A cut about every 1.1 to 1.4 s | Same place = one gliding camera, no cut. Use his rhythm as a NEW ANGLE or close moment inside the glide; cut only when the place changes |
| Very close faces | Person at most about 48 % of picture height in close moments |
| Glow, smoke and haze in fire and ferry scenes | No glow spreading and no haze over the picture |
| Hair and things sometimes pass through bodies | Never |
| His captions, music, voice | Ours |

## 10. Motion code
Save as `motion.py`. Lengths are in hero heights: multiply by 5.6 for studs. y is the lowest point of the thing above the floor. Each function gives one value per picture at 30 a second. Write the results into the film data (finished world frames per picture) that the Studio program in `roblox_kit` plays back.

```python
"""Motion in imzuppo's style, as data for every picture (30 per second).
Lengths are in HERO HEIGHTS (H). Multiply by the hero's height in studs (ours 5.6) for Studio.
y is the height of the object's LOWEST point above the floor. Needs numpy only."""
import numpy as np
FPS=30
G=6.5          # measured: 6.3 to 6.8 H per second^2 (cliff jump, WINGS or GILLS 4.04-4.67 s). Ours: 36 studs/s^2, NOT Roblox's 196.2
BOUNCE=.37     # speed kept after the first landing of a body (train throw, read by eye)
def T(sec): return np.arange(int(round(sec*FPS))+1)/FPS
def fall_time(h): return (2*h/G)**.5

def throw(p0,v0,sec,floor=0.,e=BOUNCE,slide=.55,spin=3.,tuck=True):
    """Body or prop thrown from p0=(x,y,z) at v0. Returns pos[n,3], turn[n] in full turns, hits[list of pictures].
    Falls by real gravity, bounces lower each time, skids, then rests. spin = turns/s in the air."""
    sub=20; dt=1/FPS/sub; p=np.array(p0,float); v=np.array(v0,float); w=spin; a=0.; rest=False
    P=[p.copy()]; A=[a]; hits=[]
    for f in range(int(round(sec*FPS))):
        for _ in range(sub):
            if not rest:
                v[1]-=G*dt; p+=v*dt+np.array([0,.5*G*dt*dt,0])
                if p[1]<=floor and v[1]<0:
                    p[1]=floor; hits.append((f+1,round(-v[1],2))); v[1]*=-e; v[0]*=slide; v[2]*=slide; w*=slide
                    if v[1]<.35: v[1]=0; rest=True
            else:
                k=np.hypot(v[0],v[2]); dv=.35*G*dt
                if k>dv: v[0]-=v[0]/k*dv; v[2]-=v[2]/k*dv
                else: v[:]=0
                p+=v*dt; w=np.hypot(v[0],v[2])/(np.pi*.45) if tuck else 0
            a+=w*dt
        P.append(p.copy()); A.append(a)
    return np.array(P),np.array(A),hits

def sink(h,sec,density=1.6,size=.3,wave=.03):
    """Thing dropped from h above still water, y=0 is the surface, y = middle of the thing. density against water: 1.6 stone, .5 wood.
    GUESS from physics (his sinking was not measurable): air fall, hard slowing in the water, then slow sinking or bobbing."""
    sub=40; dt=1/FPS/sub; y=h; v=0.; out=[y]; splash=None
    for f in range(int(round(sec*FPS))):
        for k in range(sub):
            t=f/FPS+k*dt; s=wave*np.sin(2*np.pi*.45*t) if splash is not None else 0.
            under=np.clip((s-(y-size/2))/size,0,1)
            if under>0 and splash is None: splash=f+1
            a=-G+G*under/density-under*(1.2/size/density)*v*abs(v)-under*2.2*v/density
            v+=a*dt; y+=v*dt
        out.append(y)
    return np.array(out),splash

def follow(drive,hz=1.9,damp=.28,gain=1.):
    """Hair, braid, string, lamp, ear: comes LATE and swings out. drive = angle or place of the thing it hangs on, per picture."""
    d=np.asarray(drive,float); w=2*np.pi*hz; x=d[0].copy(); v=np.zeros_like(x); o=[x.copy()]; sub=12; dt=1/FPS/sub
    for i in range(1,len(d)):
        for k in range(sub):
            tgt=d[i-1]+(d[i]-d[i-1])*(k+1)/sub; v=v+(w*w*(tgt-x)-2*damp*w*v)*dt; x=x+v*dt
        o.append(np.array(x).copy())
    return d+gain*(np.array(o)-d)

def key(t,a,b,t0,dur,over=.06):
    """Move from a to b: small wind-up, fast middle, a little too far, settle. dur .2 to .4 s."""
    u=np.clip((np.asarray(t)-t0)/dur,0,1); s=u*u*(3-2*u); wind=-.05*np.sin(np.pi*np.clip(u/.25,0,1))
    late=np.clip(np.asarray(t)-t0-dur,0,None); ring=over*np.sin(2*np.pi*3.2*late)*np.exp(-9*late)
    return a+(b-a)*(s+wind+ring)

def stomp(t,t0,high=.28):
    """Foot height. Measured: 0.40 s up, 0.13 s down (mom stomps, Whatever You Bury 40.2-40.73 s)."""
    t=np.asarray(t)-t0; up=np.clip(t/.40,0,1); y=high*np.sin(up*np.pi/2)**1.5; dn=np.clip((t-.40)/.13,0,1); return np.where(t<0,0,y*(1-dn**2))
def shake(t,t0,size=.012,hz=9): # picture shake after a heavy hit, gone in about 0.25 s
    d=np.clip(np.asarray(t)-t0,0,None); return np.where(np.asarray(t)<t0,0,size*np.sin(2*np.pi*hz*d)*np.exp(-12*d))
def scream(t,side=.04,up=.015):
    """Whole head while screaming. Measured: 5 swings a second, side +-4 % of picture width, up +-1.5 % of its height."""
    t=np.asarray(t); return side*np.sin(2*np.pi*5*t),up*np.sin(2*np.pi*5*t+1.1)
def blink(t,t0): # 1 open, 0 shut. Measured: half, shut, half in about 0.2 to 0.27 s
    return np.interp(np.asarray(t)-t0,[0,.07,.13,.20,.27],[1,.45,0,.45,1])
def flutter(n,sec,h,seed=1,slow=.45):
    """Petals, leaves, paper: slow fall with a side swing, every one different. Returns [n,pictures,3]."""
    r=np.random.default_rng(seed); t=T(sec); o=[]
    for _ in range(n):
        vt=slow*r.uniform(.7,1.3); f=r.uniform(.6,1.3); p=r.uniform(0,6.28); tau=vt/G; y=h*r.uniform(.8,1.2)-vt*(t-tau*(1-np.exp(-t/tau)))
        y=np.maximum(y,0); air=(y>0)*1.; side=np.cumsum(air*np.cos(2*np.pi*f*t+p))*.35/FPS; o.append(np.stack([side+r.uniform(-.5,.5),y,np.cumsum(air*np.sin(2*np.pi*f*t+p))*.25/FPS+r.uniform(-.5,.5)],1))
    return np.array(o)
def walk(t,step=.43,speed=None,leg=.36):
    """Calm walk. Measured: whole left+right cycle about 0.87 s. Returns hip swing L,R in degrees, knee L,R, body drop in H."""
    ph=np.pi*np.asarray(t)/step; L=28*np.sin(ph); R=-L; kL=8+42*np.clip(np.cos(ph),0,1)**1.3; kR=8+42*np.clip(-np.cos(ph),0,1)**1.3
    return L,R,kL,kR,-.012*np.abs(np.sin(ph))
```

Use:
- Cup falls off a 2.4 stud table: `throw((0,2.4/5.6,0),(.3,0,0),1.5)`
- Boy thrown off something 11 studs high: `throw((0,11/5.6,0),(1.2,.6,0),3)`; camera follows the returned positions.
- Stone in the sea: `sink(2,3)`; log: `sink(2,3,density=.5)`; the splash picture is the second value.
- Hair or lamp: `follow(head_turn_per_picture)`.

## 11. Checks before filming and before sending
Numbers first:
- Nothing goes below the floor or through a body, wall or prop.
- In the air the speed changes by 36 studs/s² in every fall (allow 10 %), except water, petals and things held or flying on purpose.
- No falling thing stops or changes direction without touching something.
- Feet stand still on the ground while they carry the body.
- No person is without any movement for more than 10 pictures; grass and water change in every picture.
Then the film:
- Compare neighbouring pictures of the WHOLE film for flicker.
- Put 4 stills beside his: a face, a full body, a fall, a scenery. Say honestly what still differs.
- Project final checks and review gate.

## 12. What the first Roblox Studio test showed (2 Jan 2027, HP HK)
Worked: gravity 36 studs/s², apple and ball moved by `throw()`, a walk step of 0.40 s (his is about 0.43), one face per expression changed on the word, one gliding camera per place.
Had to change:
- People and set must be MESH files, or they cast no shadow.
- Textures go in through EditableImage. A plain picture address showed flat grey.
- In the yard the sun had to come more from the front.
- Fast filming gave 21 doubled or swapped pictures out of 309. Compare every picture with its neighbours after filming, and film the wrong ones again slowly.
Code: private page https://claude.ai/artifact/8nwDnZoaVgVBkZ4jSQ9Vbk , folder `final/`, read `LIGHT.md` first. Folder paths in it are HP HK's.
Measured, still NOT like him: light. Whole picture, 0 to 255: ours mean 147 (street 147, yard 140), darkest 5 % 48, brightest 5 % 214. His mean is 85 to 98, darkest 6 to 21, brightest 178 to 184. So ours is too bright with weak darks. Next test: lower exposure, deeper shade, deeper blue sky. Make this change only on a test still first and show it beside his.
