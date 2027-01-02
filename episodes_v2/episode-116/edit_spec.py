GAP=.85
CAPY=dict()
STORY=[('X',214,95,[("Which one goes to the top when you shake it?",["SHAKE THE JAR.","*WHO GETS TO THE TOP?"])],None),
 ('A',6,100,[("Bob wants the big nut. But he can't reach it!",["BOB WANTS","THE BIG NUT.","*CAN'T REACH IT!"])],None),
 ('B',84,100,[("Luna puts the lid on. Now shake, shake, shake!",["LID ON.","*SHAKE, SHAKE,","SHAKE!"])],None),
 ('C',246,100,[("And up it climbs, step by step.",["*UP IT CLIMBS,","STEP BY STEP."])],None),
 ('D',364,96,[("There it is: the biggest one, right on top.",["THERE IT IS!","*RIGHT ON TOP."])],None)]
EXPL=[("So why does the biggest one climb? Every shake throws everything up a little. Now there's a gap under the big nut, and little beans roll in.",["EVERY SHAKE","THROWS THEM UP.","A GAP UNDERNEATH:","*BEANS ROLL IN."]),
 ("So the nut can't fall all the way back. It has gone up one small step. And a gap big enough for the nut? That almost never opens.",["IT CAN'T GO BACK.","*ONE STEP UP.","A GAP THAT BIG?","*ALMOST NEVER."]),
 ("Nineteen shakes, nineteen small steps, and it was on top.",["19 SHAKES,","19 SMALL STEPS.","*ON TOP!"]),
 ("Look in your cereal box: big pieces on top, crumbs at the bottom!",["YOUR CEREAL BOX:","BIG ON TOP,","*CRUMBS BELOW."]),
 ("Try it! Hide a ping-pong ball under rice in a jar. Lid on, and shake it up and down.",["*TRY IT!","PING-PONG BALL","UNDER RICE.","*LID ON. SHAKE."])]
PAY=('X',240,97,"What if the big one were as heavy as iron?",["WHAT IF THE BIG ONE","*WERE IRON?"])
CHORDS=[[48,55,60,64],[43,50,55,59],[45,52,57,60],[41,48,53,57]]
_S=lambda i,a,n:[('rustle',i,(120+11*j+3-a)/30,dict(g=.28)) for j in range(22) if .05<(120+11*j+3-a)/30<n/30-.35]
FX=_S(0,214,92)+[('rustle',1,.7,dict(g=.2)),('rustle',1,1.5,dict(g=.2)),('thud',2,(108-84)/30,dict(g=.2))]+_S(2,84,92)+_S(3,246,92)+[('chime',4,(436-364)/30,dict(f=523,g=.22))]
