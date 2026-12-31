GAP=.85      # calmer explainer: a real pause between two ideas
CAPY=dict(X=210,A=210)      # captions at the top where Bob stands low in the picture
STORY=[('X',28,120,[("Why can't Bob fill this bottle?",["WHY CAN'T BOB","*FILL THIS BOTTLE?"])],None),
 ('N',20,120,[("The water hits the rim, and sprays everywhere.",["IT HITS THE RIM","*AND SPRAYS!"])],None),
 ('F',26,100,[("Poor Bob. He's soaked!",["POOR BOB.","*HE'S SOAKED!"])],None),
 ('L',6,124,[("Luna has an idea. Lower the bottle!",["LUNA'S IDEA:","*LOWER THE BOTTLE!"])],None),
 ('A',34,110,[("So Bob lets out the rope, step by step.",["BOB LETS OUT","THE ROPE,","*STEP BY STEP."])],None),
 ('D',84,101,[("Look! The spray gets smaller, and then it stops.",["THE SPRAY SHRINKS","*AND STOPS!"])],None),
 ('C',8,142,[("Same tap. Same bottle. And now, every drop goes in!",["SAME TAP.","SAME BOTTLE.","*EVERY DROP GOES IN!"])],None)]
EXPL=[("So what changed? Near the tap, the water is slow. And slow water is wide.",["WHAT CHANGED?","NEAR THE TAP:","*SLOW AND WIDE."]),
 ("But falling things speed up. Water does, too.",["FALLING THINGS","*SPEED UP."]),
 ("The same amount goes past every second. So the faster it falls, the thinner it gets.",["SAME AMOUNT","EVERY SECOND:","*FASTER = THINNER."]),
 ("Eight centimetres down, it's almost four times faster, and only half as wide.",["8 CM DOWN:","4 TIMES FASTER,","*HALF AS WIDE."]),
 ("Try it at your tap. Hold a narrow bottle close, then slowly lower it.",["TRY IT:","START CLOSE,","*THEN LOWER IT."])]
PAY=('P',20,125,"Would you have guessed that?",["WOULD YOU","*HAVE GUESSED?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('rustle',0,0,dict(d=3.6,g=.16)),('splash',0,.55,dict(g=.3)),('rustle',1,0,dict(d=3.8,g=.18)),('rustle',2,0,dict(d=3.2,g=.10)),('rustle',3,0,dict(d=3.8,g=.10)),('step',4,.3,dict(g=.3)),('step',4,1.1,dict(g=.3)),('step',4,1.9,dict(g=.3)),('rustle',4,0,dict(d=3.6,g=.12)),('rustle',5,0,dict(d=2.0,g=.14)),('rustle',6,0,dict(d=4.0,g=.08)),('chime',6,2.4,dict(f=520,g=.2))]
