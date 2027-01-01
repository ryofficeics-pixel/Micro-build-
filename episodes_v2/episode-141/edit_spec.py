GAP=.85
CAPY=dict()
STORY=[('X',8,90,[("Can a fountain run with no pump?",["CAN A FOUNTAIN RUN","*WITH NO PUMP?"])],None),
 ('A',52,85,[("Bob can't find one. No plug. No battery.",["NO PLUG.","NO BATTERY.","*NO PUMP!"])],None),
 ('B',100,85,[("Luna opens a little clip... oh, Bob!",["LUNA OPENS A CLIP...","*OH, BOB!"])],None),
 ('C',150,110,[("The bottom jar fills up. The middle jar empties.",["THE BOTTOM JAR FILLS.","*THE MIDDLE JAR","EMPTIES."])],None),
 ('D',210,120,[("And this trick is two thousand years old!",["THIS TRICK IS","*2,000 YEARS OLD!"])],None)]
EXPL=[("So where is the pump? There isn't one! Water from the top bowl falls down into the bottom jar.",["NO PUMP AT ALL.","WATER FALLS INTO","*THE BOTTOM JAR."]),
 ("That jar is closed, and full of air. The water squeezes the air, and it has only one way out: up.",["THE JAR IS CLOSED.","*THE AIR GETS SQUEEZED.","ONE WAY OUT:","*UP!"]),
 ("In the middle jar, the air pushes on the water, and the water shoots up the spout.",["THE AIR PUSHES","THE WATER...","*UP THE SPOUT!"]),
 ("But it isn't free. Falling water pays for rising water. When the middle jar is empty, the show is over.",["FALLING WATER PAYS","*FOR RISING WATER.","MIDDLE JAR EMPTY?","*SHOW'S OVER."]),
 ("Try it! Seal a straw into a bottle with clay. Blow in hard, and let go. But look out!",["*TRY IT!","STRAW, BOTTLE, CLAY.","BLOW IN, LET GO.","*LOOK OUT!"])]
PAY=('X',20,80,"Would you look into the spout?",["WOULD YOU LOOK","*INTO THE SPOUT?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('pop',2,(112-100)/30,dict(f=260,g=.35)),('splash',2,(140-100)/30,dict(g=.32)),('splash',3,6/30,dict(g=.2)),('splash',3,70/30,dict(g=.18)),('splash',4,8/30,dict(g=.2)),('splash',4,66/30,dict(g=.18))]
