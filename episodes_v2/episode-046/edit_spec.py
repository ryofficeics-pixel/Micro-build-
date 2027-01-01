GAP=.85
CAPY=dict()
STORY=[('X',14,118,[("Luna hears church bells. But where are they?",["LUNA HEARS","CHURCH BELLS.","*BUT WHERE?"])],None),
 ('B',24,120,[("Bob only hears a tiny clink. Bells? What bells?",["BOB ONLY HEARS","A TINY CLINK.","*WHAT BELLS?"])],None),
 ('G',14,130,[("So they swap. The ends of the string go on his ears. Luna pokes the spoon.",["SO THEY SWAP.","*THE STRING GOES","ON HIS EARS."])],None),
 ('M',112,89,[("Whoa! Now Bob hears the bells!",["WHOA!","*NOW HE HEARS","THE BELLS!"])],None)]
EXPL=[("So where are the bells? It's the spoon! One poke, and it shakes for a long time.",["IT'S THE SPOON!","ONE POKE:","*IT KEEPS SHAKING."]),
 ("But it's thin. It slips through the air, and hardly pushes it. So you hear just a clink.",["BUT IT'S THIN.","IT HARDLY PUSHES AIR.","*JUST A CLINK."]),
 ("The string is different. It carries the shaking straight to your ears. Deep notes too.",["THE STRING CARRIES IT","STRAIGHT TO YOUR EARS.","*DEEP NOTES TOO."]),
 ("And it's fast. From the spoon to your ears in less than one thousandth of a second.",["SPOON TO EAR:","*UNDER 1/1000","OF A SECOND."]),
 ("Try it. Tie a spoon to a string, hold the ends on your ears, and tap it.",["TRY IT:","SPOON ON A STRING,","ENDS ON YOUR EARS.","*TAP IT."])]
PAY=('L',24,120,"What else could you ring?",["WHAT ELSE","*COULD YOU RING?"])
CHORDS=[[43,50,55,59],[48,52,55,60],[45,52,57,60],[41,48,53,57]]
FX=[x for s,t in((0,22/30),(0,98/30),(2,32/30),(2,108/30),(3,10/30),(4,12/30),(4,88/30)) for x in(('chime',s,t,dict(f=196,g=.75,d=2.8)),('chime',s,t+.01,dict(f=311,g=.45,d=2.4)),('chime',s,t+.02,dict(f=147,g=.5,d=3.)))]+[('chime',1,12/30,dict(f=620,g=.28,d=.5)),('chime',1,88/30,dict(f=620,g=.28,d=.5))]
