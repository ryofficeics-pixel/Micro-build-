GAP=.85
CAPY=dict()
STORY=[('X',48,98,[("One dropped, one thrown. Which lands first?",["ONE DROPPED.","ONE THROWN.","*WHICH LANDS FIRST?"])],None),
 ('G',14,90,[("Luna drops, Bob throws. Both land together.",["LUNA DROPS.","BOB THROWS.","*SAME TIME!"])],None),
 ('F',98,52,[("Bob says: I'll throw harder!",["*I'LL THROW HARDER!"])],None),
 ('H',20,112,[("Twice as hard. Farther, yes. But still the same time!",["TWICE AS HARD.","FARTHER, YES.","*SAME TIME!"])],None),
 ('D',92,98,[("He just can't make it stay up longer.",["IT WON'T STAY UP","*ANY LONGER."])],None)]
EXPL=[("So why do they land together? Gravity pulls both balls down in the same way. The throw only goes sideways. It doesn't hold the ball up.",["GRAVITY PULLS BOTH","THE SAME.","THE THROW","IS SIDEWAYS.","*IT WON'T","HOLD IT UP."]),
 ("So at every moment, both balls are at the same height.",["AT EVERY MOMENT","*SAME HEIGHT."]),
 ("Throw harder, and the curve only gets longer.",["THROW HARDER:","*A LONGER CURVE."]),
 ("Throw really fast, five miles every second, and the ground curves away below. Now it's in orbit!",["5 MILES A SECOND?","THE GROUND","CURVES AWAY.","*IT'S IN ORBIT!"]),
 ("Try it. Two coins at the edge of a table. Flick one, nudge the other off. Listen: just one click!",["*TRY IT.","TWO COINS.","FLICK ONE,","NUDGE ONE.","*JUST ONE CLICK!"])]
PAY=('X',58,100,"Would it still work on the Moon?",["WOULD IT WORK","*ON THE MOON?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[41,48,53,57],[48,55,60,64]]
FX=[('whoosh',0,(58-48)/30,dict(d=.8,g=.2,f=440)),('thud',0,(93-48)/30,dict(g=.4)),('whoosh',1,(48-14)/30,dict(d=.8,g=.14,f=380)),('thud',1,(85-14)/30,dict(g=.4)),('whoosh',3,(58-20)/30,dict(d=.8,g=.22,f=460)),('thud',3,(93-20)/30,dict(g=.4)),('thud',5,(93-58)/30,dict(g=.3))]
