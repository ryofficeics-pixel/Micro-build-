GAP=.85
CAPY=dict()
STORY=[('X',96,120,[("This balloon is in the fire. Why doesn't it pop?",["IN THE FIRE!","*WHY DOESN'T","IT POP?"])],None),
 ('A',6,134,[("Bob's balloon is full of air. Bang!",["BOB'S BALLOON: AIR.","*BANG!"])],None),
 ('W',4,130,[("Luna's has water in it. Cover your ears, Bob.",["LUNA'S: WATER.","*COVER YOUR EARS!"])],None),
 ('C',110,100,[("But nothing happens.",["*NOTHING HAPPENS."])],None),
 ('B',112,138,[("It only got a bit sooty.",["*ONLY A BIT SOOTY."])],None)]
EXPL=[("So why did Bob's pop? A stretched balloon is very thin. When rubber gets hot, it gets weak.",["THIN RUBBER.","*HOT RUBBER","IS WEAK."]),
 ("Air is bad at taking heat away. So the rubber heats up in a fifth of a second. Pop.",["AIR IS BAD AT","TAKING HEAT AWAY.","*POP."]),
 ("Water is very good at it. The heat goes straight through the rubber, into the water.",["WATER IS GOOD AT IT.","*THE HEAT GOES","INTO THE WATER."]),
 ("The warm water rises. Cool water takes its place. So the rubber stays below a hundred degrees.",["WARM WATER RISES,","COOL WATER COMES.","*THE RUBBER STAYS","BELOW 100°C."]),
 ("Only try this with a grown-up. A bit of water in a balloon, over a sink, and one candle.",["*WITH A GROWN-UP:","WATER IN A BALLOON,","OVER A SINK,","ONE CANDLE."])]
PAY=('X',110,120,"What if the flame touches above the water?",["FLAME ABOVE","*THE WATER LINE?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[43,50,55,59],[48,55,60,64]]
FX=[('pop',1,(47-6)/30,dict(f=210,g=.9)),('thud',1,(47-6)/30,dict(g=.5)),('rustle',2,.7,dict(d=.5,g=.15))]
