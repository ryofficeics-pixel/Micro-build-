GAP=.85
CAPY=dict()
STORY=[('X',16,90,[("Can quicksand swallow you whole?",["CAN QUICKSAND","*SWALLOW YOU WHOLE?"])],None),
 ('A',4,106,[("Luna lets water in from below. Down goes Bob... but only to the waist!",["WATER FROM BELOW.","DOWN GOES BOB...","*ONLY TO THE WAIST!"])],None),
 ('B',100,90,[("Now pull. Hard! He won't move.",["NOW PULL. HARD!","*HE WON'T MOVE."])],None),
 ('C',196,92,[("So he leans back, and up come his legs.",["SO HE LEANS BACK...","*UP COME HIS LEGS!"])],None),
 ('D',272,89,[("Now he floats, like a boat.",["*NOW HE FLOATS,","LIKE A BOAT."])],None)]
EXPL=[("So why does sand turn into soup? In firm sand, the grains press on each other, and carry you. Let water push up from below, and the grains drift apart.",["GRAINS TOUCH:","*THEY CARRY YOU.","WATER PUSHES UP:","*THEY COME APART."]),
 ("But wet sand is twice as heavy as you. So you float in it, halfway up.",["WET SAND: 2X","AS HEAVY AS YOU.","*SO YOU FLOAT."]),
 ("Pull hard, and the grains lock tight around your legs. Lie back instead, and your legs drift up.",["PULL HARD?","*THE GRAINS LOCK.","LIE BACK:","*LEGS DRIFT UP."]),
 ("Then wiggle slowly to the edge. Slow is the trick.",["WIGGLE TO THE EDGE.","*SLOW IS THE TRICK."]),
 ("Try it at the beach. Stand where the waves run out, and wiggle your toes. Down you go, a little!",["*TRY IT AT THE BEACH.","WIGGLE YOUR TOES.","*DOWN YOU GO,","A LITTLE!"])]
PAY=('X',20,92,"Next time a movie shows this, you'll know better!",["NEXT TIME","IN A MOVIE...","*YOU KNOW BETTER!"])
CHORDS=[[45,52,57,60],[43,50,55,59],[41,48,53,57],[48,55,60,64]]
FX=[('rustle',0,.7,dict(g=.28)),('hum',1,.6,dict(f=90,d=2.4,g=.25)),('rustle',1,(30-4)/30,dict(g=.25)),('rustle',2,(126-100)/30,dict(d=.4,g=.2)),('rustle',2,(142-100)/30,dict(d=.4,g=.2)),('rustle',2,(158-100)/30,dict(d=.4,g=.2)),('rustle',3,.6,dict(g=.28)),('rustle',3,1.7,dict(g=.22)),('chime',4,.5,dict(f=523,g=.22))]
