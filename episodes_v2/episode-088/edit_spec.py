STORY=[('A',221,110,[("Which of these gears spins faster?",["WHICH GEAR","*SPINS FASTER?"])],None),
 ('W',20,155,[("Big gear, forty teeth. Small gear, ten. And turn!",["BIG: 40 TEETH.","SMALL: 10.","*AND TURN!"])],None),
 ('X',171,96,[("The teeth lock together. One for one.",["TEETH LOCK.","*ONE FOR ONE."])],None),
 ('C',261,140,[("Count the red balls. One turn of the big one, four of the small one.",["COUNT THE BALLS.","1 BIG TURN =","*4 SMALL TURNS."])],None),
 ('A',311,90,[("And they always turn opposite ways.",["*OPPOSITE WAYS,","ALWAYS."])],None)]
EXPL=[("Here's why. Every tooth pushes exactly one tooth.",["HERE'S WHY.","*ONE TOOTH PUSHES","ONE TOOTH."]),
 ("Ten teeth go by, and the small gear is all the way round.",["10 TEETH GO BY:","*SMALL GEAR IS","ALL THE WAY ROUND."]),
 ("The big one has only made a quarter turn. Forty divided by ten is four.",["BIG GEAR:","A QUARTER TURN.","*40 / 10 = 4"]),
 ("But speed isn't free. The small one turns four times as fast, with a quarter of the turning force.",["4 TIMES AS FAST,","*A QUARTER OF THE","TURNING FORCE."]),
 ("Swap them, and it's slow but strong. Four times the turning force.",["SWAP THEM:","*SLOW BUT STRONG."]),
 ("That's what your bike does. A big gear in back for hills. A small one for speed.",["YOUR BIKE:","BIG IN BACK: HILLS.","*SMALL: SPEED."])]
PAY=('X',221,120,"What if you put a third gear between them?",["WHAT ABOUT","*A GEAR BETWEEN?"])
CHORDS=[[48,55,60,64],[43,50,55,59],[45,52,57,60],[41,48,53,57]]
FX=[('hum',1,.9+101/30,dict(f=140,d=1.0,g=.45)),('hum',2,.1,dict(f=140,d=2.6,g=.5)),('hum',3,.1,dict(f=140,d=3.8,g=.4))]
