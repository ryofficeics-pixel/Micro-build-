GAP=.85
CAPY=dict()
STORY=[('X',40,90,[("Can a bridge stand with no glue at all?",["CAN A BRIDGE STAND","*WITH NO GLUE?"])],None),
 ('F',14,105,[("Bob squeezes a row of stones. A bridge! And then he lets go.",["BOB'S BRIDGE!","THEN...","*HE LETS GO."])],None),
 ('A',20,110,[("Luna builds an arch on a wooden form. And she pulls it out!",["LUNA'S ARCH.","SHE PULLS OUT","*THE WOOD!"])],None),
 ('C',116,85,[("It stays! Even with a heavy weight on top.",["*IT STAYS!","EVEN WITH","A HEAVY WEIGHT."])],None),
 ('D',186,105,[("Bob pushes as hard as he can. Not one stone moves!",["BOB PUSHES HARD.","*NOT ONE STONE","MOVES!"])],None)]
EXPL=[("So why does it stand? Each stone is a wedge, wider at the top. It can't slip down between its neighbors.",["EACH STONE","IS A WEDGE.","*IT CAN'T","SLIP DOWN."]),
 ("So it leans on them, and they lean on the next ones. The weight travels around the curve, into the ground.",["EACH ONE LEANS","ON THE NEXT.","THE WEIGHT GOES","*AROUND THE CURVE."]),
 ("Bend a stone, and it breaks. But squeeze it, and it's ten times stronger!",["BENDING: WEAK.","SQUEEZING:","*10 TIMES STRONGER!"]),
 ("The Romans built like this. Some of their bridges are two thousand years old!",["ROMAN BRIDGES:","*2,000 YEARS OLD!"]),
 ("Try it! Squeeze a row of books between your hands, and lift them all.",["*TRY IT!","SQUEEZE A ROW","OF BOOKS.","*LIFT THEM ALL!"])]
PAY=('A',150,110,"Which stone would you pull out first?",["WHICH STONE WOULD","*YOU PULL OUT?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('rustle',0,.2,dict(d=1.4,g=.22)),('thud',1,(66-14)/30,dict(g=.45)),('rustle',2,(48-20)/30,dict(d=1.4,g=.25)),('thud',3,(166-116)/30,dict(g=.35)),('chime',4,1.6,dict(f=523,g=.16))]
