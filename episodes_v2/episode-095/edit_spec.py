STORY=[('A',79,110,[("Full jar or empty jar. Which rolls down faster?",["FULL OR EMPTY?","*WHICH ROLLS FASTER?"])],None),
 ('W',26,127,[("Same jar, same ramp. Three, two, one, go!",["SAME JAR.","SAME RAMP.","*GO!"])],None),
 ('X',130,90,[("The full one pulls away!",["*THE FULL ONE","PULLS AWAY!"])],None),
 ('C',148,120,[("And wins, clearly. But not because it's heavy.",["IT WINS!","*BUT NOT BECAUSE","IT'S HEAVY."])],None),
 ('A',138,130,[("Watch the empty one. It's so slow to get going.",["THE EMPTY ONE","*IS SLOW TO START."])],None)]
EXPL=[("Here's why. A rolling jar must do two things. Move, and spin.",["HERE'S WHY.","IT HAS TO MOVE","*AND SPIN."]),
 ("Both cost energy, and it all comes from the height of the ramp.",["BOTH COST ENERGY.","*IT COMES FROM","THE HEIGHT."]),
 ("The empty jar is all rim. Almost half its energy goes into spinning.",["EMPTY: ALL RIM.","*HALF GOES INTO","SPINNING."]),
 ("The full jar? Its water just slides along. It barely spins at all.",["FULL: THE WATER","*BARELY SPINS."]),
 ("So nearly all the energy goes into speed. That's why it wins.",["NEARLY ALL ENERGY","*GOES INTO SPEED."]),
 ("Freeze the water, and it has to spin, too. Then the race gets much closer.",["FREEZE IT?","ICE MUST SPIN.","*A CLOSER RACE."])]
PAY=('X',98,100,"What if the jar is only half full?",["WHAT IF IT'S","*ONLY HALF FULL?"])
CHORDS=[[48,55,60,64],[45,52,57,60],[43,50,55,59],[41,48,53,57]]
H_=(184,202)
FX=[('pop',1,(40-26)/30+78/30,dict(f=300,g=.3)),('hum',1,.6+78/30,dict(f=95,d=.8,g=.3)),('hum',2,.1,dict(f=95,d=1.8,g=.4))]+[('thud',i,(h-s)/30,dict(g=.8 if h==184 else .4)) for i,s,n in((1,26,100),(2,130,80),(3,148,110),(4,138,115)) for h in H_ if 0<h-s<n]
