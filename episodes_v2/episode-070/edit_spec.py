STORY=[('A',20,120,[("Which coin drops first? Black, or white?",["WHICH COIN","DROPS FIRST?","*BLACK OR WHITE?"])],None),
 ('W',4,130,[("Same plates. Same lamp in the middle. The coins are stuck on with wax.",["SAME PLATES,","SAME LAMP.","*COINS STUCK","WITH WAX."])],None),
 ('C',50,100,[("Same light on both. Wait for it.",["SAME LIGHT.","*WAIT FOR IT."])],None),
 ('X',124,120,[("Black! And the wax is running.",["*BLACK!","THE WAX RUNS."])],None),
 ('A',170,120,[("White is still holding on.",["*WHITE IS STILL","HOLDING ON."])],None)]
EXPL=[("Here's why. Light carries energy.",["HERE'S WHY.","*LIGHT CARRIES","ENERGY."]),
 ("White paint bounces most of it away. That's why it looks white.",["WHITE BOUNCES","MOST OF IT AWAY.","*SO IT LOOKS WHITE."]),
 ("Black keeps almost all of it. Nothing comes back to your eye. That's why it looks black.",["BLACK KEEPS","ALMOST ALL OF IT.","*SO IT LOOKS BLACK."]),
 ("And the light it keeps turns into heat. So the black plate gets hot fast.",["THE LIGHT IT KEEPS","TURNS INTO HEAT.","*BLACK GETS","HOT FAST."]),
 ("Wax melts at about fifty five degrees. Black got there in fifteen seconds. White was still at thirty five.",["WAX MELTS AT 55°C.","BLACK: 15 SECONDS.","*WHITE: STILL 35°C."]),
 ("Try it. Put a black and a white sheet of paper in the sun. Then touch them both.",["*TRY IT.","BLACK PAPER,","WHITE PAPER, SUN.","*THEN TOUCH."])]
PAY=('C',180,110,"What about a mirror?",["WHAT ABOUT","*A MIRROR?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[48,55,60,64],[41,48,53,57]]
FX=[('pop',3,(154-124)/30,dict(f=520,g=.45)),('thud',3,(160-124)/30,dict(g=.35)),('hum',1,(40-4)/30,dict(f=100,g=.05,d=2.5))]
