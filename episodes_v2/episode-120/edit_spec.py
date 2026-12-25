STORY=[('A',2,100,[("Can one marble light up a lamp?",["CAN ONE MARBLE","*LIGHT UP A LAMP?"])],None),
 ('W',16,75,[("Let it go. Down it rolls, faster and faster!",["LET IT GO!","*FASTER AND FASTER."])],None),
 ('C',74,75,[("Dominoes! A steel ball! A seesaw!",["DOMINOES!","A STEEL BALL!","*A SEESAW!"])],None),
 ('X',100,110,[("The brake lifts. A weight sinks and turns the wheel. Light!",["THE BRAKE LIFTS.","A WEIGHT SINKS.","*LIGHT!"])],None),
 ('A',180,95,[("One little marble started all of it.",["ONE LITTLE MARBLE","*STARTED IT ALL."])],None)]
EXPL=[("Here's why. Things held up high have energy stored in them.",["HERE'S WHY.","UP HIGH =","*STORED ENERGY."]),
 ("Let go, and it turns into motion. That's the marble, rolling.",["LET GO:","*IT TURNS","INTO MOTION."]),
 ("Each domino was standing up, with its own little store. One small push sets it free.",["EACH DOMINO","HAS ITS OWN STORE.","*ONE PUSH FREES IT."]),
 ("The seesaw only opens the brake. The weight does the real work.",["THE BALL OPENS","THE BRAKE.","*THE WEIGHT WORKS."]),
 ("The generator turns motion into electricity, and the lamp turns that into light.",["MOTION","BECOMES CURRENT,","*CURRENT","BECOMES LIGHT."]),
 ("Energy changes its shape, again and again. But it's never lost.",["ENERGY CHANGES.","*IT IS NEVER LOST."])]
PAY=('X',190,100,"What would you build to start it all again?",["WHAT WOULD YOU BUILD","*TO START IT","ALL AGAIN?"])
CHORDS=[[48,55,60,64],[45,52,57,60],[41,48,53,57],[43,50,55,59],[48,55,60,64]]
FX=[('whoosh',0,.8,dict(d=1.6,g=.12,f=300)),('whoosh',1,.2,dict(d=.8,g=.14,f=320)),('step',1,31/30,dict(g=.4)),('step',1,54/30,dict(g=.4)),('rustle',2,.15,dict(g=.3)),('step',2,.25,dict(g=.4)),('step',2,.55,dict(g=.4)),('step',2,.85,dict(g=.4)),('pop',2,35/30,dict(f=260,g=.35)),('thud',2,42/30,dict(g=.35)),('hum',3,.5,dict(f=140,d=3.0,g=.35)),('chime',3,1.0,dict(g=.3)),('chime',4,.4,dict(g=.25))]
