STORY=[('A',1,110,[("Why do tightrope walkers carry a long pole?",["WHY DO TIGHTROPE","WALKERS CARRY","*A LONG POLE?"])],None),
 ('W',28,122,[("Two dolls. Both lean the same. Let go!",["TWO DOLLS.","SAME LEAN.","*LET GO!"])],None),
 ('X',62,100,[("No pole. Down already.",["NO POLE:","*DOWN ALREADY."])],None),
 ('C',62,100,[("With the pole? It has hardly moved.",["WITH THE POLE?","*HARDLY MOVED."])],None),
 ('A',94,107,[("It falls, too. But it takes twice as long.",["IT FALLS, TOO.","*BUT TWICE","AS SLOWLY."])],None)]
EXPL=[("Here's why. To tip over, you have to start turning.",["HERE'S WHY.","TIPPING IS","*TURNING."]),
 ("Weight that's far from the wire is hard to turn. Twice as far, four times as hard.",["FAR WEIGHT IS","HARD TO TURN.","*2x FAR = 4x HARD."]),
 ("The pole puts weight far out on both sides. So everything happens slowly.",["WEIGHT FAR OUT.","*SO IT'S ALL SLOW."]),
 ("And slow means time. Time to notice, and to step back over the wire.",["SLOW MEANS TIME.","*TIME TO FIX IT."]),
 ("Real walkers push on the pole, too. Turn it one way, and your body turns the other way.",["TURN THE POLE","ONE WAY,","*YOU GO THE OTHER."]),
 ("You do the same without a pole. That's why you stretch out your arms!",["NO POLE?","*STRETCH OUT","YOUR ARMS!"])]
PAY=('C',30,90,"What if the pole bends down at the ends?",["WHAT IF THE POLE","*BENDS DOWN?"])
CHORDS=[[45,52,57,60],[43,50,55,59],[41,48,53,57],[48,55,60,64]]
FX=[('pop',1,(40-28)/30,dict(f=300,g=.3)),('thud',1,(124-28)/30,dict(g=.45)),('thud',2,(124-62)/30,dict(g=.6)),('whoosh',4,(172-94)/30,dict(d=.9,g=.2,f=420))]
