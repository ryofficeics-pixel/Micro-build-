GAP=.85
CAPY=dict()
STORY=[('X',30,118,[("Nobody touches this needle. So why does it turn?",["NOBODY TOUCHES IT.","*WHY DOES","THE NEEDLE TURN?"])],None),
 ('P',12,158,[("Bob's needle floats on cork. He spins it. It stops anywhere.",["BOB SPINS IT.","*IT STOPS","ANYWHERE."])],None),
 ('M',10,140,[("Luna strokes it with a magnet. Always the same way.",["LUNA'S MAGNET.","*ALWAYS THE","SAME WAY."])],None),
 ('C',20,140,[("Let go. It swings round, and stops like the compass.",["LET GO.","*IT COPIES","THE COMPASS."])],None),
 ('B',146,109,[("That way is north!",["*THAT WAY","IS NORTH!"])],None)]
EXPL=[("So why does it turn? Steel is full of tiny magnets, pointing every which way. Stroke it one way, and they line up.",["STEEL IS FULL OF","TINY MAGNETS.","*STROKE IT:","THEY LINE UP."]),
 ("Now the whole needle is one magnet, with a north end and a south end.",["NOW THE NEEDLE","*IS ONE MAGNET."]),
 ("And the Earth is a magnet too. A huge one. It tugs on both ends, until the needle lines up.",["THE EARTH IS","A MAGNET TOO.","*IT TUGS THE NEEDLE","INTO LINE."]),
 ("The tug is tiny. That's why it has to float. On a table, friction would win.",["THE TUG IS TINY.","*FLOATING MEANS","ALMOST NO FRICTION."]),
 ("Try it with a grown-up. Stroke a needle fifty times, same way. Lay it on a floating leaf.",["*TRY IT.","STROKE 50 TIMES,","SAME WAY.","*FLOAT IT","ON A LEAF."])]
PAY=('X',40,116,"What happens at the North Pole?",["WHAT HAPPENS AT","*THE NORTH POLE?"])
CHORDS=[[45,52,57,60],[43,50,55,59],[48,55,60,64],[43,50,55,62]]
FX=[('splash',1,(22-12)/30,dict(g=.25)),('splash',1,(92-12)/30,dict(g=.22)),('rustle',2,(14-10)/30,dict(d=.9,g=.16)),('rustle',2,(54-10)/30,dict(d=.9,g=.16)),('rustle',2,(94-10)/30,dict(d=.9,g=.16)),('splash',3,.25,dict(g=.2)),('chime',4,.5,dict(f=523))]
