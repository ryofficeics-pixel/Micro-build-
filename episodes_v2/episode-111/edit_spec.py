STORY=[('A',20,117,[("Three holes. Which one squirts the farthest?",["THREE HOLES.","WHICH ONE SQUIRTS","*THE FARTHEST?"])],None),
 ('X',16,101,[("Plugs out! Same water, same holes.",["PLUGS OUT!","SAME WATER,","*SAME HOLES."])],None),
 ('C',60,85,[("The lowest one wins.",["*THE LOWEST","ONE WINS!"])],None),
 ('W',110,110,[("As the water sinks, every squirt gets shorter.",["AS THE WATER SINKS","*EVERY SQUIRT","GETS SHORTER."])],None),
 ('X',185,85,[("And the top one gives up.",["*THE TOP ONE","GIVES UP."])],None)]
EXPL=[("Here's why. Water is heavy. The water on top presses on the water below.",["HERE'S WHY.","WATER IS HEAVY.","*IT PRESSES DOWN."]),
 ("The deeper you go, the more water sits on top. So the pressure grows.",["DEEPER DOWN:","*MORE PRESSURE."]),
 ("The lowest hole gets the hardest push. So its water shoots out fastest.",["LOWEST HOLE:","*THE HARDEST PUSH."]),
 ("Four times as deep makes it twice as fast.",["4 TIMES AS DEEP","*= 2 TIMES","AS FAST."]),
 ("That's why towns put their water up in a tower. The height does the pushing.",["WATER TOWERS:","*THE HEIGHT","DOES THE PUSHING."]),
 ("And why your ears hurt at the bottom of a pool.",["YOUR EARS","*FEEL IT, TOO."])]
PAY=('W',60,95,"What if the tower stood right on the ground?",["WHAT IF THE TOWER","*STOOD RIGHT","ON THE GROUND?"])
CHORDS=[[45,52,57,60],[48,55,60,64],[43,50,55,59],[41,48,53,57]]
FX=[('pop',0,10/30,dict(f=300,g=.3)),('splash',0,16/30,dict(g=.3)),('pop',1,14/30,dict(f=300,g=.35)),('splash',2,.1,dict(g=.3)),('splash',2,1.4,dict(g=.25)),('splash',3,.3,dict(g=.2)),('splash',3,2.,dict(g=.18))]
