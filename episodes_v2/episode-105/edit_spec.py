GAP=.85
CAPY=dict()
STORY=[('X',66,104,[("The car stops. Why doesn't the rider?",["THE CAR STOPS.","*WHY DOESN'T","THE RIDER?"])],None),
 ('N',8,120,[("Luna's doll wears a belt. Bob's doesn't. Ready? Go!",["LUNA'S DOLL: BELT.","*BOB'S DOLL: NO BELT.","READY? GO!"])],None),
 ('F',100,75,[("Bump! And off goes Bob's doll.",["BUMP!","*OFF IT GOES."])],None),
 ('B',24,86,[("Again. Now a belt for both.",["AGAIN.","*A BELT FOR BOTH."])],None),
 ('C',80,86,[("Same speed, same bump. Everyone stays!",["SAME SPEED.","SAME BUMP.","*EVERYONE STAYS!"])],None)]
EXPL=[("So why did the doll fly off? Things that move keep on moving, until something stops them. The block stops the car. But it never touches the rider.",["MOVING THINGS","*KEEP MOVING.","THE BLOCK STOPS","THE CAR.","*NOT THE RIDER."]),
 ("So the rider goes on, just as fast as before.",["THE RIDER GOES ON,","*JUST AS FAST."]),
 ("A belt ties the rider to the car. So they stop together.",["A BELT TIES YOU","TO THE CAR.","*STOP TOGETHER."]),
 ("It stretches a little, too. That makes the stop softer.",["IT STRETCHES A BIT.","*A SOFTER STOP."]),
 ("Try it. Put a boiled egg on a toy car. Roll it into a book. Then again, with a rubber band for a belt.",["*TRY IT.","A BOILED EGG","ON A TOY CAR.","THEN ADD","*A RUBBER BAND BELT."])]
PAY=('X',76,90,"Who's always buckled up in your car?",["WHO'S ALWAYS","*BUCKLED UP?"])
CHORDS=[[45,52,57,60],[43,50,55,59],[41,48,53,57],[48,55,60,64]]
FX=[('hum',0,.0,dict(f=110,d=.8,g=.25)),('thud',0,(93-66)/30,dict(g=.45)),('hum',1,1.5,dict(f=110,d=1.3,g=.25)),('thud',1,(93-8)/30,dict(g=.45)),('thud',2,(111-100)/30,dict(g=.3)),('hum',3,.9,dict(f=110,d=1.3,g=.25)),('thud',3,(93-24)/30,dict(g=.4)),('thud',4,(93-80)/30,dict(g=.4))]
