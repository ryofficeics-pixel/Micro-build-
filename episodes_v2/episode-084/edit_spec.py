STORY=[('A',96,110,[("Can you make something float with a stick?",["CAN YOU FLOAT","*THINGS WITH","A STICK?"])],None),
 ('W',4,80,[("A tuft of thin foil. A rubbed plastic stick. Drop!",["THIN FOIL.","A RUBBED STICK.","*DROP!"])],None),
 ('X',26,70,[("It touches. And jumps away!",["IT TOUCHES...","*AND JUMPS AWAY!"])],None),
 ('C',76,120,[("Now it can't come down. The stick pushes it from below.",["IT CAN'T COME DOWN.","*THE STICK PUSHES","FROM BELOW."])],None),
 ('A',180,120,[("You can even take it for a walk.",["*TAKE IT","FOR A WALK."])],None)]
EXPL=[("Here's why. Rub plastic with wool, and extra electrons stick to it.",["HERE'S WHY.","RUBBED PLASTIC HAS","*EXTRA ELECTRONS."]),
 ("At first the stick pulls the foil in. Then they touch.",["FIRST IT PULLS.","*THEN THEY TOUCH."]),
 ("In that instant, electrons jump over to the foil. Now both are negative.",["ELECTRONS JUMP OVER.","*NOW BOTH ARE","NEGATIVE."]),
 ("And the same charges push each other away. That's why the strips spread out, too!",["SAME CHARGES","*PUSH APART.","THE STRIPS TOO!"]),
 ("Up goes the push, down goes the weight. When they're equal, it floats.",["PUSH UP,","WEIGHT DOWN.","*EQUAL: IT FLOATS."]),
 ("Foil this thin weighs almost nothing. With a coin, this would never work.",["THIN FOIL WEIGHS","ALMOST NOTHING.","*A COIN WON'T FLOAT."])]
PAY=('X',150,110,"Why does it stick to your face?",["WHY DOES IT","*STICK TO YOUR FACE?"])
CHORDS=[[48,55,60,64],[45,52,57,60],[43,50,55,59],[43,50,55,62]]
FX=[('pop',1,(39-4)/30,dict(f=300,g=.3)),('pop',2,(39-26)/30,dict(f=300,g=.35)),('whoosh',2,(40-26)/30,dict(d=1.2,g=.25,f=480)),('whoosh',4,1.,dict(d=2.,g=.15,f=420))]
