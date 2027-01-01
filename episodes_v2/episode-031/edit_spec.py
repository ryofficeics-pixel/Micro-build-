GAP=.85
CAPY=dict()
STORY=[('X',16,120,[("Why won't this marble stay on top?",["WHY WON'T","THIS MARBLE","*STAY ON TOP?"])],None),
 ('U',8,120,[("Bob tries again and again. It always rolls off!",["AGAIN AND AGAIN:","*IT ROLLS OFF!"])],None),
 ('L',6,110,[("Luna has an idea. Flip the hill over!",["LUNA'S IDEA:","*FLIP THE HILL!"])],None),
 ('V',20,160,[("Now Bob lets go, and it runs away again. But look, it comes back!",["BOB LETS GO.","IT RUNS AWAY...","*AND COMES BACK!"])],None),
 ('C',60,110,[("Push it left. Push it right.",["PUSH IT LEFT.","PUSH IT RIGHT."])],None),
 ('P',8,120,[("It always finds the middle, all by itself.",["IT FINDS THE MIDDLE","*ALL BY ITSELF."])],None)]
EXPL=[("So what changed? On a hill, every way is down. One tiny nudge, and gravity pulls the marble further away.",["ON A HILL:","EVERY WAY IS DOWN.","*GRAVITY PULLS IT AWAY."]),
 ("In a valley, every way is up. So gravity always pulls it back.",["IN A VALLEY:","EVERY WAY IS UP.","*GRAVITY PULLS IT BACK."]),
 ("How tiny is a nudge? Just one millimetre off the top, and it's gone in under a second.",["ONE MILLIMETRE","OFF THE TOP:","*GONE IN 1 SECOND."]),
 ("That's why a hanging lamp stays still, but a pencil on its tip falls over.",["A HANGING LAMP STAYS.","*A PENCIL ON ITS TIP FALLS."]),
 ("Try it with a marble and a bowl. Then turn the bowl over.",["TRY IT:","MARBLE AND BOWL.","*THEN FLIP THE BOWL."])]
PAY=('W',60,90,"Hill, or valley? Now you know.",["HILL OR VALLEY?","*NOW YOU KNOW."])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('rustle',0,1.1,dict(d=1.6,g=.14)),('whoosh',2,2.2,dict(g=.2)),('rustle',3,.4,dict(d=3.4,g=.12)),('chime',5,2.0,dict(f=520,g=.2))]
