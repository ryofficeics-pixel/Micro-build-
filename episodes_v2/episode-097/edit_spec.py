GAP=.85
CAPY=dict()
STORY=[('X',150,110,[("Upside down. Why doesn't the water fall out?",["UPSIDE DOWN!","*WHY DOESN'T","IT FALL OUT?"])],None),
 ('B',22,108,[("Bob turns his bucket over slowly. Everything falls out.",["BOB GOES SLOWLY.","*EVERYTHING","FALLS OUT."])],None),
 ('S',20,136,[("Luna swings hers. A push. A bigger push. And over the top!",["LUNA SWINGS HERS.","A BIGGER PUSH...","*OVER THE TOP!"])],None),
 ('C',166,80,[("Look at the water. It stays in the cup!",["LOOK AT THE WATER.","*IT STAYS IN!"])],None),
 ('D',240,90,[("Not one drop. As long as she's fast enough.",["*NOT ONE DROP.","IF IT'S FAST ENOUGH."])],None)]
EXPL=[("So why does it stay in? Moving water wants to go straight on. But the cup turns, and its floor keeps pushing the water inward.",["WATER WANTS TO","GO STRAIGHT ON.","*THE CUP PUSHES","IT INWARD."]),
 ("At the top, gravity does pull the water down. And it really is falling!",["AT THE TOP","*THE WATER IS","FALLING!"]),
 ("But the cup curves down even faster than the water can fall. So it never gets out.",["THE CUP CURVES DOWN","*FASTER THAN","WATER CAN FALL."]),
 ("Too slow, and the water falls faster than the cup. Then you get wet.",["TOO SLOW?","*YOU GET WET."]),
 ("Try it outside. A bucket, a little water, a big fast circle. One turn in under two seconds.",["*TRY IT OUTSIDE.","A BUCKET, A BIG CIRCLE.","*ONE TURN IN UNDER","2 SECONDS."])]
PAY=('X',190,110,"Would you dare to swing it over your head?",["WOULD YOU DARE","*TO TRY IT?"])
CHORDS=[[48,55,60,64],[45,52,57,60],[43,50,55,59],[41,48,53,57]]
FX=[('whoosh',0,.2,dict(d=1.4,g=.2,f=420)),('whoosh',2,1.0,dict(d=1.,g=.13,f=360)),('whoosh',2,2.6,dict(d=1.2,g=.18,f=400)),('whoosh',3,.2,dict(d=1.6,g=.2,f=440)),('whoosh',4,.3,dict(d=1.6,g=.18,f=420)),('rustle',1,(62-22)/30,dict(g=.3))]
