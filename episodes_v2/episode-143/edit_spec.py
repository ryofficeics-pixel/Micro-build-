GAP=.85
CAPY=dict()
STORY=[('X',150,90,[("Can falling water do your work?",["CAN FALLING WATER","*DO YOUR WORK?"])],None),
 ('A',28,118,[("Bob lifts eleven kilos. Just a bit. Ooh, heavy!",["11 KILOS.","JUST A BIT...","*HEAVY!"])],None),
 ('T',20,75,[("So Luna opens the tap.",["SO LUNA","*OPENS THE TAP."])],None),
 ('C',66,105,[("A bucket fills, gets heavy... and the wheel turns!",["A BUCKET FILLS...","GETS HEAVY...","*THE WHEEL TURNS!"])],None),
 ('D',200,130,[("And up goes the weight. Bob just watches!",["*UP GOES THE WEIGHT!","BOB JUST WATCHES."])],None)]
EXPL=[("So how does it work? Full buckets are heavy, empty ones are light. The full side sinks, and the wheel has to turn.",["FULL: HEAVY.","EMPTY: LIGHT.","THE FULL SIDE SINKS.","*THE WHEEL TURNS!"]),
 ("At the bottom, the water pours out. So those buckets ride back up empty.",["THE WATER POURS OUT.","*THEY GO UP EMPTY."]),
 ("The work comes from height. Let the water fall twice as far, and it can do twice the work!",["HIGH WATER","HAS ENERGY.","TWICE THE FALL,","*TWICE THE WORK!"]),
 ("Big dams use the same idea. Their falling water lights up whole cities.",["BIG DAMS TOO:","*FALLING WATER","*LIGHTS UP CITIES."]),
 ("Try it! Tape small cups around a paper plate, push a pencil through, and hold it under the tap.",["*TRY IT!","CUPS, PAPER PLATE,","A PENCIL.","*UNDER THE TAP!"])]
PAY=('X',240,100,"What job would you give this wheel?",["WHAT JOB WOULD YOU","*GIVE THIS WHEEL?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('splash',0,4/30,dict(g=.22)),('splash',0,60/30,dict(g=.2)),('thud',1,(134-28)/30,dict(g=.4)),('pop',2,(48-20)/30,dict(f=260,g=.3)),('splash',2,(56-20)/30,dict(g=.28)),('splash',3,6/30,dict(g=.25)),('splash',3,60/30,dict(g=.24)),('splash',4,8/30,dict(g=.2)),('chime',4,90/30,dict(f=523))]
