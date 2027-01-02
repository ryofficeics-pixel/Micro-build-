GAP=.85
CAPY=dict()
STORY=[('X',84,90,[("Can string hold up a road?",["CAN STRING","*HOLD UP A ROAD?"])],None),
 ('A',24,110,[("A thin road, and a truck. Oh no. Stuck!",["A THIN ROAD.","A TRUCK.","*STUCK!"])],None),
 ('H',20,110,[("Now the road hangs on two cables. Bob and Luna hold the ends.",["TWO CABLES.","BOB AND LUNA","*HOLD THE ENDS."])],None),
 ('C',104,80,[("And the truck rolls right across!",["*THE TRUCK ROLLS","RIGHT ACROSS!"])],None),
 ('W',172,125,[("But then Bob waves. Oh, Bob!",["BUT THEN","BOB WAVES...","*OH, BOB!"])],None)]
EXPL=[("So how does it work? A thin road bends easily. But a string is very hard to tear.",["EASY TO BEND.","*HARD TO TEAR."]),
 ("So every bit of the road hangs on its own little string. They pull on the cable, and the cable pulls on the towers.",["EVERY BIT HANGS.","THE STRINGS PULL","THE CABLE,","*THE CABLE PULLS","THE TOWERS."]),
 ("And the ends? They must be tied to the ground. Let go of one, and it all falls down!",["THE ENDS ARE TIED","TO THE GROUND.","*LET GO?","IT ALL FALLS!"]),
 ("The longest bridges in the world work like this. One of them leaps two kilometers!",["THE LONGEST BRIDGES:","*2 KILOMETERS","IN ONE LEAP!"]),
 ("Try it! Two chairs, two strings, and a strip of paper.",["*TRY IT!","TWO CHAIRS,","TWO STRINGS,","*A STRIP OF PAPER."])]
PAY=('H',60,100,"Would you walk across?",["*WOULD YOU","WALK ACROSS?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('hum',0,.1,dict(f=120,d=2.6,g=.25)),('hum',1,(38-24)/30,dict(f=110,d=1.8,g=.28)),('hum',2,.2,dict(f=120,d=3.,g=.25)),('hum',3,.1,dict(f=120,d=2.2,g=.25)),('whoosh',4,(206-172)/30,dict(d=.4,g=.22,f=340)),('thud',4,(218-172)/30,dict(g=.5)),('rustle',4,(219-172)/30,dict(d=.5,g=.25))]
