GAP=.85
CAPY=dict()
STORY=[('X',8,140,[("Too heavy! How can Bob empty this glass?",["TOO HEAVY!","HOW CAN BOB","*EMPTY THIS GLASS?"])],None),
 ('T',4,120,[("Luna has a tube full of water. She lets go of the end.",["A TUBE","FULL OF WATER.","*LET GO OF THE END."])],None),
 ('R',66,120,[("The water climbs up, and over the rim!",["IT CLIMBS UP,","*AND OVER THE RIM!"])],None),
 ('B',60,120,[("Bob can't believe it. Nobody is pumping!",["BOB CAN'T BELIEVE IT.","*NOBODY IS PUMPING!"])],None),
 ('Y',96,100,[("And it keeps on coming.",["AND IT KEEPS","*ON COMING."])],None)]
EXPL=[("So why does it climb? The long side holds more water, so it is heavier, and it falls.",["WHY DOES IT CLIMB?","THE LONG SIDE","IS HEAVIER.","*IT FALLS."]),
 ("That would leave a gap at the top. So the air pushes more water up, to fill it.",["A GAP AT THE TOP?","THE AIR PUSHES","*MORE WATER UP."]),
 ("It only stops when both levels match.",["IT STOPS WHEN","*THE LEVELS MATCH."]),
 ("Make the drop four times bigger, and it runs twice as fast.",["4 TIMES THE DROP:","*TWICE AS FAST."]),
 ("Try it in the sink. Fill a tube, cover one end, hang it low, and let go.",["TRY IT IN THE SINK:","FILL. COVER.","HANG IT LOW.","*LET GO."])]
PAY=('T',118,78,"Bob's glass empties itself!",["BOB'S GLASS","*EMPTIES ITSELF!"])
CHORDS=[[45,52,57,61],[43,50,55,59],[41,48,53,57],[48,55,60,64]]
FX=[('thud',0,1.9,dict(g=.16)),('pop',1,1.75,dict(g=.25))]
