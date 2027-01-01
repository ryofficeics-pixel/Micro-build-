GAP=.85
CAPY=dict()
STORY=[('X',48,90,[("Can two fingers beat Bob?",["CAN TWO FINGERS","*BEAT BOB?"])],None),
 ('P',16,105,[("On a plain rope? No chance!",["A PLAIN ROPE?","*NO CHANCE!"])],None),
 ('W',18,100,[("But now the rope goes three times round a post.",["NOW THREE TIMES","*ROUND A POST."])],None),
 ('C',76,90,[("Bob pulls and pulls. She holds it with two fingers!",["BOB PULLS...","*SHE HOLDS IT WITH","TWO FINGERS!"])],None),
 ('D',160,90,[("Where did all his strength go?",["WHERE DID HIS","*STRENGTH GO?"])],None)]
EXPL=[("So where did it go? Into the post! The rope presses on it, and the post grips the rope.",["INTO THE POST!","*IT GRIPS","THE ROPE."]),
 ("Every bit of the way round takes a part of the pull. And the next bit takes a part of what is left.",["EVERY BIT TAKES","A PART.","THEN A PART OF","*WHAT IS LEFT."]),
 ("One full turn makes the pull six times smaller. Three turns? Almost three hundred times!",["1 TURN:","6 TIMES SMALLER.","3 TURNS:","*ALMOST 300 TIMES!"]),
 ("That's how one sailor can hold a whole ship.",["ONE SAILOR","*HOLDS A SHIP."]),
 ("Try it! Wind a string round a broomstick, and let a friend pull.",["*TRY IT!","A STRING,","A BROOMSTICK,","*A FRIEND."])]
PAY=('W',110,100,"How many turns would you need to hold a car?",["HOW MANY TURNS","*TO HOLD A CAR?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[48,55,60,64],[41,48,53,57]]
FX=[('rustle',0,(62-48)/30,dict(d=.3,g=.2)),('rustle',0,(84-48)/30,dict(d=.3,g=.2)),('whoosh',1,(54-16)/30,dict(d=.6,g=.26,f=340)),('rustle',1,(58-16)/30,dict(d=.8,g=.28)),('rustle',2,(40-18)/30,dict(d=.3,g=.2)),('rustle',2,(62-18)/30,dict(d=.3,g=.2)),('rustle',3,(84-76)/30,dict(d=.3,g=.22)),('rustle',3,(118-76)/30,dict(d=.3,g=.22)),('chime',3,(130-76)/30,dict(f=523,g=.16))]
