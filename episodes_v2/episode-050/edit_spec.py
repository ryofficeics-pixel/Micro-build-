GAP=.85
CAPY=dict()
STORY=[('X',16,150,[("Bob pushes as hard as he can. Why does it stop at once?",["BOB PUSHES HARD.","*WHY DOES IT","STOP AT ONCE?"])],None),
 ('G',4,124,[("Luna puts a balloon on top. One little push, and it glides!",["ADD A BALLOON.","ONE LITTLE PUSH:","*IT GLIDES!"])],None),
 ('B',62,112,[("Whoa! Bob stops it, and sends it right back.",["WHOA!","*BOB SENDS IT","RIGHT BACK."])],None),
 ('C',112,139,[("No wheels. No ice. It's floating on air.",["NO WHEELS. NO ICE.","*IT FLOATS ON AIR."])],None)]
EXPL=[("So why did it stop? Up close, the table and the lid are both rough. The bumps lock together.",["UP CLOSE:","BOTH ARE ROUGH.","*THE BUMPS LOCK."]),
 ("That's friction. It eats up the push.",["THAT'S FRICTION.","*IT EATS THE PUSH."]),
 ("The balloon blows air down through the hole, and out under the lid. It lifts the lid.",["AIR BLOWS DOWN,","*AND OUT UNDER","THE LID."]),
 ("Only by a sixth of a millimeter. Like two sheets of paper. But now the bumps never touch.",["ONLY 1/6 OF","A MILLIMETER.","*THE BUMPS","NEVER TOUCH."]),
 ("Try it. Glue a sports bottle cap on an old CD, and add a balloon.",["TRY IT:","SPORTS CAP, OLD CD,","ONE BALLOON.","*GLUE AND GLIDE."])]
PAY=('G',186,64,"Who wants to play?",["WHO WANTS","*TO PLAY?"])
CHORDS=[[43,50,55,59],[41,48,53,57],[45,52,57,60],[43,50,55,62]]
FX=[('rustle',0,(30-16)/30,dict(d=.45,g=.5)),('rustle',0,(92-16)/30,dict(d=.45,g=.6)),('thud',0,(43-16)/30,dict(g=.25)),('thud',0,(106-16)/30,dict(g=.3)),('whoosh',1,(24-4)/30,dict(d=2.,g=.35,f=600)),('thud',2,(79-62)/30,dict(g=.22)),('whoosh',2,(113-62)/30,dict(d=1.6,g=.3,f=600)),('whoosh',3,.1,dict(d=2.2,g=.35,f=600)),('thud',3,(168-112)/30,dict(g=.22)),('whoosh',4,(202-186)/30,dict(d=1.4,g=.35,f=600))]
