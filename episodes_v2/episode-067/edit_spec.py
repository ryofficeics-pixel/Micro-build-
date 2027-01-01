GAP=.85
CAPY=dict()
STORY=[('X',118,112,[("The wire went right through! So why is the ice still one piece?",["THE WIRE WENT","RIGHT THROUGH!","*WHY IS THE ICE","STILL ONE PIECE?"])],None),
 ('A',14,136,[("Bob and Luna pulled with all they had. Not a scratch.",["THEY PULLED WITH","ALL THEY HAD.","*NOT A SCRATCH."])],None),
 ('T',6,168,[("Two heavy nuts do it. But they need a whole hour.",["TWO HEAVY NUTS","CAN DO IT.","*IN ONE HOUR."])],None),
 ('C',20,92,[("So where is the cut?",["*WHERE IS","THE CUT?"])],None),
 ('B',112,118,[("There is none!",["*THERE IS NONE!"])],None)]
EXPL=[("So why did it go through? Press hard on ice, and it melts, even below zero.",["PRESS HARD ON ICE,","*IT MELTS","BELOW ZERO."]),
 ("The wire is thin. So all the weight sits on one narrow line. And copper brings in warmth from the room.",["THIN WIRE:","ALL THE WEIGHT","ON ONE LINE.","*COPPER BRINGS WARMTH."]),
 ("The melted water slips around the wire. Up there, nothing presses anymore. So it freezes again.",["WATER SLIPS","AROUND THE WIRE.","NO MORE PRESSURE:","*IT FREEZES AGAIN."]),
 ("Melt below, freeze above. That's how a wire walks through ice.",["MELT BELOW,","FREEZE ABOVE.","*THE WIRE","WALKS THROUGH."]),
 ("Try it with a grown-up. An ice block, thin wire, and two full bottles. Then wait.",["TRY IT:","ICE BLOCK, THIN WIRE,","TWO FULL BOTTLES.","*THEN WAIT."])]
PAY=('X',112,118,"Would a string work too?",["WOULD A STRING","*WORK TOO?"])
CHORDS=[[45,52,57,60],[43,50,55,59],[41,48,53,57],[43,50,55,62]]
FX=[('thud',0,2.0,dict(g=.5)),('pop',4,(130-112)/30,dict(f=230,g=.3)),('rustle',3,.4,dict(d=1.6,g=.14)),('thud',5,2.2,dict(g=.4))]
