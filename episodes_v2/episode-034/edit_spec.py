GAP=.85
CAPY=dict()
STORY=[('X',8,120,[("One egg is raw. But which one?",["ONE EGG IS RAW.","*BUT WHICH ONE?"])],None),
 ('S',14,110,[("Luna has a test. Give both the same push.",["LUNA'S TEST:","*THE SAME PUSH."])],None),
 ('E',34,120,[("The left one spins. The right one just drags along.",["LEFT ONE SPINS.","*RIGHT ONE DRAGS."])],None),
 ('T',8,105,[("Now stop them both. And let go.",["STOP THEM BOTH...","*AND LET GO."])],None),
 ('R',66,149,[("Whoa! Bob's egg starts again, all by itself!",["WHOA!","IT STARTS AGAIN,","*ALL BY ITSELF!"])],None)]
EXPL=[("So what's inside? A boiled egg is solid. Push the shell, and all of it turns.",["WHAT'S INSIDE?","BOILED = SOLID.","*IT ALL TURNS."]),
 ("A raw egg is full of liquid. The shell turns, but the liquid lags behind, and holds it back.",["RAW = LIQUID.","THE LIQUID LAGS","*AND HOLDS IT BACK."]),
 ("Half a second later, the raw egg is only half as fast.",["HALF A SECOND LATER:","*HALF AS FAST."]),
 ("And when you stop the shell, the liquid inside keeps turning. So it drags the shell along again.",["STOP THE SHELL:","THE LIQUID KEEPS GOING","*AND DRAGS IT ALONG."]),
 ("Try it. Spin an egg, touch it for a second, and let go.",["TRY IT:","SPIN. TOUCH.","*LET GO."])]
PAY=('T',126,89,"So Bob's egg was the raw one!",["BOB'S EGG","*WAS THE RAW ONE!"])
CHORDS=[[48,55,60,64],[45,52,57,60],[41,48,53,57],[43,50,55,59]]
FX=[('whoosh',1,.45,dict(g=.14)),('step',3,.95,dict(g=.2)),('chime',4,.9,dict(f=520,g=.2))]
