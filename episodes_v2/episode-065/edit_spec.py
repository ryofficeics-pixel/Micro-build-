GAP=.85
CAPY=dict()
STORY=[('X',40,120,[("No hook, no knot. How can this string lift ice?",["NO HOOK. NO KNOT.","*HOW CAN A STRING","LIFT ICE?"])],None),
 ('A',16,134,[("Bob tried it first. His string came up alone.",["BOB'S FIRST TRY:","*THE STRING","CAME UP ALONE."])],None),
 ('S',20,120,[("Luna throws salt on the ice. Now wait one minute.",["LUNA THROWS SALT.","*WAIT ONE MINUTE."])],None),
 ('C',30,110,[("Pull! It's stuck to the string!",["PULL!","*IT'S STUCK","TO THE STRING!"])],None),
 ('B',84,120,[("Bob caught an ice cube!",["*BOB CAUGHT","AN ICE CUBE!"])],None)]
EXPL=[("So why does it stick? Water freezes at zero degrees. Salty water has to be much colder.",["WATER FREEZES","AT ZERO.","*SALTY WATER:","MUCH COLDER."]),
 ("So where the salt lands, the ice melts. The string sinks into a little puddle.",["SALT LANDS.","ICE MELTS.","*THE STRING SINKS IN."]),
 ("Then the salt spreads out and gets weak. The puddle freezes again, around the string.",["THE SALT GETS WEAK.","*THE PUDDLE","FREEZES AGAIN."]),
 ("Salt melts ice on winter roads too. But below minus twenty one, even salt gives up.",["SAME ON ICY ROADS.","*BELOW -21°C,","EVEN SALT GIVES UP."]),
 ("Try it. Lay a wet string on an ice cube. Add a pinch of salt, and count to sixty.",["TRY IT:","WET STRING, ICE CUBE,","PINCH OF SALT.","*COUNT TO 60."])]
PAY=('X',112,120,"Would sugar work too?",["WOULD SUGAR","*WORK TOO?"])
CHORDS=[[43,50,55,59],[48,55,60,64],[45,52,57,60],[43,50,55,62]]
FX=[('splash',0,(86-40)/30,dict(g=.4)),('whoosh',1,.5,dict(d=1.1,g=.12,f=300)),('whoosh',2,(50-20)/30,dict(d=.5,g=.2,f=420)),('rustle',2,(63-20)/30,dict(d=.7,g=.35)),('splash',3,(86-30)/30,dict(g=.45)),('chime',4,.3,dict(f=523))]
