GAP=.85
CAPY=dict()
STORY=[('X',26,110,[("Why does only the last ball jump?",["WHY DOES ONLY","*THE LAST BALL JUMP?"])],None),
 ('L',40,110,[("Whoa! Luna didn't see that coming.",["WHOA!","*SHE DIDN'T SEE","*THAT COMING."])],None),
 ('N',40,130,[("And the three in the middle? They hardly move at all.",["THE THREE IN THE MIDDLE?","*THEY HARDLY MOVE!"])],None),
 ('F',52,110,[("Bob lets go of one, and only one comes out.",["ONE IN.","*ONLY ONE OUT."])],None),
 ('T',8,110,[("So Luna tries two balls.",["LUNA'S IDEA:","*TRY TWO!"])],None),
 ('C',52,130,[("Two in, two out. Every single time!",["TWO IN.","*TWO OUT!"])],None)]
EXPL=[("So what happened? A hit passes from ball to ball, like a push down a line.",["WHAT HAPPENED?","THE HIT PASSES","*FROM BALL TO BALL."]),
 ("Each ball hands its push on, and stops. But the last one has nobody to give it to. So it flies.",["EACH ONE HANDS IT ON.","THE LAST ONE","*HAS NOBODY LEFT."]),
 ("Why not one ball, twice as fast? That would need double the energy. And nobody paid for that.",["ONE BALL, TWICE AS FAST?","DOUBLE THE ENERGY.","*NOBODY PAID FOR THAT."]),
 ("So two in always means two out.",["SO TWO IN","*MEANS TWO OUT."]),
 ("Try it with coins. Line up five, touching, and slide one into the end.",["TRY IT:","LINE UP COINS.","*SLIDE ONE IN."])]
PAY=('T',110,85,"What if you drop three?",["WHAT IF YOU","*DROP THREE?"])
CHORDS=[[45,52,57,60],[43,50,55,59],[41,48,53,57],[48,55,60,64]]
FX=[('thud',0,1.07,dict(g=.3)),('thud',1,.60,dict(g=.3)),('thud',2,.60,dict(g=.3)),('thud',2,1.70,dict(g=.25)),('thud',2,2.83,dict(g=.25)),('thud',3,.20,dict(g=.25)),('thud',3,1.30,dict(g=.25)),('thud',4,1.80,dict(g=.3)),('thud',5,.33,dict(g=.3)),('thud',5,1.47,dict(g=.3)),('thud',5,2.57,dict(g=.3)),('chime',5,2.0,dict(f=520,g=.16))]
