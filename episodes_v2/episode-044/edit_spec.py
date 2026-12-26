STORY=[('A',1,112,[("Why does more water sound lower?",["WHY DOES MORE WATER","*SOUND LOWER?"])],None),
 ('W',1,152,[("Five equal glasses. Only the water is different.",["FIVE EQUAL GLASSES.","*ONLY THE WATER","IS DIFFERENT."])],None),
 ('X',80,170,[("More water. Lower note.",["MORE WATER.","*LOWER NOTE."])],None),
 ('C',1,160,[("Now, a tune.",["*NOW, A TUNE."])],None)]
EXPL=[("Here's why. Tap a glass, and its wall shakes, in and out.",["HERE'S WHY.","TAP A GLASS:","*ITS WALL SHAKES."]),
 ("The wall pushes the air. Fast shaking is a high note. Slow shaking is a low one.",["FAST SHAKING:","A HIGH NOTE.","*SLOW SHAKING:","A LOW ONE."]),
 ("Water sticks to the wall. So the wall has to push the water too.",["WATER STICKS","TO THE WALL.","*THE WALL MUST","PUSH IT TOO."]),
 ("More to push means slower shaking. That's a lower note.",["MORE TO PUSH,","*SLOWER SHAKING,","LOWER NOTE."]),
 ("The rim shakes the most. So water near the rim matters most.",["THE RIM SHAKES MOST.","*WATER UP THERE","MATTERS MOST."]),
 ("Try it. Five glasses, a pencil, and tap gently.",["*TRY IT.","FIVE GLASSES,","A PENCIL.","*TAP GENTLY."])]
PAY=('C',30,150,"Which song will you play?",["WHICH SONG","*WILL YOU PLAY?"])
CHORDS=[[48,52,55,60],[45,48,52,57],[41,45,48,57],[43,47,50,55]]
N_=[659.,587.,523.,440.,392.]
FX=[('chime',0,(f-1)/30,dict(f=N_[g])) for f,g in((74,0),(98,4))]+[('chime',1,(f-1)/30,dict(f=N_[g])) for f,g in((58,0),(78,1),(98,2),(118,3),(138,4))]+[('chime',2,(f-80)/30,dict(f=N_[g])) for f,g in((98,2),(118,3),(138,4))]+[('chime',3,(f-1)/30,dict(f=N_[g])) for f,g in((36,0),(50,1),(64,2),(78,1),(92,0),(106,0),(120,0))]+[('chime',4,(f-30)/30,dict(f=N_[g],g=.6)) for f,g in((36,0),(50,1),(64,2),(78,1),(92,0),(106,0),(120,0))]
