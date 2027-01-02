GAP=.85
CAPY=dict()
STORY=[('X',30,110,[("How can hot water open a stuck jar?",["HOW CAN","HOT WATER OPEN","*A STUCK JAR?"])],None),
 ('T',16,134,[("Bob twists with everything he has. Nothing.",["BOB TWISTS HARD.","*NOTHING."])],None),
 ('W',34,112,[("So Luna pours hot water on it. Only on the lid.",["HOT WATER.","*ONLY ON THE LID."])],None),
 ('O',10,120,[("Same hands. Same twist. And it turns!",["SAME HANDS,","SAME TWIST.","*IT TURNS!"])],None),
 ('B',116,109,[("Sweets!",["*SWEETS!"])],None)]
EXPL=[("So why does that help? Warm things grow a little. The thin steel lid warms up fast. The thick glass stays cool.",["WARM THINGS GROW.","THIN STEEL: HOT.","*THICK GLASS: COOL."]),
 ("So the lid gets wider. Only by about a hundredth of a millimeter.",["THE LID GETS WIDER.","*0.01 MILLIMETERS."]),
 ("That sounds like nothing. But now it squeezes the glass a lot less. Less grip means less friction.",["SOUNDS LIKE","NOTHING?","*LESS GRIP,","LESS FRICTION."]),
 ("So the same pull can turn it.",["*THE SAME PULL","TURNS IT."]),
 ("Try it. Hold a stuck lid under warm water for half a minute. Then dry it, and twist.",["*TRY IT.","WARM WATER,","30 SECONDS.","*DRY, AND TWIST."])]
PAY=('X',40,110,"What if you warm the glass instead?",["WARM THE GLASS","*INSTEAD?"])
CHORDS=[[43,50,55,59],[48,55,60,64],[45,52,57,60],[41,48,53,57]]
FX=[('splash',0,.35,dict(g=.3)),('rustle',1,.5,dict(d=.8,g=.12)),('rustle',1,1.9,dict(d=1.0,g=.14)),('splash',2,.2,dict(g=.35)),('splash',2,1.2,dict(g=.25)),('rustle',3,.5,dict(d=.7,g=.2)),('rustle',3,1.6,dict(d=.7,g=.2)),('pop',3,(97-10)/30,dict(f=260,g=.4)),('chime',4,.4,dict(f=523))]
