GAP=.85
CAPY=dict()
STORY=[('X',30,110,[("How can one wheel turn another without touching it?",["HOW CAN ONE WHEEL","TURN ANOTHER","*WITHOUT TOUCHING?"])],None),
 ('N',16,134,[("Bob cranks. The pinwheel doesn't care. But Luna has a belt!",["THE PINWHEEL","DOESN'T CARE.","*BUT LUNA HAS","A BELT!"])],None),
 ('B',44,126,[("Now it spins. Twice as fast as Bob's wheel!",["NOW IT SPINS.","*TWICE AS FAST!"])],None),
 ('C',18,110,[("And if you cross the belt? It turns backward!",["CROSS THE BELT?","*IT TURNS","BACKWARD!"])],None),
 ('D',128,87,[("One belt, two tricks.",["*ONE BELT,","TWO TRICKS."])],None)]
EXPL=[("So why does it work? The belt grips the wheel, and the wheel carries it along. Every part of it moves at the same speed.",["THE BELT GRIPS.","THE WHEEL CARRIES IT.","*ONE SPEED","EVERYWHERE."]),
 ("One turn of the big wheel pulls this much belt. The small wheel is half as wide. So it goes around twice.",["ONE BIG TURN","PULLS THIS MUCH.","HALF AS WIDE?","*TWICE AROUND."]),
 ("Cross the belt, and it arrives from the other side. So the wheel turns backward.",["CROSS IT,","IT COMES FROM THE","*OTHER SIDE."]),
 ("Washing machines and car engines are full of belts. But no grip, no turning!",["WASHING MACHINES.","CAR ENGINES.","*NO GRIP,","NO TURNING!"]),
 ("Try it. Two jar lids, two nails, and a rubber band. Turn one lid, and watch the other.",["*TRY IT.","TWO LIDS,","A RUBBER BAND.","*TURN ONE."])]
PAY=('X',60,110,"What happens if the belt gets wet?",["WHAT IF THE BELT","*GETS WET?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[41,48,53,57],[48,55,60,64]]
FX=[('hum',0,.1,dict(f=130,d=3.0,g=.3)),('hum',1,.1,dict(f=120,d=3.6,g=.3)),('hum',2,.1,dict(f=130,d=3.6,g=.35)),('hum',3,.1,dict(f=130,d=3.2,g=.35)),('chime',4,.5,dict(f=523))]
