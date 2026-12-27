STORY=[('A',102,120,[("Can this little weight lift that big one?",["CAN THE LITTLE ONE","*LIFT THE BIG ONE?"])],None),
 ('W',22,139,[("A hundred grams of brass. Eight hundred of iron. Let go!",["100 g OF BRASS.","800 g OF IRON.","*LET GO!"])],None),
 ('X',138,117,[("It's going up! Slowly. Watch the red pointer.",["IT'S GOING UP!","*WATCH THE POINTER."])],None),
 ('C',192,130,[("There's only water between them.",["*ONLY WATER","BETWEEN THEM."])],None),
 ('A',272,110,[("Eight times heavier. And up it went.",["8 TIMES HEAVIER.","*AND UP IT WENT."])],None)]
EXPL=[("Here's why. Push on trapped water, and it pushes back in every direction.",["HERE'S WHY.","*WATER PUSHES","EVERY WAY."]),
 ("Just as hard on every square centimeter. That's pressure.",["THE SAME ON EVERY","SQUARE CENTIMETER.","*PRESSURE."]),
 ("The big piston has nine times the area. So it gets nine times the push.",["9 TIMES THE AREA,","*9 TIMES THE PUSH."]),
 ("Is that free? No. The small piston sinks nine centimeters. The big one rises only one.",["DOWN 9 cm.","*UP ONLY 1 cm."]),
 ("Far with a little force, or a short way with a lot. The work is the same.",["LONG WAY, SMALL FORCE.","SHORT WAY, BIG FORCE.","*SAME WORK."]),
 ("Car brakes, diggers, dump trucks. They all do this, with oil.",["CAR BRAKES.","DIGGERS.","*ALL WITH OIL."])]
PAY=('X',242,120,"Why use oil and not air?",["WHY OIL,","*AND NOT AIR?"])
CHORDS=[[41,48,53,57],[43,50,55,59],[48,55,60,64],[45,52,57,60]]
FX=[('pop',1,(44-22)/30+92/30,dict(f=260,g=.3)),('hum',2,.1,dict(f=110,d=3.4,g=.4)),('hum',1,.9+92/30,dict(f=110,d=.8,g=.4))]
