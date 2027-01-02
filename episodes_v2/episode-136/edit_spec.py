GAP=.85
CAPY=dict()
STORY=[('X',104,90,[("What is holding this table up?",["WHAT IS HOLDING","*THIS TABLE UP?"])],None),
 ('A',20,110,[("Bob puts a heavy weight on it. It doesn't even wobble.",["A HEAVY WEIGHT.","*NO WOBBLE!"])],None),
 ('X',112,75,[("He pushes. It still floats!",["HE PUSHES.","*IT STILL FLOATS!"])],None),
 ('R',156,90,[("Luna knows the secret: the short red string.",["THE SECRET:","*THE SHORT","RED STRING."])],None),
 ('D',206,95,[("Snip! And down it comes.",["SNIP!","*DOWN IT COMES."])],None)]
EXPL=[("So how can a string hold up a table? Look: two arms reach past each other. The top's arm ends below the other one.",["TWO ARMS","REACH PAST","*EACH OTHER."]),
 ("So the red string runs from the high arm down to the low one. The whole top hangs from it!",["THE WHOLE TOP","*HANGS FROM","THE RED STRING."]),
 ("One string alone, and it would tip over. The three blue ones pull down and stop that.",["ONE STRING ALONE?","IT TIPS OVER.","*THREE BLUE ONES","STOP THE TIPPING."]),
 ("Your body does it, too. Bones push, and tendons pull.",["YOUR BODY TOO:","BONES PUSH,","*TENDONS PULL."]),
 ("Try it with toy bricks and four pieces of string!",["*TRY IT!","TOY BRICKS,","*FOUR STRINGS."])]
PAY=('A',150,78,"Which string would you cut first?",["WHICH STRING","*WOULD YOU CUT?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('hum',0,.1,dict(f=140,d=2.4,g=.22)),('thud',1,(88-20)/30,dict(g=.3)),('pop',4,(222-206)/30,dict(g=.35)),('thud',4,(230-206)/30,dict(g=.5))]
