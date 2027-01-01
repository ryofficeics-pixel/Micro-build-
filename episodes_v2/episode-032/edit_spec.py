GAP=.85
CAPY=dict()
STORY=[('X',6,120,[("Who swings faster, Bob or Luna?",["WHO SWINGS FASTER:","*BOB OR LUNA?"])],None),
 ('B',8,120,[("Bob is heavier, so he's sure he'll win.",["BOB IS HEAVIER.","*HE'S SURE HE'LL WIN!"])],None),
 ('R',4,170,[("They start together. And look! They stay together, swing after swing.",["THEY START TOGETHER...","*AND STAY TOGETHER!"])],None),
 ('F',40,100,[("It's a tie! Bob can't believe it.",["IT'S A TIE!","*BOB CAN'T BELIEVE IT."])],None),
 ('T',4,120,[("So Luna tries a much shorter rope.",["LUNA'S TRICK:","*A SHORTER ROPE."])],None),
 ('L',60,110,[("Wow! Now she's twice as fast!",["WOW!","*TWICE AS FAST!"])],None)]
EXPL=[("So why was it a tie? Bob is heavier, so gravity pulls him harder.",["WHY A TIE?","HEAVY BOB:","*GRAVITY PULLS HARDER."]),
 ("But a heavy body is also harder to get moving. The two cancel out.",["BUT HEAVY IS ALSO","HARDER TO MOVE.","*THEY CANCEL OUT."]),
 ("So only the rope counts. A long rope means a long, slow path.",["ONLY THE ROPE COUNTS.","*LONG ROPE = SLOW."]),
 ("Make the rope four times shorter, and every swing takes half the time.",["4 TIMES SHORTER:","*HALF THE TIME."]),
 ("Try it. Hang your keys on a string, and swing them. Then make the string short.",["TRY IT:","KEYS ON A STRING.","*THEN MAKE IT SHORT."])]
PAY=('T',135,90,"Heavy or light? The rope decides!",["HEAVY OR LIGHT?","*THE ROPE DECIDES!"])
CHORDS=[[43,50,55,59],[48,55,60,64],[45,52,57,60],[41,48,53,57]]
FX=[('whoosh',0,.9,dict(g=.10)),('whoosh',2,1.2,dict(g=.10)),('whoosh',4,1.0,dict(g=.12)),('chime',5,1.2,dict(f=520,g=.2))]
