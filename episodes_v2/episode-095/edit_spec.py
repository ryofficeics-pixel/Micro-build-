GAP=.85
CAPY=dict()
STORY=[('X',70,106,[("Full jar or empty jar. Which one rolls faster?",["FULL OR EMPTY?","*WHICH ROLLS FASTER?"])],None),
 ('E',16,94,[("Bob takes the light one. Luna's is full of water. Go!",["BOB'S IS EMPTY.","LUNA'S IS FULL.","*GO!"])],None),
 ('C',104,120,[("The full one wins! But not because it's heavy.",["THE FULL ONE WINS!","*NOT BECAUSE","IT'S HEAVY."])],None),
 ('I',48,106,[("Rematch. Bob's water is frozen now. Luna wins again!",["REMATCH:","BOB HAS ICE.","*LUNA WINS AGAIN!"])],None),
 ('D',154,76,[("But it was close.",["*BUT IT WAS CLOSE."])],None)]
EXPL=[("So why does water win? A rolling jar must do two things. Move, and spin. Both cost energy, and it all comes from the height of the ramp.",["MOVE AND SPIN.","BOTH COST ENERGY.","*IT COMES FROM","THE HEIGHT."]),
 ("The empty jar is all rim. Almost half its energy goes into spinning.",["EMPTY: ALL RIM.","*HALF GOES INTO","SPINNING."]),
 ("The full jar? Its water just slides along. So nearly all the energy goes into speed.",["THE WATER","BARELY SPINS.","*IT ALL GOES","INTO SPEED."]),
 ("Ice can't slide. All of it has to spin, and a third of the energy is gone.",["ICE MUST SPIN.","*A THIRD","IS GONE."]),
 ("Try it. Two equal bottles, a tilted board. Fill one to the very top, and race.",["*TRY IT.","TWO BOTTLES,","A TILTED BOARD.","*FILL ONE. RACE!"])]
PAY=('X',100,100,"What if the jar is only half full?",["WHAT IF IT'S","*ONLY HALF FULL?"])
CHORDS=[[48,55,60,64],[45,52,57,60],[43,50,55,59],[41,48,53,57]]
FX=[('thud',0,(125-70)/30,dict(g=.5)),('hum',1,2.1,dict(f=95,d=.9,g=.3)),('thud',2,(125-104)/30,dict(g=.6)),('thud',2,(137-104)/30,dict(g=.4)),('thud',3,(125-48)/30,dict(g=.6)),('thud',3,(132-48)/30,dict(g=.4)),('chime',4,.6,dict(f=523))]
