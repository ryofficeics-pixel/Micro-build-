STORY=[('A',44,120,[("Why doesn't this balloon pop?",["WHY DOESN'T","THIS BALLOON","*POP?"])],None),
 ('W',1,64,[("Red has air. Blue has water.",["RED: AIR.","*BLUE: WATER."])],None),
 ('X',34,110,[("Down onto the candles. Bang. There goes the air one.",["ONTO THE CANDLES.","*BANG."])],None),
 ('C',110,150,[("And the water one? It just sits in the flame.",["THE WATER ONE?","*IT SITS","IN THE FLAME."])],None),
 ('A',160,110,[("It only got a bit sooty.",["*ONLY A BIT SOOTY."])],None)]
EXPL=[("Here's why. A stretched balloon is very thin. When rubber gets hot, it gets weak.",["HERE'S WHY.","THIN RUBBER.","*HOT RUBBER","IS WEAK."]),
 ("Air is bad at taking heat away. So the rubber heats up in a fifth of a second. Pop.",["AIR IS BAD AT","TAKING HEAT AWAY.","*POP."]),
 ("Water is very good at it. The heat goes straight through the rubber, into the water.",["WATER IS GOOD AT IT.","*THE HEAT GOES","INTO THE WATER."]),
 ("The warm water rises. Cool water takes its place. So the rubber stays below a hundred degrees.",["WARM WATER RISES,","COOL WATER COMES.","*THE RUBBER STAYS","BELOW 100°C."]),
 ("Same reason a pot doesn't burn while there's water in it. Many car engines are cooled that way, too.",["A POT WITH WATER","DOESN'T BURN.","*SAME REASON."]),
 ("Only try this with a grown-up. A bit of water in a balloon, over a sink, and one candle.",["*WITH A GROWN-UP:","WATER IN A BALLOON,","OVER A SINK,","ONE CANDLE."])]
PAY=('C',130,130,"What if the flame touches above the water?",["FLAME ABOVE","*THE WATER LINE?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[43,50,55,59],[48,55,60,64]]
FX=[('pop',0,(72-44)/30,dict(f=210,g=.8)),('thud',0,(72-44)/30,dict(g=.45)),('pop',2,(72-34)/30,dict(f=210,g=.9)),('thud',2,(72-34)/30,dict(g=.5))]
