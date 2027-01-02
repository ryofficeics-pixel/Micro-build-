STORY=[('A',28,140,[("Can something float when you drop it?",["CAN SOMETHING FLOAT","*WHEN YOU DROP IT?"])],None),
 ('W',1,126,[("A spring, and a ball. Let go of both at once.",["A SPRING.","A BALL.","*LET GO OF BOTH."])],None),
 ('X',36,150,[("The ball falls. The spring's bottom just waits.",["THE BALL FALLS.","THE SPRING'S BOTTOM","*JUST WAITS."])],None),
 ('C',40,128,[("Only the top is falling.",["*ONLY THE TOP","IS FALLING."])],None),
 ('A',60,155,[("Twenty times slower.",["*20 TIMES SLOWER."])],None)]
EXPL=[("Here's why. Two forces hold the bottom still. Gravity down, the spring up.",["HERE'S WHY.","GRAVITY DOWN,","SPRING UP.","*A PERFECT TIE."]),
 ("Let go, and the top drops at once. But the bottom is still stretched.",["LET GO.","THE TOP DROPS.","*THE BOTTOM IS","STILL STRETCHED."]),
 ("So its pull up has not changed. And the bottom stays.",["SAME PULL UP,","SAME PULL DOWN.","*SO IT STAYS."]),
 ("The news travels down the spring as a wave.",["THE NEWS TRAVELS","*AS A WAVE."]),
 ("And gravity isn't cheated. The middle of the spring falls just like a ball.",["GRAVITY ISN'T","CHEATED.","*THE MIDDLE FALLS","LIKE A BALL."]),
 ("Try it. Hang a spring toy, film it in slow motion, and let go.",["*TRY IT.","HANG A SPRING TOY.","FILM IT IN SLO-MO.","*LET GO."])]
PAY=('X',60,140,"Did you see it wait?",["DID YOU","*SEE IT WAIT?"])
CHORDS=[[41,48,53,57],[43,50,55,59],[45,52,57,60],[41,48,53,60]]
FX=[('pop',i,(46-s)/30,dict(f=240,g=.5)) for i,s in((0,28),(1,1),(2,36),(3,40))]+[('thud',2,(94-36)/30,dict(g=.5)),('thud',1,(94-1)/30,dict(g=.45)),('thud',0,(94-28)/30,dict(g=.4)),('thud',2,(137-36)/30,dict(g=.5)),('thud',4,(137-60)/30,dict(g=.5)),('thud',5,(94-60)/30,dict(g=.4)),('thud',5,(137-60)/30,dict(g=.4))]
