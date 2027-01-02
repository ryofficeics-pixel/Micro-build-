GAP=.85
CAPY=dict()
STORY=[('X',112,90,[("Can a screw lift water?",["CAN A SCREW","*LIFT WATER?"])],None),
 ('A',46,115,[("Bob turns and turns. Nothing comes out!",["BOB TURNS","AND TURNS...","*NOTHING!"])],None),
 ('B',10,85,[("Try the other way, Bob!",["*THE OTHER WAY,","BOB!"])],None),
 ('C',60,100,[("Now a little pool of water rides up in every turn.",["A LITTLE POOL","*IN EVERY TURN."])],None),
 ('D',116,125,[("Up, over the edge, and into Luna's glass!",["UP, OVER THE EDGE,","*INTO LUNA'S GLASS!"])],None)]
EXPL=[("So how does a screw lift water? It is only a ramp, wrapped around a stick.",["A SCREW IS A RAMP,","*WRAPPED AROUND","A STICK."]),
 ("Tilt it, and every turn gets a low spot, like a little bowl. Water runs in, and stays there.",["TILT IT:","EVERY TURN HAS","*A LOW SPOT.","WATER STAYS THERE."]),
 ("Now turn it. The low spot slides up, and the water slides with it. The wrong way? It slides back down.",["TURN IT:","THE LOW SPOT SLIDES UP.","*THE WATER GOES TOO!","WRONG WAY? DOWN."]),
 ("It isn't free. Your arm does the lifting. But this one lifts 40 liters in a minute!",["YOUR ARM LIFTS IT:","*40 LITERS","EVERY MINUTE!"]),
 ("Try it! Wrap a clear tube around a bottle, tilt it into water, and turn.",["*TRY IT!","CLEAR TUBE, BOTTLE,","TILT IT INTO WATER.","*TURN!"])]
PAY=('B',236,95,"What would you lift with a screw?",["WHAT WOULD YOU","*LIFT WITH A SCREW?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('splash',0,(128-112)/30,dict(g=.28)),('splash',0,(158-112)/30,dict(g=.26)),('hum',1,.1,dict(f=120,d=2.2,g=.2)),('hum',2,.1,dict(f=130,d=2.4,g=.2)),('hum',3,.1,dict(f=130,d=3.,g=.18)),('splash',4,(128-116)/30,dict(g=.3)),('splash',4,(158-116)/30,dict(g=.28)),('splash',4,(188-116)/30,dict(g=.28)),('splash',4,(218-116)/30,dict(g=.25))]
