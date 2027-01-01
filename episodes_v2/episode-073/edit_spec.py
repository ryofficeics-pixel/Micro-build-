GAP=.85
CAPY=dict()
STORY=[('X',76,120,[("Nobody touches this metal. So why does it bend?",["NOBODY TOUCHES IT.","*SO WHY DOES","THE METAL BEND?"])],None),
 ('H',16,126,[("Bob can bend it by hand. But it springs right back.",["BOB CAN BEND IT.","*IT SPRINGS","RIGHT BACK."])],None),
 ('L',6,100,[("So Luna lights a candle under it.",["*LUNA LIGHTS","A CANDLE."])],None),
 ('C',88,100,[("It curls up. And, click!",["IT CURLS UP.","*CLICK!"])],None),
 ('B',142,143,[("Bob didn't touch it!",["*BOB DIDN'T","TOUCH IT!"])],None)]
EXPL=[("So why does it bend? Heat makes atoms wiggle more. They need more room. So hot metal grows, a tiny bit.",["HOT ATOMS WIGGLE.","THEY NEED ROOM.","*HOT METAL GROWS."]),
 ("But this strip is two metals. And brass grows a lot more than the steel on top.",["TWO METALS.","*BRASS GROWS","MUCH MORE."]),
 ("They're stuck together, so brass can't slide past. The only way out is to bend.",["STUCK TOGETHER,","BRASS CAN'T SLIDE.","*IT HAS TO BEND."]),
 ("Bend enough, and it touches a contact. That's a switch that feels heat.",["IT TOUCHES","A CONTACT.","*A SWITCH THAT","FEELS HEAT."]),
 ("Look around your home. Many irons, kettles and old thermostats have one inside.",["IRONS, KETTLES,","OLD THERMOSTATS:","*THERE'S ONE INSIDE."])]
PAY=('X',90,120,"Which way would it bend in a freezer?",["WHICH WAY WOULD","IT BEND","*IN A FREEZER?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[48,55,60,64],[43,50,55,62]]
FX=[('pop',0,(123-76)/30,dict(f=320,g=.45)),('pop',1,(40-16)/30,dict(f=320,g=.4)),('hum',1,(83-16)/30,dict(f=147,d=1.0,g=.3)),('whoosh',2,(22-6)/30,dict(d=.5,g=.14,f=300)),('pop',3,(123-88)/30,dict(f=320,g=.5))]
