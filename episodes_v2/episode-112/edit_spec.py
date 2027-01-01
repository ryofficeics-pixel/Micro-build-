GAP=.85
CAPY=dict()
STORY=[('X',98,92,[("Which bottle is empty first?",["*WHICH BOTTLE","IS EMPTY FIRST?"])],None),
 ('A',2,96,[("Same bottles, same water. But Luna gives hers a swirl.",["SAME BOTTLES.","*LUNA GIVES HERS","A SWIRL."])],None),
 ('B',84,92,[("Bob's goes: glug, glug, glug.",["BOB'S: GLUG,","*GLUG, GLUG."])],None),
 ('W',104,88,[("Luna's gets a whirlpool, all the way down!",["LUNA'S:","*A WHIRLPOOL!"])],None),
 ('D',192,94,[("Luna wins. And Bob is still glugging!",["*LUNA WINS!","BOB: STILL GLUGGING."])],None)]
EXPL=[("So why is Bob's so slow? Water can only get out if air gets in. And both have to squeeze through the same small hole. So they take turns.",["WATER OUT?","*AIR MUST COME IN.","ONE SMALL HOLE:","*THEY TAKE TURNS."]),
 ("Swirl the water, and it swings outward, against the wall. That opens a tunnel, right down the middle.",["SWIRL IT:","IT SWINGS OUT.","*A TUNNEL OPENS."]),
 ("Now air goes up the middle, while water runs down around it. Twice as fast, and no more waiting!",["AIR UP THE MIDDLE.","WATER DOWN AROUND.","*TWICE AS FAST!"]),
 ("Look for the same little whirlpool when you let the water out of your bathtub.",["LOOK FOR IT","*IN YOUR BATHTUB."]),
 ("Try it over the sink. Two full bottles, upside down. Swirl one of them, and race a friend.",["*TRY IT OVER THE SINK.","SWIRL ONE.","*RACE A FRIEND."])]
PAY=('X',112,85,"Can you beat it with a straw?",["CAN YOU BEAT IT","*WITH A STRAW?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[48,55,60,64],[41,48,53,57]]
FX=[('splash',0,.1,dict(g=.22)),('pop',1,(73-2)/30,dict(f=300,g=.25)),('splash',1,(80-2)/30,dict(g=.25)),('pop',2,.2,dict(f=170,g=.32)),('pop',2,.57,dict(f=180,g=.32)),('pop',2,.94,dict(f=165,g=.32)),('pop',2,1.3,dict(f=175,g=.32)),('pop',2,1.67,dict(f=168,g=.3)),('pop',2,2.04,dict(f=178,g=.3)),('splash',3,.3,dict(g=.2)),('pop',4,.9,dict(f=170,g=.25)),('pop',4,1.64,dict(f=178,g=.25))]
