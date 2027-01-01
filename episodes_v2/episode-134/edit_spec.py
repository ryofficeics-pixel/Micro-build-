GAP=.85
CAPY=dict()
STORY=[('X',70,90,[("Can loose sticks carry Bob?",["CAN LOOSE STICKS","*CARRY BOB?"])],None),
 ('A',16,110,[("No nails, no glue. Luna presses on it, and it holds!",["NO NAILS.","NO GLUE.","*IT HOLDS!"])],None),
 ('B',116,115,[("Bob lifts it to take a look. Oh no!",["BOB LIFTS IT","TO TAKE A LOOK.","*OH NO!"])],None),
 ('C',60,70,[("So they build a big one.",["*SO THEY BUILD","A BIG ONE."])],None),
 ('S',100,112,[("It carries him! Even when he bounces.",["*IT CARRIES HIM!","EVEN WHEN","HE BOUNCES."])],None)]
EXPL=[("So why does it hold? Every stick goes over one red stick, under the next, and over again.",["OVER, UNDER,","*OVER AGAIN."]),
 ("Push down, and the neighbors press back. So every stick is pinched. The harder you push, the harder it grips!",["PUSH DOWN:","THE NEIGHBORS","PRESS BACK.","*MORE PUSH,","MORE GRIP!"]),
 ("But lift it, and nothing pinches anymore. It falls apart.",["LIFT IT:","NOTHING PINCHES.","*IT FALLS APART."]),
 ("Leonardo da Vinci drew it more than five hundred years ago, for armies that had to cross a river fast.",["LEONARDO DREW IT","*500 YEARS AGO."]),
 ("Try it with ice cream sticks. No glue allowed!",["*TRY IT!","ICE CREAM STICKS.","*NO GLUE!"])]
PAY=('S',110,104,"How long could you make it?",["HOW LONG","*COULD YOU MAKE IT?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('rustle',0,(92-70)/30,dict(d=.25,g=.15)),('rustle',1,(36-16)/30,dict(d=.5,g=.15)),('rustle',2,(140-116)/30,dict(d=.9,g=.4)),('thud',2,(152-116)/30,dict(g=.3)),('thud',2,(158-116)/30,dict(g=.2)),('rustle',4,(110-100)/30,dict(d=.3,g=.15)),('chime',4,(154-100)/30,dict(f=523,g=.18))]
