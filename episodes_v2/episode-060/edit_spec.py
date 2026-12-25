STORY=[('A',1,116,[("What makes the blobs go round and round?",["WHAT MAKES","THE BLOBS GO","*ROUND AND ROUND?"])],None),
 ('C',20,138,[("Red water below, oil on top. And one fizzy tablet.",["RED WATER BELOW,","OIL ON TOP.","*ONE FIZZY TABLET."])],None),
 ('W',90,196,[("Blobs of water climb through the oil.",["BLOBS OF WATER","*CLIMB THROUGH","THE OIL."])],None),
 ('X',140,250,[("They touch the top, and turn back.",["THEY TOUCH THE TOP,","*AND TURN BACK."])],None),
 ('A',180,258,[("No motor, no heat.",["NO MOTOR.","*NO HEAT."])],None)]
EXPL=[("Here's why. Water is heavier than oil. So it lies below.",["HERE'S WHY.","WATER IS HEAVIER.","*IT LIES BELOW."]),
 ("The tablet makes gas. A gas bubble grabs a blob of water.",["THE TABLET","MAKES GAS.","*A BUBBLE GRABS","A BLOB."]),
 ("Together they are lighter than oil. Up they go, like a balloon with a basket.",["TOGETHER,","LIGHTER THAN OIL.","*UP THEY GO."]),
 ("At the top the bubble pops, and the gas flies away.",["AT THE TOP,","*THE BUBBLE POPS."]),
 ("Now the blob is just water again. Too heavy. Down it goes.",["JUST WATER AGAIN.","TOO HEAVY.","*DOWN IT GOES."]),
 ("Try it. Oil, a little colored water, and half a fizzy tablet.",["*TRY IT.","OIL, COLORED WATER,","*HALF A FIZZY","TABLET."])]
PAY=('W',150,256,"Which blob would you ride?",["WHICH BLOB","*WOULD YOU RIDE?"])
CHORDS=[[41,48,53,57],[45,52,57,60],[43,50,55,59],[41,48,53,60]]
FX=[('pop',i,t,dict(f=f,g=.16)) for i,L in((0,(.5,1.6,2.9)),(1,(.4,1.3,2.4,3.3)),(2,(.8,2.1,3.0)),(3,(.4,1.1,1.9,2.8))) for t,f in zip(L,(230,260,245,280))]
