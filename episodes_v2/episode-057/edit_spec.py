GAP=.85
CAPY=dict()
STORY=[('X',18,132,[("Bob can't reach his egg! How could salt bring it up?",["BOB CAN'T REACH","HIS EGG!","*HOW CAN SALT HELP?"])],None),
 ('S',12,100,[("Luna tips in a whole bucket of salt.",["*A WHOLE BUCKET","OF SALT."])],None),
 ('R',66,130,[("Bob stirs. And stirs. Wait, is it moving?",["BOB STIRS. AND STIRS.","*WAIT! IS IT MOVING?"])],None),
 ('E',112,110,[("Up it comes, all by itself!",["*UP IT COMES,","ALL BY ITSELF!"])],None),
 ('C',158,92,[("Got you, little egg!",["*GOT YOU,","LITTLE EGG!"])],None)]
EXPL=[("So what changed? The egg is a bit heavier than the same amount of plain water. So it sinks.",["SAME SPACE:","EGG VS WATER.","*THE EGG IS HEAVIER."]),
 ("Salt slips in between the water. Now the same space of water weighs more.",["SALT SLIPS IN.","*SAME SPACE,","MORE WEIGHT."]),
 ("Just eight percent more is enough. Then the water is heavier than the egg, and pushes it up.",["ONLY 8% HEAVIER.","*NOW THE WATER WINS.","THE EGG GOES UP."]),
 ("The Dead Sea is ten times saltier than the ocean. People float there without trying.",["THE DEAD SEA:","10 TIMES SALTIER.","*PEOPLE JUST FLOAT."]),
 ("Try it. One glass, one egg, six spoons of salt. Stir, and wait.",["TRY IT:","GLASS, EGG,","6 SPOONS OF SALT.","*STIR, AND WAIT."])]
PAY=('E',140,110,"Would a potato float too?",["WOULD A POTATO","*FLOAT TOO?"])
CHORDS=[[41,48,53,57],[43,50,55,59],[45,52,57,60],[41,48,53,60]]
FX=[('splash',0,(26-18)/30,dict(g=.3)),('splash',0,(70-18)/30,dict(g=.35)),('rustle',1,(28-12)/30,dict(d=1.5,g=.5)),('splash',2,.3,dict(g=.16)),('splash',2,1.4,dict(g=.16)),('splash',2,2.5,dict(g=.14)),('splash',4,(184-158)/30,dict(g=.25)),('chime',3,(128-112)/30,dict(f=520,g=.18))]
