GAP=.85
CAPY=dict()
STORY=[('X',126,104,[("Why doesn't a crane just fall over?",["WHY DOESN'T A CRANE","*JUST FALL OVER?"])],None),
 ('T',20,130,[("Bob hangs a load on his crane. And it tips.",["BOB HANGS A LOAD.","*IT TIPS!"])],None),
 ('W',22,104,[("Luna hangs iron on the other side. Level!",["LUNA ADDS IRON.","*LEVEL!"])],None),
 ('C',124,140,[("Bob moves his load out. Too far! So the iron has to go out, too.",["LOAD GOES OUT.","TOO FAR!","*THE IRON FOLLOWS."])],None),
 ('D',252,78,[("And it's level again.",["*LEVEL AGAIN."])],None)]
EXPL=[("So why does that work? What counts is the weight, times how far out it is. That's called torque.",["WEIGHT TIMES","DISTANCE.","*THAT'S TORQUE."]),
 ("Three times the weight balances at a third of the distance.",["3 TIMES THE WEIGHT,","*A THIRD OF","THE DISTANCE."]),
 ("Move the load out, and its torque grows. So the iron has to follow.",["LOAD GOES OUT,","TORQUE GROWS.","*IRON FOLLOWS."]),
 ("Real tower cranes have a fixed block, and a strong base that takes the rest. That's why the farther out, the less they may lift.",["REAL CRANES:","A FIXED BLOCK,","A STRONG BASE.","*FARTHER OUT?","LIFT LESS."]),
 ("Try it. Balance a ruler on a pencil. Put three coins on one side, and one on the other.",["*TRY IT.","A RULER, A PENCIL,","FOUR COINS.","*3 AGAINST 1."])]
PAY=('X',190,104,"Where do you see this on a playground?",["WHERE'S THIS ON","*A PLAYGROUND?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[43,50,55,59],[48,55,60,64]]
FX=[('thud',1,(50-20)/30,dict(g=.5)),('chime',2,2.2,dict(f=523)),('thud',3,(160-124)/30,dict(g=.4)),('chime',4,.3,dict(f=587))]
