GAP=.85
CAPY=dict()
STORY=[('X',70,100,[("Can a battery turn a nail into a magnet?",["CAN A BATTERY TURN","A NAIL INTO","*A MAGNET?"])],None),
 ('N',8,142,[("Bob's nail has wire wrapped around it. He dips it in. Nothing sticks.",["BOB'S NAIL.","WRAPPED IN WIRE.","*NOTHING STICKS."])],None),
 ('C',22,80,[("Then Luna switches on the battery.",["LUNA SWITCHES ON","*THE BATTERY."])],None),
 ('S',74,116,[("Look at that. They stick! Even to each other.",["THEY STICK!","*EVEN TO","EACH OTHER."])],None),
 ('D',190,110,[("Switch off. And they all let go.",["SWITCH OFF.","*THEY ALL LET GO."])],None)]
EXPL=[("So why does it work? Electricity running through a wire makes a little magnetism. Every loop adds more.",["ELECTRICITY MAKES","MAGNETISM.","*EVERY LOOP","ADDS MORE."]),
 ("And the nail is iron, full of tiny magnets. The coil lines them up. Now the pull is hundreds of times stronger.",["IRON IS FULL OF","TINY MAGNETS.","THE COIL","LINES THEM UP.","*MUCH STRONGER."]),
 ("Switch off, and most of them fall out of line again. The pull is gone.",["SWITCH OFF:","OUT OF LINE.","*THE PULL IS GONE."]),
 ("That's how a scrapyard crane picks up a whole car. And then drops it.",["SCRAPYARD CRANES","*LIFT WHOLE CARS","THIS WAY."]),
 ("Try it with a grown-up. Wind wire around a nail, touch it to a battery, and pick up paper clips.",["*TRY IT.","WIRE AROUND","A NAIL.","*PICK UP","PAPER CLIPS."])]
PAY=('X',80,110,"What if you add twice the loops?",["WHAT IF YOU ADD","*TWICE THE LOOPS?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[48,55,60,64],[43,50,55,62]]
FX=[('rustle',1,(26-8)/30,dict(d=.5,g=.25)),('pop',2,(44-22)/30,dict(f=240,g=.45)),('rustle',2,(46-22)/30,dict(d=.4,g=.25)),('pop',4,(206-190)/30,dict(f=220,g=.4)),('rustle',4,(212-190)/30,dict(d=.7,g=.4)),('chime',3,.5,dict(f=523))]
