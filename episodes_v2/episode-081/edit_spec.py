GAP=.85
CAPY=dict()
STORY=[('X',76,112,[("Nobody pushes this wire. So why does it spin?",["NOBODY PUSHES IT.","*WHY DOES","THE WIRE SPIN?"])],None),
 ('P',16,154,[("Bob balances a wire on a battery. He lets go. Nothing.",["A WIRE","ON A BATTERY.","*NOTHING."])],None),
 ('M',8,126,[("Luna puts a magnet under it. Now let go.",["PLUS A MAGNET.","*LET GO."])],None),
 ('C',118,70,[("It's a motor!",["*IT'S A MOTOR!"])],None),
 ('B',190,65,[("Just three parts.",["*JUST","THREE PARTS."])],None)]
EXPL=[("So why does it spin? The battery pushes electricity down the wire. And the wire hangs in the magnet's invisible field.",["ELECTRICITY RUNS","DOWN THE WIRE.","THE WIRE HANGS IN","*THE MAGNET'S FIELD."]),
 ("A wire with electricity in a magnetic field gets pushed. Not forward. Sideways!",["IT GETS PUSHED.","*SIDEWAYS!"]),
 ("Both arms get pushed around the same way. So the whole wire turns.",["BOTH ARMS,","SAME WAY AROUND.","*IT TURNS."]),
 ("Turn the magnet over, and it spins the other way.",["FLIP THE MAGNET:","*IT SPINS THE","OTHER WAY."]),
 ("Fans, electric cars, washing machines. That's the same push, many times over.",["FANS. CARS.","WASHING MACHINES.","*SAME PUSH."])]
PAY=('X',90,106,"What if you flip the battery and the magnet?",["FLIP THE BATTERY","*AND THE MAGNET?"])
CHORDS=[[43,50,55,59],[48,55,60,64],[45,52,57,60],[43,50,55,62]]
FX=[('pop',1,(36-16)/30,dict(f=220,g=.25)),('pop',2,(60-8)/30,dict(f=240,g=.3)),('whoosh',2,(66-8)/30,dict(d=2.0,g=.2,f=420)),('chime',3,.4,dict(f=523))]
