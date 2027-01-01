GAP=.85
CAPY=dict()
STORY=[('X',44,96,[("Can you drop a coin without touching it?",["CAN YOU DROP","A COIN WITHOUT","*TOUCHING IT?"])],None),
 ('P',22,128,[("Bob pulls the card. Slowly. And the coin comes along.",["BOB PULLS SLOWLY.","*THE COIN","COMES ALONG."])],None),
 ('J',20,76,[("Now Luna. One quick jerk!",["NOW LUNA.","*ONE QUICK JERK!"])],None),
 ('C',58,92,[("Plop! Straight into the glass.",["*PLOP!","INTO THE GLASS."])],None),
 ('D',108,82,[("The coin hardly moved. Only the card did!",["THE COIN","*HARDLY MOVED."])],None)]
EXPL=[("So why does the coin stay? It's lazy. It stays where it is, unless something pushes it. And the only push is the card, rubbing underneath.",["THE COIN IS LAZY.","*IT STAYS PUT.","THE ONLY PUSH:","*THE CARD RUBS","UNDERNEATH."]),
 ("Pull slowly, and rubbing has plenty of time to bring the coin along.",["SLOW PULL:","*RUBBING HAS TIME."]),
 ("Jerk it, and the card is gone before the coin gets going.",["QUICK JERK:","*NO TIME AT ALL."]),
 ("Then nothing holds the coin up. So it falls straight down.",["NOTHING HOLDS IT UP.","*IT FALLS","STRAIGHT DOWN."]),
 ("Try it. A glass, a playing card and a coin. Flick the card away with one finger!",["*TRY IT.","GLASS, CARD, COIN.","*FLICK THE CARD!"])]
PAY=('X',56,100,"How many coins could you stack on the card?",["HOW MANY COINS","*COULD YOU STACK?"])
CHORDS=[[48,55,60,64],[45,52,57,60],[43,50,55,59],[41,48,53,57]]
FX=[('whoosh',0,(64-44)/30,dict(d=.7,g=.26,f=480)),('chime',0,(107-44)/30,dict(f=520,g=.2)),('rustle',1,.3,dict(d=2.4,g=.22)),('whoosh',2,(64-20)/30,dict(d=.7,g=.28,f=480)),('whoosh',3,.1,dict(d=.6,g=.22,f=480)),('chime',3,(107-58)/30,dict(f=520,g=.22)),('chime',5,(107-56)/30,dict(f=520,g=.16))]
