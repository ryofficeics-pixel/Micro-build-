GAP=.85
CAPY=dict()
STORY=[('X',8,142,[("Why can't Bob play a song on these glasses?",["WHY CAN'T BOB","*PLAY A SONG?"])],None),
 ('W',6,150,[("They all sound the same! So Luna calls for water. A lot here. A little there.",["THEY ALL SOUND THE SAME!","ADD WATER:","*A LOT. OR A LITTLE."])],None),
 ('M',14,112,[("And now, every glass has its own note.",["NOW EVERY GLASS","*HAS ITS OWN NOTE."])],None),
 ('L',126,112,[("More water, lower note.",["MORE WATER,","*LOWER NOTE."])],None)]
EXPL=[("So what changed? Tap a glass, and its wall shakes. Fast shaking is a high note. Slow shaking is a low one.",["TAP IT: THE WALL SHAKES.","FAST: HIGH NOTE.","*SLOW: LOW NOTE."]),
 ("Water sticks to the wall. So the wall has to push the water too.",["WATER STICKS TO IT.","*THE WALL MUST","PUSH IT TOO."]),
 ("More to push means slower shaking, and a lower note.",["MORE TO PUSH:","*SLOWER. LOWER."]),
 ("The empty glass shakes almost six hundred times a second. The fullest one, just four hundred.",["EMPTY: 587 TIMES","A SECOND.","*FULLEST: 392."]),
 ("Try it. Four glasses, some water, and a pencil. Tap gently.",["TRY IT:","GLASSES, WATER,","A PENCIL.","*TAP GENTLY."])]
PAY=('M',14,98,"Bob and Luna are a band!",["BOB AND LUNA","*ARE A BAND!"])
CHORDS=[[48,52,55,60],[45,48,52,57],[41,45,48,57],[43,47,50,55]]
N_=[392.,440.,494.,587.]; Q=14; MARY=[(2,0),(1,1),(0,2),(1,3),(2,4),(2,5),(2,6),(1,8),(1,9),(1,10),(2,12),(3,13),(3,14)]
FX=[('chime',0,(t-8)/30,dict(f=587.,g=.5)) for t in(22,38,54,64,72,80)]+[('rustle',1,1.1,dict(d=2.6,g=.26))]+[('chime',2,(20+Q*b-14)/30,dict(f=N_[g],g=.5)) for g,b in MARY]+[('chime',3,(20+Q*b-126)/30,dict(f=N_[g],g=.5)) for g,b in MARY if 20+Q*b>=126]+[('chime',4,(20+Q*b-14)/30,dict(f=N_[g],g=.5)) for g,b in MARY if b<5]
