STORY=[('A',40,100,[("Slow ball in. Why does a fast one come out?",["SLOW BALL IN.","*WHY FAST OUT?"])],None),
 ('W',1,140,[("One magnet. Two steel balls behind it. And one more, rolling in slowly.",["ONE MAGNET.","TWO BALLS BEHIND IT.","*ONE ROLLS IN."])],None),
 ('X',50,110,[("Clack! The last ball shoots off. This is ten times slower.",["CLACK!","THE LAST BALL SHOOTS OFF.","*10X SLOWER"])],None),
 ('C',190,150,[("Now three magnets in a row. Watch how high the plate swings.",["THREE IN A ROW.","*WATCH THE PLATE."])],None),
 ('A',196,120,[("Faster every time. No battery. No spring.",["FASTER EVERY TIME.","NO BATTERY.","*NO SPRING."])],None)]
EXPL=[("Here's why. The magnet pulls the ball in. Right at the end, very hard.",["HERE'S WHY.","THE MAGNET PULLS.","*HARDEST AT THE END."]),
 ("So the ball hits fast. And the push runs straight through to the last ball.",["IT HITS FAST.","*THE PUSH RUNS THROUGH."]),
 ("But that one is far from the magnet. There, the pull is weak. So it gets away.",["THE LAST ONE IS FAR AWAY.","WEAK PULL.","*IT ESCAPES."]),
 ("A deep fall in, a small climb out. What's left over is speed.",["DEEP FALL IN.","SMALL CLIMB OUT.","*THE REST IS SPEED."]),
 ("Free energy? No. Now the ball is stuck. To shoot again, you have to pull it off.",["FREE ENERGY? NO.","THE BALL IS STUCK.","*YOU PULL IT OFF."]),
 ("And that costs you more than you ever got out.",["*THAT COSTS MORE","THAN YOU GOT."])]
PAY=('C',196,130,"What would ten magnets do?",["WHAT WOULD","*TEN MAGNETS DO?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('pop',0,35/30,dict(g=.45)),('chime',0,50/30,dict(f=523,g=.25)),('pop',1,74/30,dict(g=.45)),('chime',1,89/30,dict(f=523,g=.25)),('pop',2,25/30,dict(g=.5)),('chime',2,40/30,dict(f=523,g=.28)),('pop',3,29/30,dict(g=.5)),('chime',3,43/30,dict(f=523,g=.3)),('pop',4,23/30,dict(g=.45)),('chime',4,37/30,dict(f=523,g=.25))]
