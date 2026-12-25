STORY=[('A',70,180,[("How can metal float?",["HOW CAN","*METAL FLOAT?"])],None),
 ('X',62,160,[("A steel ball goes straight down.",["A STEEL BALL","*GOES STRAIGHT DOWN."])],None),
 ('W',1,170,[("This boat is the same steel. And the same weight.",["THIS BOAT:","SAME STEEL.","*SAME WEIGHT."])],None),
 ('C',124,238,[("It floats. It even carries the ball.",["IT FLOATS.","*IT EVEN CARRIES","THE BALL."])],None),
 ('A',138,238,[("So what's different?",["*WHAT'S DIFFERENT?"])],None)]
EXPL=[("Here's why. Anything in water pushes some water out of the way.",["HERE'S WHY.","THINGS IN WATER","*PUSH WATER AWAY."]),
 ("And the water pushes back, with the weight of the water that moved.",["WATER PUSHES BACK","*WITH THE WEIGHT OF","THE WATER MOVED."]),
 ("The ball is small. It moves only a little water. Too little to hold it up.",["SMALL BALL,","LITTLE WATER.","*TOO LITTLE."]),
 ("The boat is wide and hollow. It can move over twenty times more.",["THE BOAT IS HOLLOW.","*IT CAN MOVE OVER","20 TIMES MORE."]),
 ("It sinks just deep enough to move its own weight in water. Then it stops.",["IT SINKS UNTIL IT","MOVES ITS OWN WEIGHT.","*THEN IT FLOATS."]),
 ("Try it. A ball of clay sinks. Now shape the same clay into a bowl.",["*TRY IT.","A CLAY BALL SINKS.","*NOW SHAPE A BOWL."])]
PAY=('C',140,236,"How much could your boat carry?",["HOW MUCH COULD","*YOUR BOAT CARRY?"])
CHORDS=[[43,50,55,59],[41,48,53,57],[45,52,57,60],[43,50,55,62]]
FX=[('splash',0,(96-70)/30,dict(g=.6)),('splash',1,(96-62)/30,dict(g=.7)),('pop',1,(102-62)/30,dict(f=230,g=.5)),('splash',2,10/30,dict(g=.35)),('pop',3,(159-124)/30,dict(f=240,g=.6)),('pop',4,(159-138)/30,dict(f=240,g=.5))]
