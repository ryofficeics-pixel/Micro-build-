STORY=[('A',100,216,[("Can salt lift an egg?",["CAN SALT","*LIFT AN EGG?"])],None),
 ('C',1,110,[("Two eggs in fresh water. Both lie on the bottom.",["TWO EGGS,","FRESH WATER.","*BOTH SINK."])],None),
 ('W',24,144,[("Left, more fresh water. Right, very salty water.",["LEFT: FRESH WATER.","*RIGHT: VERY","SALTY WATER."])],None),
 ('X',118,250,[("Look. The right egg lets go of the floor.",["LOOK.","*THE RIGHT EGG","LETS GO."])],None),
 ('A',180,258,[("The left one stays.",["*THE LEFT ONE STAYS."])],None)]
EXPL=[("Here's why. Take one egg, and the same space of water. The egg is a bit heavier.",["HERE'S WHY.","SAME SPACE:","EGG VS WATER.","*THE EGG IS HEAVIER."]),
 ("So fresh water can't quite hold it up. The egg sinks.",["FRESH WATER","CAN'T HOLD IT.","*IT SINKS."]),
 ("Salt slips in between the water. The same space now weighs more.",["SALT SLIPS IN.","*SAME SPACE,","MORE WEIGHT."]),
 ("Salty water is now heavier than the egg. So the egg gets pushed up.",["NOW THE WATER","IS HEAVIER.","*THE EGG GOES UP."]),
 ("The Dead Sea is so salty that people float with no effort.",["THE DEAD SEA","IS SO SALTY,","*PEOPLE JUST FLOAT."]),
 ("Try it. One glass, one egg, and about six spoons of salt. Stir, and wait.",["*TRY IT.","GLASS, EGG,","6 SPOONS OF SALT.","*STIR, AND WAIT."])]
PAY=('X',130,250,"Would a potato float too?",["WOULD A POTATO","*FLOAT TOO?"])
CHORDS=[[41,48,53,57],[43,50,55,59],[45,52,57,60],[41,48,53,60]]
FX=[('splash',2,(38-24)/30,dict(g=.4)),('splash',2,(66-24)/30,dict(g=.25)),('splash',0,.1,dict(g=.25))]
