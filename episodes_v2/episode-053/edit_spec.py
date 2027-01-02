GAP=.85
CAPY=dict()
STORY=[('X',16,150,[("Bob throws it as hard as he can. Why won't a flat sheet fly?",["BOB THROWS HARD.","*WHY WON'T A FLAT","SHEET FLY?"])],None),
 ('L',10,90,[("Luna takes the same paper, and folds it.",["SAME PAPER.","*BUT FOLDED."])],None),
 ('W',30,120,[("Duck, Bob!",["*DUCK, BOB!"])],None),
 ('F',34,147,[("It flies right over him. All the way across the desk!",["RIGHT OVER HIM!","*ALL THE WAY","ACROSS THE DESK."])],None)]
EXPL=[("So why did Bob's sheet flop? Its weight is in the middle. But the air pushes near the front edge.",["WEIGHT: IN THE MIDDLE.","*AIR PUSHES","NEAR THE FRONT."]),
 ("So the air tips it up. It stops, slides back, and drops.",["THE AIR TIPS IT UP.","*IT STOPS,","AND DROPS."]),
 ("Folding puts many layers in the nose. Now the weight sits in front.",["FOLDS PUT LAYERS","IN THE NOSE.","*WEIGHT IN FRONT."]),
 ("If the nose swings up, the air pushes the tail back in line. So it glides. Six meters along for every meter down.",["THE TAIL KEEPS IT","IN LINE.","*6 METERS ALONG,","1 METER DOWN."]),
 ("Try it. Throw a flat sheet, and a paper plane. Then add a paper clip to the nose.",["TRY IT:","FLAT SHEET VS PLANE.","*THEN ADD A","PAPER CLIP."])]
PAY=('W',44,130,"How far does yours fly?",["HOW FAR","*DOES YOURS FLY?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[43,50,55,59],[45,52,57,64]]
FX=[('whoosh',0,(33-16)/30,dict(d=.8,g=.5,f=700)),('rustle',0,(60-16)/30,dict(d=.7,g=.35)),('rustle',0,(82-16)/30,dict(d=.35,g=.35)),('whoosh',1,(35-10)/30,dict(d=.9,g=.5,f=700)),('whoosh',2,.2,dict(d=1.6,g=.55,f=650)),('whoosh',3,(44-34)/30,dict(d=1.8,g=.6,f=600)),('whoosh',4,.1,dict(d=1.4,g=.35,f=650))]
