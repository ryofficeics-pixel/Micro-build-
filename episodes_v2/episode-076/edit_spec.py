GAP=.85
CAPY=dict()
STORY=[('X',16,104,[("Why does this car run away from Bob's magnet?",["WHY DOES THE CAR","RUN AWAY FROM","*BOB'S MAGNET?"])],None),
 ('R',58,128,[("He follows. It rolls away again. He never even touched it.",["IT ROLLS AWAY","AGAIN.","*NO TOUCHING."])],None),
 ('G',18,152,[("Luna has a magnet too. Magnet ping-pong!",["LUNA'S MAGNET.","*MAGNET","PING-PONG!"])],None),
 ('F',56,100,[("Then Bob turns his magnet over. And now?",["BOB TURNS","HIS MAGNET OVER.","*AND NOW?"])],None),
 ('B',142,109,[("Got it!",["*GOT IT!"])],None)]
EXPL=[("So why did it run? Every magnet has two ends. A north, and a south. Different ends pull together. Same ends push apart.",["EVERY MAGNET HAS","NORTH AND SOUTH.","DIFFERENT: PULL.","*SAME: PUSH."]),
 ("Around each magnet is an invisible field. That's what does the pushing.",["AN INVISIBLE FIELD","*DOES THE PUSHING."]),
 ("The closer they get, the harder it pushes. At half the distance, about sixteen times harder.",["HALF THE DISTANCE:","*ABOUT 16 TIMES","THE PUSH."]),
 ("Some real trains float on magnets like this. Nothing touches the track.",["SOME REAL TRAINS","*FLOAT ON MAGNETS."]),
 ("Try it. Push two fridge magnets together. Then turn one over.",["*TRY IT.","TWO MAGNETS.","*TURN ONE OVER."])]
PAY=('X',30,104,"Could you float a whole car like this?",["COULD YOU FLOAT","*A WHOLE CAR?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[48,55,60,64],[43,50,55,62]]
FX=[('whoosh',0,.5,dict(d=1.8,g=.2,f=420)),('whoosh',1,.3,dict(d=1.4,g=.2,f=420)),('whoosh',2,.4,dict(d=1.2,g=.2,f=420)),('whoosh',2,1.5,dict(d=1.0,g=.2,f=420)),('whoosh',2,2.6,dict(d=1.0,g=.2,f=420)),('thud',3,(131-56)/30,dict(g=.5)),('chime',4,.5,dict(f=523))]
