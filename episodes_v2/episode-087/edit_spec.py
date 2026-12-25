STORY=[('A',120,110,[("How can thin steel split thick wood?",["HOW CAN THIN STEEL","*SPLIT THICK WOOD?"])],None),
 ('W',22,90,[("A wedge on firewood. Now drop a weight on it.",["A WEDGE","ON FIREWOOD.","*DROP A WEIGHT."])],None),
 ('X',84,56,[("Look. A crack!",["*LOOK. A CRACK!"])],None),
 ('C',134,130,[("One more. And it falls in two!",["ONE MORE...","*IT FALLS IN TWO!"])],None),
 ('X',150,120,[("The steel never cut the wood. It pushed it apart.",["IT NEVER CUT IT.","*IT PUSHED IT","APART."])],None)]
EXPL=[("Here's why. A wedge is two ramps, back to back.",["HERE'S WHY.","A WEDGE IS","*TWO RAMPS."]),
 ("You hit it downward. But its sides push outward.",["YOU HIT IT DOWN.","*IT PUSHES","SIDEWAYS."]),
 ("This one sinks seven millimeters to open the wood by just one.",["SINKS 7 MM,","*OPENS 1 MM."]),
 ("Less distance means more force. Without friction, the push grows sevenfold.",["LESS DISTANCE,","MORE FORCE.","*UP TO 7 TIMES."]),
 ("And the crack runs ahead of the steel. The two halves act like levers.",["THE CRACK","RUNS AHEAD.","*HALVES ACT LIKE","LEVERS."]),
 ("Along its fibers, wood comes apart easily. Across them, you'd need a saw.",["ALONG THE FIBERS:","EASY.","*ACROSS: GET A SAW."])]
PAY=('W',150,120,"What other wedges are in your kitchen?",["WHAT WEDGES ARE","*IN YOUR KITCHEN?"])
CHORDS=[[41,48,53,57],[43,50,55,59],[45,52,57,60],[48,55,60,64]]
T_=(50,100,150)
FX=[('thud',i,(t-s)/30,dict(g=.9)) for i,(s,n) in enumerate(((120,60),(22,85),(84,50),(134,110))) for t in T_ if 0<=t-s<n]+[('thud',i,(178-s)/30,dict(g=.5)) for i,s in((0,120),(3,134),(4,150))]
FX=[x for x in FX if x[2]>=0]
