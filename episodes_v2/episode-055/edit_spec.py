GAP=.85
CAPY=dict()
STORY=[('X',26,109,[("Bob only lets go. So what pushes this balloon?",["BOB ONLY LETS GO.","*WHAT PUSHES","THIS BALLOON?"])],None),
 ('P',18,160,[("With the end tied shut, Bob has to push. It creeps a bit, and stops.",["END TIED SHUT:","BOB HAS TO PUSH.","*IT CREEPS. IT STOPS."])],None),
 ('G',34,140,[("End open? It shoots right across the desk!",["END OPEN?","*IT SHOOTS ACROSS","THE DESK!"])],None),
 ('W',40,120,[("And Bob gets all the wind in his face.",["*BOB GETS","ALL THE WIND."])],None),
 ('L',84,100,[("Got it! Nice catch, Luna.",["GOT IT!","*NICE CATCH, LUNA."])],None)]
EXPL=[("So what happened? The stretched rubber squeezes the air. The air pushes on every wall. And all those pushes cancel.",["RUBBER SQUEEZES","THE AIR.","*PUSHES ON EVERY WALL","CANCEL."]),
 ("Open the end, and one push is missing. Nothing cancels the push on the front.",["OPEN THE END:","*ONE PUSH","IS MISSING."]),
 ("So the air goes one way, and the balloon goes the other. The air leaves at two hundred kilometers an hour!",["AIR GOES BACK.","BALLOON GOES FORWARD.","*200 KM/H AIR!"]),
 ("It never needs air outside to push on. That's why rockets work in empty space.",["NO AIR OUTSIDE","NEEDED.","*ROCKETS WORK","IN EMPTY SPACE."]),
 ("Try it. String, straw, tape, balloon. Then let go.",["TRY IT:","STRING, STRAW,","TAPE, BALLOON.","*LET GO!"])]
PAY=('G',60,126,"How long a string could yours cross?",["HOW LONG A STRING","*COULD YOURS CROSS?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[41,48,53,57],[43,50,55,62]]
FX=[('whoosh',0,(46-26)/30,dict(d=2.2,g=.75,f=700)),('rustle',1,(34-18)/30,dict(d=.7,g=.35)),('rustle',1,(58-18)/30,dict(d=1.6,g=.18)),('whoosh',2,(46-34)/30,dict(d=2.6,g=.75,f=700)),('pop',2,(117-34)/30,dict(f=170,g=.6)),('whoosh',3,(46-40)/30,dict(d=2.6,g=.7,f=620)),('whoosh',4,.05,dict(d=1.2,g=.5,f=700)),('pop',4,(117-84)/30,dict(f=170,g=.7)),('whoosh',5,.05,dict(d=1.8,g=.5,f=700))]
