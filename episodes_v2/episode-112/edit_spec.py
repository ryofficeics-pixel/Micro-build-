STORY=[('A',96,90,[("Which bottle is empty first?",["*WHICH BOTTLE","IS EMPTY FIRST?"])],None),
 ('W',1,103,[("Same water. The right one gets a swirl.",["SAME WATER.","*THE RIGHT ONE","GETS A SWIRL."])],None),
 ('C',108,95,[("Left: glug, glug, glug.",["LEFT:","*GLUG, GLUG,","GLUG."])],None),
 ('X',122,95,[("Right: a whirlpool, all the way down!",["RIGHT:","*A WHIRLPOOL!"])],None),
 ('A',202,120,[("The whirlpool wins, by far.",["*THE WHIRLPOOL WINS,","BY FAR."])],None)]
EXPL=[("Here's why. Water can only get out if air gets in to take its place.",["HERE'S WHY.","WATER OUT?","*AIR MUST COME IN."]),
 ("In the first bottle, both squeeze through the same small hole. So they take turns.",["ONE SMALL HOLE.","*THEY TAKE TURNS."]),
 ("Swirl the water, and it swings outward, against the wall.",["SWIRL IT:","*IT SWINGS OUT","TO THE WALL."]),
 ("That opens a tunnel, right down the middle.",["*A TUNNEL OPENS","IN THE MIDDLE."]),
 ("Now air goes up the middle, while water runs down around it. No more waiting!",["AIR UP THE MIDDLE.","WATER DOWN AROUND.","*NO WAITING!"]),
 ("Look for the same little whirlpool when you let the water out of your bathtub.",["LOOK FOR IT","*IN YOUR BATHTUB."])]
PAY=('X',142,85,"Can you beat it with a straw?",["CAN YOU BEAT IT","*WITH A STRAW?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[48,55,60,64],[41,48,53,57]]
FX=[('splash',0,.1,dict(g=.3)),('pop',1,89/30,dict(f=300,g=.35)),('splash',1,97/30,dict(g=.3)),('pop',2,.2,dict(f=170,g=.35)),('pop',2,.57,dict(f=180,g=.35)),('pop',2,.94,dict(f=165,g=.35)),('pop',2,1.3,dict(f=175,g=.35)),('pop',2,1.67,dict(f=170,g=.35)),('pop',2,2.04,dict(f=180,g=.35)),('whoosh',3,.2,dict(d=2.6,g=.2,f=380)),('splash',4,.2,dict(g=.2))]
