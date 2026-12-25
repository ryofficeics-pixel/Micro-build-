STORY=[('A',104,216,[("Can liquids stack like a cake?",["CAN LIQUIDS","*STACK LIKE A CAKE?"])],None),
 ('W',1,132,[("Honey, dish soap, water, oil. Now drop five balls.",["HONEY, DISH SOAP,","WATER, OIL.","*NOW DROP FIVE BALLS."])],None),
 ('X',12,122,[("Steel goes to the floor. Red stops on the honey.",["STEEL: THE FLOOR.","*RED: ON THE HONEY."])],None),
 ('C',80,186,[("White, wood, cork. A new floor for each.",["WHITE. WOOD. CORK.","*A NEW FLOOR","FOR EACH."])],None),
 ('A',186,248,[("Five balls, five floors.",["*FIVE BALLS,","FIVE FLOORS."])],None)]
EXPL=[("Here's why. Fill the same cup with each liquid, and weigh it. Honey is the heaviest.",["HERE'S WHY.","SAME CUP,","DIFFERENT WEIGHT.","*HONEY WINS."]),
 ("That's density. How much stuff is packed into the same space.",["THAT'S DENSITY.","*HOW MUCH STUFF","IN THE SAME SPACE."]),
 ("Heavier liquid slides under lighter liquid. So the layers sort themselves.",["HEAVY SLIDES","UNDER LIGHT.","*LAYERS SORT","THEMSELVES."]),
 ("A ball falls until the liquid below is denser than the ball. Then it stops.",["A BALL FALLS UNTIL","THE LIQUID BELOW","*IS DENSER."]),
 ("The sea does this too. Cold, salty water hides under warm water.",["THE SEA DOES IT.","WARM ON TOP,","*COLD, SALTY","WATER BELOW."]),
 ("Try it. Pour slowly, over the back of a spoon. Honey first, oil last.",["*TRY IT.","POUR SLOWLY,","OVER A SPOON.","*HONEY FIRST,","OIL LAST."])]
PAY=('X',50,170,"Where would a grape stop?",["WHERE WOULD","*A GRAPE STOP?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[41,48,53,57],[43,50,55,62]]
FX=[('splash',i,(e-a)/30,dict(g=.4)) for i,a,b in((0,104,216),(1,1,132),(2,12,122),(3,80,186)) for e in(19,55,91,127,155) if a+3<e<b-8]
