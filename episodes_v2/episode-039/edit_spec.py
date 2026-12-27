STORY=[('A',1,110,[("Where did the coin go?",["WHERE DID","*THE COIN GO?"])],None),
 ('X',1,130,[("Closer. It sits under the glass. Now pour.",["CLOSER.","IT'S UNDER","THE GLASS.","*NOW POUR."])],None),
 ('W',1,90,[("Gone. Nobody took it.",["GONE.","*NOBODY TOOK IT."])],None),
 ('C',1,104,[("Look from above. There it is!",["LOOK FROM ABOVE.","*THERE IT IS!"])],None),
 ('Z',1,90,[("It never moved.",["*IT NEVER MOVED."])],None)]
EXPL=[("Here's why. You see the coin when its light reaches your eye.",["HERE'S WHY.","YOU SEE THE COIN","*WHEN ITS LIGHT","REACHES YOU."]),
 ("Empty glass. The light goes out through the side. Easy.",["EMPTY GLASS.","THE LIGHT GOES","*OUT THE SIDE."]),
 ("With water, the light bends upward as it goes in.",["WITH WATER,","THE LIGHT","*BENDS UPWARD."]),
 ("Now it hits the side too steeply. The wall acts like a mirror, and sends it up.",["TOO STEEP","FOR THE WALL.","*IT ACTS LIKE","A MIRROR."]),
 ("So no light comes out the side. Only from the top.",["NO LIGHT COMES","OUT THE SIDE.","*ONLY FROM","THE TOP."]),
 ("Try it. Keep the coin dry, under the glass, and look from the side.",["*TRY IT.","KEEP THE COIN DRY,","UNDER THE GLASS.","*LOOK FROM","THE SIDE."])]
PAY=('A',1,110,"Can you make it come back?",["CAN YOU MAKE IT","*COME BACK?"])
CHORDS=[[45,52,57,60],[43,50,55,59],[41,48,53,57],[48,55,60,64]]
FX=[('splash','A1',.1,dict(g=.2)),('rustle','A1',.1,dict(d=2.4,g=.28)),('splash','A0',.1,dict(g=.22)),('rustle','A0',.1,dict(d=2.2,g=.3)),('splash','X0',.05,dict(g=.25)),('rustle','X0',.05,dict(d=3.2,g=.35)),('pop',3,1.5,{})]
