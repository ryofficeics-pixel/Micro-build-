GAP=.85
CAPY=dict()
STORY=[('X',18,138,[("Steel sinks! So how can a steel boat float?",["STEEL SINKS!","*SO HOW CAN A","STEEL BOAT FLOAT?"])],None),
 ('R',8,162,[("Luna's boat weighs the same as the ball. And it floats, with her in it!",["SAME WEIGHT","AS THE BALL.","*AND IT FLOATS!"])],None),
 ('B',118,107,[("Now Bob drops the ball into the boat.",["NOW THE BALL","*GOES INTO THE BOAT."])],None),
 ('L',132,93,[("Whoa!",["*WHOA!"])],None),
 ('U',134,92,[("It only dips a bit. It carries them both!",["IT ONLY DIPS A BIT.","*IT CARRIES BOTH!"])],None)]
EXPL=[("So why does it float? Everything in water pushes some water away. And the water pushes back.",["THINGS PUSH","WATER AWAY.","*WATER PUSHES BACK."]),
 ("The ball is small. It pushes away less than one gram. That's far too little to hold it up.",["SMALL BALL:","LESS THAN 1 GRAM.","*TOO LITTLE."]),
 ("The boat is wide and hollow. It can push away sixty times more water.",["THE BOAT IS HOLLOW.","*60 TIMES","MORE WATER!"]),
 ("It goes down until the water it pushes away weighs as much as everything on board. Then it stops.",["DOWN IT GOES,","UNTIL PUSH = WEIGHT.","*THEN IT FLOATS."]),
 ("Try it. A ball of clay sinks. Now shape the same clay into a bowl.",["TRY IT:","A CLAY BALL SINKS.","*NOW SHAPE A BOWL."])]
PAY=('R',150,76,"How much could your boat carry?",["HOW MUCH COULD","*YOUR BOAT CARRY?"])
CHORDS=[[43,50,55,59],[41,48,53,57],[45,52,57,60],[43,50,55,62]]
FX=[('splash', 0, 1.0333333333333334, {'g': 0.6}), ('pop', 0, 1.2, {'f': 230, 'g': 0.45}), ('splash', 1, 0.06666666666666667, {'g': 0.22}), ('splash', 1, 1.2666666666666666, {'g': 0.22}), ('splash', 1, 2.533333333333333, {'g': 0.2}), ('pop', 2, 0.9, {'f': 240, 'g': 0.5}), ('splash', 2, 1.0, {'g': 0.25}), ('pop', 3, 0.43333333333333335, {'f': 240, 'g': 0.45}), ('splash', 4, 0.433, {'g': 0.3})]
