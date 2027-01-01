GAP=.85
CAPY=dict()
STORY=[('X',100,106,[("Nobody pushes her. Why does she spin faster?",["NOBODY PUSHES HER.","*WHY DOES SHE","SPIN FASTER?"])],None),
 ('B',20,126,[("Bob swings his arms. But he only wiggles.",["BOB SWINGS HIS ARMS.","*HE ONLY WIGGLES."])],None),
 ('S',2,104,[("Luna gets one push. A slow turn, with the weights far out.",["ONE PUSH.","A SLOW TURN.","*WEIGHTS FAR OUT."])],None),
 ('C',106,108,[("Now she pulls them in. Three times as fast!",["PULL THEM IN...","*3 TIMES","AS FAST!"])],None),
 ('D',218,112,[("Arms out again, and she slows right down.",["ARMS OUT AGAIN...","*SHE SLOWS DOWN."])],None)]
EXPL=[("So why does she speed up? A weight far out has a long way to go around. Close in, the circle is tiny, and it gets around much sooner.",["FAR OUT:","A LONG WAY AROUND.","CLOSE IN:","*A TINY CIRCLE."]),
 ("And pulling it in even speeds it up, like a ball rolling down a spiral.",["PULLING IT IN","*SPEEDS IT UP."]),
 ("Half as far out means four times as many turns.",["HALF AS FAR OUT?","*4 TIMES THE TURNS."]),
 ("Nothing turns her from outside. So her amount of spin stays the same. That's why Bob only wiggles, too.",["NO PUSH FROM OUTSIDE.","*HER AMOUNT OF SPIN","STAYS THE SAME."]),
 ("Try it on an office chair. A water bottle in each hand. Arms out, one push, arms in. Slowly!",["*TRY IT.","AN OFFICE CHAIR,","TWO BOTTLES.","*ARMS IN. SLOWLY!"])]
PAY=('X',116,90,"Which other athletes do this?",["WHICH OTHER","*ATHLETES DO THIS?"])
CHORDS=[[48,55,60,64],[43,50,55,59],[45,52,57,60],[41,48,53,57]]
FX=[('whoosh',0,.6,dict(d=1.6,g=.2,f=440)),('whoosh',3,.4,dict(d=1.8,g=.2,f=460)),('hum',3,.6,dict(f=150,d=2.2,g=.2)),('whoosh',4,.5,dict(d=1.5,g=.16,f=340))]
