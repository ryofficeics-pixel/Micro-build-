GAP=.85
CAPY=dict()
STORY=[('X',70,95,[("Can a falling weight throw a ball?",["CAN A FALLING WEIGHT","*THROW A BALL?"])],None),
 ('A',46,115,[("Two blocks on the short arm. Luna pulls the pin. Plop!",["TWO BLOCKS.","PULL THE PIN...","*PLOP!"])],None),
 ('W',24,75,[("So they add just one more.",["SO THEY ADD","*ONE MORE."])],None),
 ('B',84,85,[("And it flies all the way to Bob!",["*IT FLIES ALL THE WAY","TO BOB!"])],None),
 ('C',140,108,[("Right into the bucket! Good catch.",["*RIGHT INTO","THE BUCKET!"])],None)]
EXPL=[("So how does it throw so far? The weight falls only a little way, but with a lot of force.",["A SHORT FALL,","*A LOT OF FORCE."]),
 ("The long arm turns that into speed. Its far end moves almost four times as fast.",["THE LONG ARM:","*4 TIMES FASTER."]),
 ("And the sling is one more arm. It whips around, and lets go at just the right moment.",["THE SLING IS","*ONE MORE ARM.","IT LETS GO","*AT THE RIGHT MOMENT."]),
 ("The big ones threw stones of a hundred kilos, over two hundred meters!",["THE BIG ONES:","*100 KG, 200 METERS!"]),
 ("Try it! Put a ruler over a pencil, a paper ball on the long end, and tap the short end.",["*TRY IT!","RULER OVER A PENCIL.","PAPER BALL.","*TAP THE SHORT END!"])]
PAY=('A',70,100,"How far could yours throw?",["HOW FAR","*COULD YOURS THROW?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('whoosh',0,4/30,dict(d=.9,g=.28,f=340)),('thud',0,(162-70)/30,dict(g=.35)),('pop',1,(60-46)/30,dict(f=320,g=.3)),('thud',1,(153-46)/30,dict(g=.45)),('pop',2,(60-24)/30,dict(f=320,g=.35)),('whoosh',3,8/30,dict(d=.8,g=.28,f=340)),('thud',4,(168-140)/30,dict(g=.5)),('thud',4,(184-140)/30,dict(g=.25))]
