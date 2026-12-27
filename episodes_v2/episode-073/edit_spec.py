ON,OFF,OUT_=__import__('json').load(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'times.json')))
STORY=[('A',46,130,[("Can metal bend all by itself?",["CAN METAL BEND","*ALL BY ITSELF?"])],None),
 ('X',16,134,[("Two metals, stuck back to back. Brass below, steel on top.",["TWO METALS,","BACK TO BACK.","*BRASS BELOW,","STEEL ON TOP."])],None),
 ('C',ON-76,133,[("It gets hot. It curls up. And, click. Light!",["IT GETS HOT.","IT CURLS UP.","*CLICK. LIGHT!"])],None),
 ('W',OUT_-10,130,[("Flame out. It cools, straightens, and switches off.",["FLAME OUT.","IT COOLS,","*AND SWITCHES OFF."])],None),
 ('A',236,90,[("Nobody touched it.",["*NOBODY","TOUCHED IT."])],None)]
EXPL=[("Here's why. Heat makes atoms wiggle more, so they need more room.",["HERE'S WHY.","HOT ATOMS WIGGLE.","*THEY NEED","MORE ROOM."]),
 ("So hot metal grows. Just a tiny bit.",["*HOT METAL GROWS.","A TINY BIT."]),
 ("But not all metals grow the same. Brass grows a lot more than this special steel.",["NOT ALL THE SAME.","*BRASS GROWS","MUCH MORE."]),
 ("Glue them together, and brass can't slide past. The only way out is to bend.",["STUCK TOGETHER,","BRASS CAN'T SLIDE.","*IT HAS TO BEND."]),
 ("Bend enough, and it touches a contact. That's a switch that feels heat.",["IT TOUCHES","A CONTACT.","*A SWITCH THAT","FEELS HEAT."]),
 ("Look around your home. Many irons, kettles and old thermostats have one inside.",["IRONS, KETTLES,","OLD THERMOSTATS:","*THERE'S ONE INSIDE."])]
PAY=('X',116,130,"Which way would it bend in a freezer?",["WHICH WAY WOULD","IT BEND","*IN A FREEZER?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[48,55,60,64],[43,50,55,62]]
FX=[('pop',2,76/30,dict(f=320,g=.5)),('pop',3,(OFF-OUT_+10)/30,dict(f=280,g=.4))]
