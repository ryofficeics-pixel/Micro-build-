GAP=.85
CAPY=dict()
STORY=[('X',52,92,[("What really holds a suction cup on?",["WHAT REALLY HOLDS","*A SUCTION CUP ON?"])],None),
 ('P',30,121,[("Bob pulls with all his strength. Up comes the table!",["BOB PULLS HARD.","*UP COMES THE TABLE!"])],None),
 ('L',2,80,[("Luna has an idea. One finger.",["LUNA HAS AN IDEA.","*ONE FINGER."])],None),
 ('C',46,84,[("She lifts the edge, just a tiny bit. Pop!",["LIFT THE EDGE.","*POP!"])],None),
 ('D',96,95,[("So easy!",["*SO EASY!"])],None)]
EXPL=[("So why wouldn't it let go? Pushing the cup flat squeezes the air out. Then the rubber springs back a little. The bit of air left inside has more room, and pushes less.",["PUSH IT FLAT:","*THE AIR GOES OUT.","AIR LEFT INSIDE","*PUSHES LESS."]),
 ("But the air outside pushes as hard as ever. Fifteen pounds on every square inch! On this cup, that's more than a thousand pounds.",["AIR OUTSIDE PUSHES","*AS HARD AS EVER.","ON THIS CUP:","*OVER 1,000 POUNDS."]),
 ("Lift the edge, and air rushes in. Now both sides push the same, and it lets go.",["LIFT THE EDGE:","AIR RUSHES IN.","*BOTH SIDES EQUAL."]),
 ("So on the Moon, with no air around, a suction cup wouldn't stick at all.",["ON THE MOON?","*IT WOULDN'T STICK."]),
 ("Try it. Press a suction cup on a window. Then on a brick. Air sneaks in through the rough spots, and it comes right off.",["*TRY IT.","ON A WINDOW: STICKS.","ON A BRICK:","*IT COMES OFF."])]
PAY=('X',62,89,"Why does it hold better when it's wet?",["WHY DOES IT","HOLD BETTER","*WHEN IT'S WET?"])
CHORDS=[[43,50,55,59],[48,55,60,64],[41,48,53,57],[45,52,57,60]]
FX=[('thud',0,(119-52)/30,dict(g=.45)),('thud',1,(119-30)/30,dict(g=.45)),('rustle',1,(40-30)/30,dict(g=.2)),('pop',3,(70-46)/30,dict(f=230,g=.45)),('whoosh',3,(71-46)/30,dict(d=.4,g=.2,f=420))]
