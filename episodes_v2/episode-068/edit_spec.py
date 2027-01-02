GAP=.85
CAPY=dict()
STORY=[('X',76,125,[("Nobody stirs. So why does her glass turn blue?",["NOBODY STIRS.","*WHY DOES HER GLASS","TURN BLUE?"])],None),
 ('A',34,120,[("Bob drips ink into cold water. It just sinks.",["BOB'S WATER: COLD.","*THE INK","JUST SINKS."])],None),
 ('L',50,130,[("Luna does the same. But look at hers go!",["LUNA DOES THE SAME.","*LOOK AT HERS GO!"])],None),
 ('H',8,92,[("So what's different? Ouch!",["SO WHAT'S","DIFFERENT?","*OUCH!"])],None),
 ('B',84,126,[("Her water is hot!",["*HER WATER IS HOT!"])],None)]
EXPL=[("So why does heat matter? Water looks still, but its molecules never stop. Hot ones move faster, and bump the ink around.",["MOLECULES NEVER STOP.","HOT ONES MOVE FASTER.","*THEY BUMP THE INK."]),
 ("And there's a bigger mover. At the top, hot water cools, gets heavier, and sinks.",["A BIGGER MOVER:","THE TOP COOLS,","GETS HEAVIER,","*AND SINKS."]),
 ("Warm water rises to take its place. Round and round. The glass stirs itself.",["WARM WATER RISES.","ROUND AND ROUND.","*IT STIRS ITSELF."]),
 ("Cold water has no such engine. So the ink goes down, and stays.",["COLD WATER HAS","NO ENGINE.","*THE INK SINKS","AND STAYS."]),
 ("Try it with a grown-up. One glass cold, one glass hot, and a drop of food coloring in each.",["*TRY IT.","ONE COLD, ONE HOT.","*A DROP OF","FOOD COLORING."])]
PAY=('X',80,120,"What if you use ice water?",["WHAT ABOUT","*ICE WATER?"])
CHORDS=[[48,55,60,64],[45,52,57,60],[41,48,53,57],[43,50,55,59]]
FX=[('splash',1,(44-34)/30,dict(g=.3)),('splash',1,(53-34)/30,dict(g=.25)),('splash',1,(62-34)/30,dict(g=.25)),('splash',2,(53-50)/30,dict(g=.25)),('splash',2,(62-50)/30,dict(g=.25)),('whoosh',3,(58-8)/30,dict(d=.35,g=.2,f=420)),('chime',2,2.2,dict(f=523)),('whoosh',4,.9,dict(d=.9,g=.14,f=300))]
