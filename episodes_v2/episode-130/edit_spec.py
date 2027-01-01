GAP=.85
CAPY=dict()
STORY=[('X',100,70,[("Would you dare to stand here?",["WOULD YOU DARE","*TO STAND HERE?"])],None),
 ('A',20,98,[("Thirty pounds of steel, right at Bob's nose. He lets go!",["30 POUNDS OF STEEL,","RIGHT AT HIS NOSE.","*HE LETS GO!"])],None),
 ('B',112,80,[("It comes back. No, no, no!",["IT COMES BACK.","*NO, NO, NO!"])],None),
 ('L',28,98,[("Now Luna. She just lets go, and she doesn't move.",["NOW LUNA.","JUST LET GO.","*DON'T MOVE."])],None),
 ('C',122,70,[("It stops just before her nose!",["IT STOPS","*JUST BEFORE","HER NOSE!"])],None),
 ('D',168,80,[("How did she know?",["*HOW DID","SHE KNOW?"])],None)]
EXPL=[("So how did she know? Height is stored energy. Going down, it turns into speed. Going up, it turns back into height.",["HEIGHT","IS ENERGY.","DOWN: SPEED.","*UP: HEIGHT AGAIN."]),
 ("So the ball can come back as high as it started. But never higher!",["BACK TO THE START.","*NEVER HIGHER!"]),
 ("And the air steals a little on every swing. So it always stops a bit short.",["AIR STEALS A LITTLE.","*IT STOPS SHORT."]),
 ("One rule: only let go. A push adds energy, and then it comes back higher. Ouch!",["ONLY LET GO!","A PUSH","ADDS ENERGY.","*OUCH!"]),
 ("Try it with a rolled-up sock on a string. And don't lean forward!",["*TRY IT!","A SOCK","ON A STRING.","*DON'T LEAN FORWARD!"])]
PAY=('D',190,61,"Could you stand still?",["COULD YOU","*STAND STILL?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('whoosh',0,.1,dict(d=1.0,g=.24,f=330)),('whoosh',1,(50-20)/30,dict(d=1.1,g=.22,f=330)),('whoosh',2,.1,dict(d=.9,g=.24,f=330)),('whoosh',3,(54-28)/30,dict(d=1.1,g=.22,f=330)),('whoosh',4,.0+.05,dict(d=.8,g=.18,f=320)),('chime',4,(154-122)/30,dict(f=523,g=.2))]
