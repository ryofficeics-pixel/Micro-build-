GAP=.85
CAPY=dict()
STORY=[('X',52,118,[("This egg is too fat for the bottle. What pushes it in?",["TOO FAT","FOR THE BOTTLE.","*WHAT PUSHES IT IN?"])],None),
 ('P',14,136,[("Bob pressed with both hands. It won't move.",["BOB PRESSED","WITH BOTH HANDS.","*IT WON'T MOVE."])],None),
 ('I',12,139,[("The air inside is hot. So Luna sweeps ice into the bowl.",["HOT AIR INSIDE.","*SO LUNA","SWEEPS IN ICE."])],None),
 ('D',78,72,[("Brrr. Now wait.",["*BRRR. NOW WAIT."])],None),
 ('B',74,130,[("Whoa! It went in, without Bob!",["*WHOA!","IT WENT IN","WITHOUT BOB!"])],None)]
EXPL=[("So what changed? First, hot air inside pushed up as hard as the air outside pushed down.",["HOT AIR INSIDE","PUSHED UP.","*IT WAS A TIE."]),
 ("The ice cooled the bottle. Cold air pushes less.",["ICE COOLS IT.","*COLD AIR","PUSHES LESS."]),
 ("But the air outside pushes as hard as ever. On this egg, like a twelve kilo weight.",["OUTSIDE, THE AIR","NEVER RESTS.","*LIKE A 12 KG WEIGHT."]),
 ("An egg is soft. It gets thin and long, slips through, and is round again.",["AN EGG IS SOFT.","THIN AND LONG...","*ROUND AGAIN."]),
 ("Try it with a grown-up. A peeled egg, a warm bottle, and a bowl of ice.",["*WITH A GROWN-UP:","PEELED EGG,","WARM BOTTLE,","BOWL OF ICE."])]
PAY=('X',112,118,"How would you get it out?",["HOW WOULD YOU","*GET IT OUT?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[41,48,53,57],[43,50,55,62]]
FX=[('pop',0,(108-52)/30,dict(f=190,g=.6)),('thud',0,(114-52)/30,dict(g=.5)),('rustle',2,(18-12)/30,dict(d=1.0,g=.5)),('splash',2,(49-12)/30,dict(g=.45)),('rustle',3,0,dict(d=.7,g=.4)),('splash',3,(103-78)/30,dict(g=.6)),('pop',4,(108-74)/30,dict(f=190,g=.6)),('thud',4,(114-74)/30,dict(g=.45))]
