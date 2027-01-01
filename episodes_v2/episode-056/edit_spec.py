GAP=.85
CAPY=dict()
STORY=[('X',18,138,[("Steel sinks! So how can a steel boat float?",["STEEL SINKS!","*SO HOW CAN A","STEEL BOAT FLOAT?"])],None),
 ('R',8,125,[("Luna's boat weighs the same as the ball. And it floats, with her in it!",["SAME WEIGHT","AS THE BALL.","*AND IT FLOATS!"])],None),
 ('B',118,107,[("Now Bob drops the ball into the boat.",["NOW THE BALL","*GOES INTO THE BOAT."])],None),
 ('L',132,93,[("Whoa!",["*WHOA!"])],None),
 ('U',136,89,[("It only dips a bit. It carries them both!",["IT ONLY DIPS A BIT.","*IT CARRIES BOTH!"])],None)]
EXPL=[("So why does it float? Everything in water pushes some water away. And the water pushes back.",["THINGS PUSH","WATER AWAY.","*WATER PUSHES BACK."]),
 ("The ball is small. It pushes away less than one gram. That's far too little to hold it up.",["SMALL BALL:","LESS THAN 1 GRAM.","*TOO LITTLE."]),
 ("The boat is wide and hollow. It can push away sixty times more water.",["THE BOAT IS HOLLOW.","*60 TIMES","MORE WATER!"]),
 ("It goes down until the water it pushes away weighs as much as everything on board. Then it stops.",["DOWN IT GOES,","UNTIL PUSH = WEIGHT.","*THEN IT FLOATS."]),
 ("Try it. A ball of clay sinks. Now shape the same clay into a bowl.",["TRY IT:","A CLAY BALL SINKS.","*NOW SHAPE A BOWL."])]
PAY=('R',150,75,"How much could your boat carry?",["HOW MUCH COULD","*YOUR BOAT CARRY?"])
CHORDS=[[43,50,55,59],[41,48,53,57],[45,52,57,60],[43,50,55,62]]
FX=[('splash',0,(49-18)/30,dict(g=.6)),('pop',0,(54-18)/30,dict(f=230,g=.45)),('splash',1,(10-8)/30,dict(g=.22)),('splash',1,(46-8)/30,dict(g=.22)),('splash',1,(84-8)/30,dict(g=.2)),('pop',2,(145-118)/30,dict(f=240,g=.5)),('splash',2,(148-118)/30,dict(g=.25)),('pop',3,(145-132)/30,dict(f=240,g=.45)),('splash',4,(147-136)/30,dict(g=.3))]
