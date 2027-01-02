GAP=.85
CAPY=dict()
STORY=[('X',78,92,[("Two holes. Which one squirts farther?",["TWO HOLES.","*WHICH SQUIRTS FARTHER?"])],None),
 ('A',8,96,[("Bob picks the top one. Luna picks the bottom one.",["BOB: THE TOP ONE.","*LUNA: THE BOTTOM ONE."])],None),
 ('C',92,92,[("The bottom one goes much farther.",["*THE BOTTOM ONE","GOES FARTHER!"])],None),
 ('D',166,86,[("And Bob's gives up!",["*BOB'S GIVES UP!"])],None),
 ('L',206,94,[("Look who got the water.",["LOOK WHO GOT","*THE WATER."])],None)]
EXPL=[("So why does the bottom one win? Water is heavy. The deeper you go, the more water presses down from above.",["WATER IS HEAVY.","*DEEPER DOWN:","MORE PRESSURE."]),
 ("So the lower hole gets the harder push, and its water shoots out faster.",["LOWER HOLE:","*A HARDER PUSH."]),
 ("Here it was four times as deep. That makes it twice as fast.",["4 TIMES AS DEEP","*= 2 TIMES AS FAST."]),
 ("That's why towns put their water up in a tower. The height does the pushing.",["WATER TOWERS:","*THE HEIGHT","DOES THE PUSHING."]),
 ("Try it over the sink. Poke two holes in a plastic bottle, one high, one low. Fill it up, and watch.",["*TRY IT OVER THE SINK.","A BOTTLE, 2 HOLES.","*FILL IT. WATCH."])]
PAY=('X',86,90,"What if you screw the cap on tight?",["WHAT IF YOU","*SCREW THE CAP ON?"])
CHORDS=[[45,52,57,60],[48,55,60,64],[43,50,55,59],[41,48,53,57]]
FX=[('pop',0,(84-78)/30,dict(f=300,g=.3)),('splash',0,(96-78)/30,dict(g=.25)),('splash',2,.1,dict(g=.25)),('splash',2,1.5,dict(g=.22)),('splash',3,.2,dict(g=.18)),('splash',4,.3,dict(g=.18))]
