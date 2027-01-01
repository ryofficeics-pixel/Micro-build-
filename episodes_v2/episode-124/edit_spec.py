GAP=.85
CAPY=dict()
STORY=[('X',112,95,[("Can you balance a broom with your eyes closed?",["CAN YOU BALANCE","A BROOM","*WITH EYES CLOSED?"])],None),
 ('A',20,80,[("Bob tries the middle. Nope!",["BOB TRIES","THE MIDDLE.","*NOPE!"])],None),
 ('B',84,85,[("The brush is heavy. So where does it balance?",["THE BRUSH","IS HEAVY.","*SO WHERE?"])],None),
 ('L',36,110,[("Luna closes her eyes, and just slides her hands together.",["EYES CLOSED.","*SLIDE THE HANDS","TOGETHER."])],None),
 ('C',132,90,[("One slides, then the other. In turns!",["ONE SLIDES.","THEN THE OTHER.","*IN TURNS!"])],None),
 ('D',196,95,[("And there it is: the perfect spot!",["AND THERE IT IS:","*THE PERFECT SPOT!"])],None)]
EXPL=[("So why does it work? The hand closer to the balance point carries more.",["CLOSER IN:","*MORE WEIGHT."]),
 ("And more weight means more rubbing. That hand sticks.",["MORE WEIGHT,","MORE RUBBING.","*IT STICKS!"]),
 ("The other hand carries less, so it slides in. But now it is closer, and it carries more. They swap!",["LESS WEIGHT:","IT SLIDES IN.","NOW IT'S CLOSER.","*THEY SWAP!"]),
 ("A hand twice as far away carries only half as much. So they can only meet at the balance point.",["TWICE AS FAR,","*HALF THE WEIGHT.","THEY MEET","AT BALANCE."]),
 ("Try it with a broom on two fingers. Go slowly, and it can't fall!",["*TRY IT!","A BROOM,","TWO FINGERS.","*GO SLOWLY."])]
PAY=('D',238,52,"Now cut it right there. Which piece is heavier?",["CUT IT THERE.","*WHICH PIECE","IS HEAVIER?"])
CHORDS=[[43,50,55,59],[48,55,60,64],[45,52,57,60],[43,50,55,62]]
FX=[('rustle',0,.1,dict(d=2.4,g=.2)),('whoosh',1,(56-20)/30,dict(d=.6,g=.2,f=340)),('thud',1,(76-20)/30,dict(g=.4)),('rustle',3,(80-36)/30,dict(d=2.,g=.2)),('rustle',4,.1,dict(d=2.,g=.24)),('chime',5,(246-196)/30,dict(f=523,g=.22))]
