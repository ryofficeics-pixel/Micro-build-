GAP=.85
CAPY=dict()
STORY=[('X',56,90,[("What makes a whip crack?",["WHAT MAKES","*A WHIP CRACK?"])],None),
 ('B',36,120,[("Bob swings it nice and slowly. It just flops!",["BOB SWINGS","NICE AND SLOWLY.","*IT JUST FLOPS!"])],None),
 ('L',48,110,[("Luna throws fast, and stops. A loop runs down the whip!",["LUNA THROWS FAST,","*AND STOPS!","A LOOP RUNS","*DOWN THE WHIP."])],None),
 ('C',110,70,[("Crack! The tip is faster than sound.",["*CRACK!","THE TIP IS FASTER","*THAN SOUND."])],None),
 ('R',126,115,[("Oh! Sorry, Bob!",["*SORRY, BOB!"])],None)]
EXPL=[("So why is it so loud? Her hand gives the whip one big push. The push runs down it in a loop.",["*ONE BIG PUSH","RUNS DOWN THE WHIP","*IN A LOOP."]),
 ("But the whip gets thinner and thinner. Less and less leather has to carry the same push.",["THINNER, LIGHTER...","*SAME PUSH."]),
 ("So it must go faster, and faster, and faster. At the tip, it beats sound: 340 meters every second!",["FASTER...","*AND FASTER!","FASTER THAN SOUND:","*340 METERS","*EVERY SECOND!"]),
 ("The air can't get out of the way in time. It piles up, and bang! A tiny sonic boom.",["THE AIR PILES UP...","*BANG!","*A TINY SONIC BOOM."]),
 ("Try it with a long rope on the floor. Flick it, and watch the loop run!",["*TRY IT!","A LONG ROPE","ON THE FLOOR.","*WATCH THE LOOP RUN!"])]
PAY=('X',130,90,"Have you ever heard a real one?",["HAVE YOU EVER","*HEARD A REAL ONE?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('whoosh',0,.3,dict(d=1.7,g=.26,f=320)),('pop',0,(128-56)/30,dict(f=300,g=.5)),('whoosh',1,.4,dict(d=1.8,g=.2,f=240)),('rustle',1,(112-36)/30,dict(d=.6,g=.22)),('whoosh',2,.4,dict(d=2.0,g=.28,f=320)),('pop',2,(128-48)/30,dict(f=300,g=.5)),('pop',3,(128-110)/30,dict(f=300,g=.6)),('thud',3,(128-110)/30,dict(g=.5)),('pop',4,2/30,dict(f=300,g=.3))]
