GAP=.85
CAPY=dict()
STORY=[('X',8,140,[("Hey! Where did Bob's gold coin go?",["WHERE DID","BOB'S GOLD COIN","*GO?"])],None),
 ('P',4,83,[("It was right here, under the glass.",["IT WAS HERE,","*UNDER THE GLASS."])],None),
 ('Z',44,110,[("Then came the water. And it was gone.",["THEN CAME WATER.","*AND IT WAS GONE."])],None),
 ('Q',14,140,[("Luna took it! No, says Luna. Look from above.",["LUNA TOOK IT!","NO...","*LOOK FROM ABOVE."])],None),
 ('U',24,100,[("There it is! It never moved.",["THERE IT IS!","*IT NEVER MOVED."])],None)]
EXPL=[("So what happened? You see a coin when its light reaches your eye. Through an empty glass, that's easy.",["WHAT HAPPENED?","YOU SEE A COIN WHEN","*ITS LIGHT REACHES YOU."]),
 ("But water bends the light upward.",["WATER BENDS","*THE LIGHT UPWARD."]),
 ("Now it only grazes the wall. So the wall acts like a mirror, and sends it up, past your eyes.",["IT ONLY GRAZES","THE WALL.","*THE WALL ACTS","LIKE A MIRROR."]),
 ("Water does that to all light that hits beyond forty-nine degrees.",["BEYOND 49 DEGREES:","*A PERFECT MIRROR."]),
 ("Try it. Put a dry coin under a glass, pour in water, and look from the side.",["TRY IT:","DRY COIN, GLASS ON TOP.","ADD WATER.","*LOOK FROM THE SIDE."])]
PAY=('B',71,95,"Nobody stole it. The water hid it!",["NOBODY STOLE IT.","*THE WATER HID IT!"])
CHORDS=[[45,52,57,60],[43,50,55,59],[41,48,53,57],[48,55,60,64]]
FX=[('splash',1,1.0,dict(g=.2)),('rustle',1,1.1,dict(d=1.2,g=.26)),('rustle',2,.05,dict(d=1.6,g=.28)),('pop',4,.5,{})]
