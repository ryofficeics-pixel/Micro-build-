STORY=[('X',262,88,[("Can you hear without air?",["CAN YOU HEAR","*WITHOUT AIR?"])],None),
 ('W',1,122,[("A little bell rings, inside a jar of glass.",["A LITTLE BELL RINGS,","*INSIDE A GLASS JAR."])],None),
 ('A',122,126,[("Now pump the air out. The bell gets quiet...",["PUMP THE AIR OUT.","*THE BELL GETS QUIET..."])],None),
 ('X',240,123,[("The hammer still hits. But no sound at all!",["THE HAMMER STILL HITS.","*BUT NO SOUND AT ALL!"])],None),
 ('C',356,122,[("Let the air back in, and there it is again!",["LET THE AIR BACK IN,","*AND THERE IT IS AGAIN!"])],None)]
EXPL=[("Here's why. A bell shakes the air next to it.",["HERE'S WHY.","A BELL SHAKES","*THE AIR NEXT TO IT."]),
 ("That air bumps the air beside it, and so on.",["THAT AIR BUMPS","*THE AIR BESIDE IT."]),
 ("The push runs along, all the way to your ear.",["THE PUSH RUNS ALONG","*TO YOUR EAR."]),
 ("Take the air away, and there's nothing left to bump.",["TAKE THE AIR AWAY:","*NOTHING LEFT TO BUMP."]),
 ("Light needs no air. That's why you still see the bell.",["LIGHT NEEDS NO AIR:","*YOU STILL SEE THE BELL."]),
 ("So space is silent. Even the biggest bang.",["SO SPACE IS SILENT.","*EVEN THE BIGGEST BANG."])]
PAY=('A',482,116,"How would you call a friend on the moon?",["HOW WOULD YOU CALL","*A FRIEND ON THE MOON?"])
CHORDS=[[41,48,53,57],[43,50,55,59],[45,52,57,60],[48,55,60,64]]
P=16; T0=8           # the hammer hits at T0+16k
def air(f):
    s=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a)))); return 1-s(140,226,f)+s(378,424,f)
def ring(i,a,n):
    return [('chime',i,(h-a)/30,dict(f=440,g=round(.26*air(h)**1.3,3))) for h in range(T0,700,P) if a<=h<a+n and air(h)>.12]
FX=ring(1,1,118)+ring(2,122,106)+ring(4,356,112)+ring(5,482,96)+[('whoosh',2,24/30,dict(d=.7,g=.22)),('whoosh',2,54/30,dict(d=.7,g=.22)),('whoosh',4,22/30,dict(d=1.2,g=.35))]
