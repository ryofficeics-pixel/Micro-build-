GAP=.85
CAPY=dict()
STORY=[('X',62,90,[("Can something roll uphill, all by itself?",["CAN SOMETHING","*ROLL UPHILL?"])],None),
 ('A',30,115,[("Bob pushes a roller up the rails. And back it comes!",["BOB PUSHES IT UP.","*AND BACK","IT COMES!"])],None),
 ('B',22,110,[("Now a double cone. He just lets go.",["A DOUBLE CONE.","*HE JUST","LETS GO."])],None),
 ('C',66,95,[("It rolls up! Nobody is pushing.",["*IT ROLLS UP!","NOBODY PUSHES."])],None),
 ('D',132,85,[("Right up to Luna. How?",["RIGHT UP TO LUNA.","*HOW?"])],None)]
EXPL=[("So why does it go up? The rails rise, but they also spread apart.",["THE RAILS RISE.","*AND THEY","SPREAD APART."]),
 ("Close together, they hold the cone near its fat middle, so it sits high. Far apart, they hold its thin ends, and it sinks down between them.",["CLOSE TOGETHER:","IT SITS HIGH.","FAR APART:","*IT SINKS!"]),
 ("The rails climb thirty-six millimeters. But the middle of the cone goes down, by eleven.",["RAILS: 36 MM UP.","*CONE: 11 MM DOWN!"]),
 ("So it isn't rolling uphill at all. Things roll where their middle can get lower.",["NOT UPHILL AT ALL!","*THE MIDDLE","GOES LOWER."]),
 ("Try it! Two funnels taped together, on two broomsticks.",["*TRY IT!","TWO FUNNELS,","TWO STICKS."])]
PAY=('B',60,90,"What if the rails didn't spread apart?",["WHAT IF THE RAILS","*DIDN'T SPREAD?"])
CHORDS=[[48,55,60,64],[45,52,57,60],[41,48,53,57],[43,50,55,59]]
FX=[('hum',0,.1,dict(f=120,d=2.6,g=.28)),('rustle',1,(46-30)/30,dict(d=.5,g=.2)),('hum',1,(58-30)/30,dict(f=130,d=2.4,g=.25)),('thud',1,(132-30)/30,dict(g=.2)),('hum',2,(60-22)/30,dict(f=120,d=2.0,g=.25)),('hum',3,.1,dict(f=120,d=2.6,g=.3)),('thud',4,(150-132)/30,dict(g=.25)),('chime',4,(160-132)/30,dict(f=523,g=.18))]
