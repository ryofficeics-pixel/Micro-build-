STORY=[('A',14,95,[("Which one goes to the top when you shake it?",["SHAKE THE JAR.","*WHO GETS","TO THE TOP?"])],None),
 ('W',4,80,[("One big nut, right at the bottom. Hundreds of beans on it.",["ONE BIG NUT","*AT THE BOTTOM."])],None),
 ('X',52,100,[("Shake, shake, shake. Up it climbs!",["SHAKE, SHAKE...","*UP IT CLIMBS!"])],None),
 ('C',176,95,[("There it is, looking out of the beans!",["*THERE IT IS!"])],None),
 ('A',216,90,[("The biggest and heaviest one ends up on top.",["THE HEAVIEST ONE","*ENDS UP ON TOP."])],None)]
EXPL=[("Here's why. Every shake throws everything up a little.",["HERE'S WHY.","*EVERY SHAKE","THROWS THEM UP."]),
 ("Now there's a gap under the big nut. And little beans roll in.",["A GAP UNDERNEATH.","*BEANS ROLL IN."]),
 ("So the nut can't fall all the way back. It has gone up one small step.",["IT CAN'T GO BACK.","*ONE STEP UP."]),
 ("But a gap for the big nut to drop into? That almost never opens.",["A GAP BIG ENOUGH","FOR THE NUT?","*ALMOST NEVER."]),
 ("Step by step, the big one rides up on the little ones.",["*STEP BY STEP","TO THE TOP."]),
 ("Look in your cereal box: big pieces on top, crumbs at the bottom!",["YOUR CEREAL BOX:","BIG ON TOP,","*CRUMBS BELOW."])]
PAY=('X',150,90,"Try it with rice and a ping-pong ball!",["TRY IT!","*RICE + A","PING-PONG BALL"])
CHORDS=[[48,55,60,64],[43,50,55,59],[45,52,57,60],[41,48,53,57]]
FX=[('rustle',0,.65+.37*i,dict(g=.3)) for i in range(6)]+[('rustle',1,1.0+.37*i,dict(g=.3)) for i in range(4)]+[('rustle',2,.1+.37*i,dict(g=.3)) for i in range(8)]+[('rustle',3,.1+.37*i,dict(g=.28)) for i in range(7)]+[('chime',4,1.8,dict(g=.25))]
