GAP=.85
CAPY=dict()
STORY=[('X',116,104,[("How can thin steel split thick wood?",["HOW CAN THIN STEEL","*SPLIT THICK WOOD?"])],None),
 ('H',16,134,[("Bob hits the log with a hammer. The log doesn't care.",["BOB HITS THE LOG.","*IT DOESN'T CARE."])],None),
 ('W',10,80,[("Now a steel wedge. Hit that.",["A STEEL WEDGE.","*HIT THAT."])],None),
 ('C',84,62,[("Look. A crack!",["*LOOK. A CRACK!"])],None),
 ('D',132,153,[("One more. And it falls in two!",["ONE MORE...","*IT FALLS IN TWO!"])],None)]
EXPL=[("So why does a wedge work? It's two ramps, back to back. You hit it down. But its sides push outward.",["A WEDGE IS","TWO RAMPS.","YOU HIT IT DOWN.","*IT PUSHES","SIDEWAYS."]),
 ("It sinks seven millimeters to open the wood by one. Less distance means more force. Up to seven times more.",["SINKS 7 MM,","OPENS 1 MM.","LESS DISTANCE:","*UP TO 7 TIMES","THE FORCE."]),
 ("And the crack runs ahead of the steel. The two halves act like levers.",["THE CRACK","RUNS AHEAD.","*HALVES ACT LIKE","LEVERS."]),
 ("Along its fibers, wood comes apart easily. Across them, you'd need a saw.",["ALONG THE FIBERS:","EASY.","*ACROSS: GET A SAW."]),
 ("Try it. Bite an apple, and feel it crack before your teeth get through. Your front teeth are wedges.",["*TRY IT.","BITE AN APPLE.","*YOUR FRONT TEETH","ARE WEDGES."])]
PAY=('X',124,104,"What other wedges are in your kitchen?",["WHAT WEDGES ARE","*IN YOUR KITCHEN?"])
CHORDS=[[41,48,53,57],[43,50,55,59],[45,52,57,60],[48,55,60,64]]
FX=[('thud',0,(152-116)/30,dict(g=.8)),('thud',1,(46-16)/30,dict(g=.7)),('thud',1,(96-16)/30,dict(g=.7)),('thud',2,(48-10)/30,dict(g=.8)),('thud',3,(100-84)/30,dict(g=.8)),('thud',4,(152-132)/30,dict(g=.9)),('thud',4,(174-132)/30,dict(g=.4)),('chime',4,2.6,dict(f=523)),('thud',5,(152-124)/30,dict(g=.6))]
