GAP=.85
CAPY=dict()
STORY=[('X',50,104,[("How can Luna lift what Bob can't?",["HOW CAN LUNA LIFT","*WHAT BOB CAN'T?"])],None),
 ('B',14,140,[("Solid iron. Bob pulls with all he's got. It won't move.",["SOLID IRON.","BOB PULLS HARD.","*IT WON'T MOVE."])],None),
 ('L',18,96,[("Luna just turns a handle.",["LUNA JUST TURNS","*A HANDLE."])],None),
 ('C',98,84,[("And it climbs right up the screw.",["*IT CLIMBS","THE SCREW."])],None),
 ('P',190,95,[("Bob pushes down. It stays up!",["BOB PUSHES DOWN.","*IT STAYS UP!"])],None)]
EXPL=[("So why could she lift it? Think of a ramp. You push less, but you go farther.",["A RAMP IS EASIER.","*LESS PUSH,","MORE DISTANCE."]),
 ("Now wrap that ramp around a rod. That's a screw! A long way in a small space.",["WRAP IT UP:","THAT'S A SCREW!","*A LONG WAY","IN A SMALL SPACE."]),
 ("Her hand goes ten times as far as the iron. So she needs about a tenth of the force. Plus some for friction.",["10 TIMES AS FAR,","*A TENTH OF","THE FORCE.","PLUS FRICTION."]),
 ("Jar lids, faucets, car jacks. They're all little ramps going round.",["JAR LIDS. FAUCETS.","CAR JACKS.","*RAMPS GOING ROUND."]),
 ("Try it. Cut out a paper triangle and roll it around a pencil. You just made a screw.",["*TRY IT.","PAPER TRIANGLE,","ROUND A PENCIL.","*YOU MADE A SCREW."])]
PAY=('X',60,104,"What if the ramp were steeper?",["WHAT IF THE RAMP","*WERE STEEPER?"])
CHORDS=[[43,50,55,59],[48,55,60,64],[45,52,57,60],[43,50,55,62]]
FX=[('hum',0,.1,dict(f=130,d=3.0,g=.3)),('hum',2,.1,dict(f=130,d=2.8,g=.35)),('hum',3,.1,dict(f=130,d=2.2,g=.35)),('thud',4,(208-190)/30,dict(g=.3)),('chime',4,2.1,dict(f=523))]
