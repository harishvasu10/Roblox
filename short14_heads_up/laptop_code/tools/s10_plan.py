"""python s10_plan.py : writes source/film/SHOT_PLAN_36_184.md. Row = first clip, last clip, what fills the picture, camera move. The script checks the clips and works out the seconds."""
import json
R = "SHORT14_FOLDER/"; C = json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8")); S = [c["startFrame"] for c in C] + [4993]
P = """36 37|Dad bends to hero, both to the waist, hand on shoulder|slide right 10, push 6
38 38|the shaking hand on the shoulder, hero looks at it|push 8, tilt down 6
39 39|row of green lamps going out towards us, crowd under it|FAST glide back 45 with the dark
40 40|hero's face to the waist, one drop rises past his nose|tilt up 12 with the drop
41 41|ink runs up the shelf, people small below|FAST tilt up 50
42 42|over hero's shoulder: the chained book twice his size (3 chains clear)|push 12, slide 8
43 43|the loose pages turn by themselves, hero's hair blows, from the side|slide 14 round the book
44 44|book head rises out of the page, from below|FAST tilt up 40
45 45|his body pours out and rounds the floor, seen from the balcony|FAST drop 60
46 46|folds of paper skin open and close, face above|glide along the body 18
47 47|two front hands click in front of his jaws|slide left 10, small rise
48 49|first mouth opens, a second one inside, hero small and low|push 16, slide 6
50 50|third and fourth mouth, straight into the deep|push 20, roll 4
51 52|the book with the chains across the picture, back part bulges|slide right 12
53 53|a nib strokes the loose pages, his face above on y 480|tilt up 10 from page to face
54 54|FACE-OFF 1: hero low left, Inkjaw high right, book between|push 8, slide 6
55 55|over hero's head: face and finger come down|tilt down 14 with the finger
56 57|side: nib on hero's lips, then the ink dot stays|slide 9 half round him
58 58|Jake whole, walks into the ring|glide back in front of him 20
59 59|Jake throws the dictionary over his shoulder, from low|slide 12, tilt up with the book 10
60 60|Inkjaw's front over Jake, fish swim out|slide 14 with the fish
61 61|word PIRANA with the hole, fish turn to it, Jake below|push 10, slide 6
62 62|ball of fish shoots into the book|FAST follow 70
63 63|glasses big on the stone, Inkjaw cleans a nib behind|low push 12
64 65|his face slides in behind the crowd, finger to hero, crowd steps away|FAST turn 45 to hero, then sink 8
66 66|Dad's hand on shoulder, both to the knees, ink line at the feet|tilt down 12
67 67|FACE-OFF 2, nearer: WOLF drops between them|push 10, slide 6
68 68|paw and head climb out of the page, from low|glide back 16
69 69|wolf shakes, ink flies, crowd ducks|slide 20 with the shake
70 70|wolf whole, hero and Dad tiny before it|glide back and up 22
71 71|hero shuts his eyes, to the waist|push 9, slide 7
72 73|the word lights up and changes places, hero low|half circle 14
74 75|F, L slam in, hero shouts to the knees|push 10, rise 6
76 77|O, W slam in, wolf crouches, then leaps behind|from the other side, slide 12
78 78|balcony people scream and hide, near one family|glide along the rail 24
79 80|under the jumping wolf, it bursts to water over both|FAST follow 60, calm at the splash
81 82|wet floor with moon in it, up to hero dripping under FLOW|low glide 14, tilt up
83 83|puddle wolf runs into a gap, Dad laughs|follow 25
84 85|hero between hanging drops, pokes one|slide 14 through the drops
86 86|drops jump into a small star over his finger|push 9, slide 6
87 87|Inkjaw's mouths snap shut one by one|push 10, small jerk at each clack
88 89|FACE-OFF 3: RATS falls, black eyes light up between the books behind|slide 14 to the shelf
90 90|river of rats pours over the balconies|FAST drop 55
91 92|S, T slam in, rats at shoes, then knees|low, rise 14
93 94|Dad lifts hero, A, R: STAR|rise 16, slide 6
95 95|rats turn and run up the shelf|FAST tilt up 60
96 96|they roll into a ball on the ceiling|turn round it 18, roll 5
97 98|light breaks out, then the star|push 10
99 99|golden light over all balconies, Inkjaw covers his face|sink 14 from star to him
100 100|crowd jumps, hats fly, over their backs|glide 24
101 101|three people with sign BACKWARDS|slide 14
102 102|hero waves shyly, Dad proud, to the knees|half circle 12
103 103|hands turn the loose pages, chains in front|slide 10
104 104|crowd goes quiet, arms sink|slow glide 12
105 105|he finds the page, looks at Dad, mouths open|tilt up 10 to y 480
106 106|FACE-OFF 4: three long fingers over hero|push 8, slide 7
107 107|DAD falls, Dad stands still behind it|push 14
108 109|hero grins, cracks his knuckles|slide 10, push 5
110 111|DAD slides round in the air, hero behind it|half circle 14
112 113|D, A knock in, hero frowns|from the side, slide 9
114 114|D knocks in, hero's horror, to the waist|FAST push 40, 0.3 s, then calm
115 115|the word turns once more, seen from above|sink 10, roll 5
116 116|teeth grow round both, legs and teeth|low glide 25
117 117|teeth lean in, hero hugs Dad|push 12
118 119|empty page pulls, Dad's outline draws itself on it, hero sees it|slide 14 to the page
120 120|Dad kneels, wipes the dot, both to the waist|slide 9 round Dad
121 121|both hands on hero's shoulders, over hero's back|push 6, slide 6
122 122|D lights up, Dad's feet are ink lines, whole|tilt down 10
123 124|A, D: Dad to the waist, then all a drawing|glide back 10
125 125|golden DAD, hero small under it|tilt down 10 from word to hero
126 126|silent balconies, nobody moves|slow glide 10
127 127|the hand on the shoulder fades|push 8, slide 5
128 128|hero turns, empty circle, from high|FAST rise 45
129 129|over hero: the page with the drawing|follow him running 28
130 130|drawing beats on the paper, page fills the picture|push 8, small shake at each hit
131 131|hero jumps, Inkjaw lifts the book away|FAST tilt up 45
132 132|FACE-OFF 5, very near: three mouths over hero|sink 10, slide 6
133 133|TRAP falls round hero like bars|FAST drop 50
134 134|teeth push up between the stones, his shoes hop|low glide back 25
135 135|two jaws rise higher than him|rise 18, glide back 8
136 137|hero whole in the centre pushes, jaws at both sides, Inkjaw behind|push 10, slide 6
138 139|one family yells T, R, near|glide along the rail 28
140 142|other families yell A, P and point, TRAP over the jaws|glide back the other way 28, then sink
143 143|hero looks up, mouth open, between the teeth|push 10
144 144|Inkjaw holds the open book towards us|slide 12 past a tooth
145 145|the drawing shakes his head: no|push 9
146 146|the page folds shut over Dad, hero closes his mouth behind|slide 10
147 147|chains rattle, the middle one stretches (3 left)|slide 14, small shake
148 149|both hands and a coil tight round the book, nibs bend, eyes above|tilt up 10, push 6
150 150|hero looks from chain to finger, wipes his lip|slide 10
151 151|jaws at his shoulders, he smiles, to the waist|push 8, slide 5
152 152|P slams in over hero, wide from the front|push 10
153 153|jaws stop with a jerk, side view, a hand's width free|FAST stop 40 in 0.3 s, then 8
154 154|A slams in, Inkjaw's legs step back|glide back 14
155 155|FACE-OFF 6, turned round: he is low, hero is high|sink 10
156 156|R slams in, hero shouts, to the knees|push 12
157 157|one chain snaps, links fly (2 left)|FAST follow the links 50
158 159|T slams in: PART shines, from low, then silence|rise 14, slows to 6
160 160|crack runs from his feet to the book|FAST follow the crack 60
161 161|jaws fall open left and right|glide back 16
162 162|last chains burst (0 left), he grabs for them|FAST back 45
163 163|light through the middle of the book, his face above|push 10
164 164|the book rips from top to bottom|tilt down 18 with the rip
165 165|storm of pages, people step out|FAST rise 50, then glide 12
166 166|Jake lands on the pile of books|drop 20 with him
167 167|shark flops down beside him, Jake lifts his feet|slide 14
168 168|folds fly off from the tail to the head|FAST along the body 55
169 169|only his head is left, last mouth open|push 20
170 170|paper snow over hero, lamps come on|rise 12
171 172|hero from behind, the inky hand lands on his shoulder|slide 10 round him
173 173|Dad black with ink, white eyes, big smile|tilt up 12
174 174|he shakes, ink flies, hero laughs, both whole|slide 14
175 175|red card SLAP held up to us|push 9, slide 5
176 177|hero points at the card, letters change places: PALS|slide 8, push 7 to the card
178 178|Dad nods, over the card|slide 9
179 179|Dad's zip is on the back, hero surprised|half circle 14
180 181|home table with crayons, hero gives the blue card|glide in from the window 16
182 182|Dad turns the card, reads again, to the waist|slide 9
183 183|the card opens: DAD and a heart, hug behind|push 10
184 184|card turns, still DAD; tiny paper worm on the table opens its mouth|half circle 12, ends in the direction of the first picture""".split("\n")
T = []; nxt = 36
for r in P:
    a, what, move = r.split("|"); x, y = map(int, a.split()); assert x == nxt and y >= x, r; nxt = y + 1; T.append((x, y, (S[y] - S[x - 1]) / 30, what, move))
assert nxt == 185; fast = sum(m.startswith("FAST") for *_, m in T); D = sorted(t[2] for t in T); n = len(T)
O = [f"{n} shots for clips 36 to 184 (shots 31 to {30 + n}), {sum(D):.0f} seconds, middle length {D[n // 2]:.1f} s, longest {D[-1]:.1f} s, {fast} FAST.", "", "Numbers = % of the picture width per second.", "", "| Shot | Clips | Sec | Picture | Camera |", "|---|---|---|---|---|"]
O += [f"| {31 + k} | {x}{'' if x == y else '-' + str(y)} | {d:.1f} | {w} | {m} |" for k, (x, y, d, w, m) in enumerate(T)]
open(R + "source/film/SHOT_PLAN_36_184.md", "w", encoding="utf-8").write("\n".join(O)); print(O[0]); print([(31 + k, round(t[2], 1)) for k, t in enumerate(T) if t[2] < .5 or t[2] > 1.6]); print(sum(len(o) for o in O), "letters")
