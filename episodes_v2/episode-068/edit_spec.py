STORY=[('A',30,120,[("Which glass mixes itself?",["WHICH GLASS","*MIXES ITSELF?"])],None),
 ('W',20,168,[("Blue mat, cold water. Red mat, hot. Same three drops of ink.",["BLUE MAT: COLD.","RED MAT: HOT.","*SAME INK."])],None),
 ('C',60,133,[("In the cold, the ink just sinks. And sits there.",["COLD:","THE INK SINKS.","*AND SITS THERE."])],None),
 ('X',90,140,[("In the hot, nobody stirs. But look at it go.",["HOT:","NOBODY STIRS.","*LOOK AT IT GO."])],None),
 ('A',180,100,[("Hot wins. No spoon.",["HOT WINS.","*NO SPOON."])],None)]
EXPL=[("Here's why. Water looks still. But its molecules never stop moving.",["HERE'S WHY.","WATER LOOKS STILL.","*ITS MOLECULES","NEVER STOP."]),
 ("Hot means they move faster. So they bump the ink around more.",["HOT MEANS FASTER.","*THEY BUMP","THE INK MORE."]),
 ("And there's a bigger mover. At the top, hot water cools, gets heavier, and sinks.",["A BIGGER MOVER:","THE TOP COOLS,","GETS HEAVIER,","*AND SINKS."]),
 ("Warm water rises to take its place. Round and round. The glass stirs itself.",["WARM WATER RISES.","ROUND AND ROUND.","*IT STIRS ITSELF."]),
 ("Cold water has no such engine. The ink is a bit heavier, so it goes down and stays.",["COLD WATER HAS","NO ENGINE.","*THE INK SINKS","AND STAYS."]),
 ("Try it with a grown-up. One glass cold, one glass hot, and a drop of food coloring in each.",["*TRY IT.","ONE COLD, ONE HOT.","*A DROP OF","FOOD COLORING."])]
PAY=('X',150,130,"What if you use ice water?",["WHAT ABOUT","*ICE WATER?"])
CHORDS=[[48,55,60,64],[45,52,57,60],[41,48,53,57],[43,50,55,59]]
FX=[('splash',0,(44-30)/30,dict(g=.3)),('splash',0,(53-30)/30,dict(g=.25)),('splash',0,(62-30)/30,dict(g=.25)),('splash',1,(44-20)/30,dict(g=.3)),('splash',1,(53-20)/30,dict(g=.25)),('splash',1,(62-20)/30,dict(g=.25))]
CAPY=dict(C=905,X=905)      # above the glass: at the usual height the words would cover their faces
