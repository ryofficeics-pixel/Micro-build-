GAP=.85
CAPY=dict()
STORY=[('X',68,92,[("Same fall. Why does only one egg break?",["SAME FALL.","WHY DOES ONLY","*ONE EGG BREAK?"])],None),
 ('B',44,76,[("Bob drops one on a stone. Ouch!",["BOB'S EGG.","ON A STONE.","*OUCH!"])],None),
 ('F',118,52,[("Oh no.",["*OH NO."])],None),
 ('T',14,118,[("Luna's idea. Hold a loose sheet. And the next one falls just as far.",["LUNA'S IDEA:","*A LOOSE SHEET.","JUST AS FAR..."])],None),
 ('C',116,112,[("Not even a crack! Why?",["*NOT EVEN","A CRACK!"])],None)]
EXPL=[("So why did only one break? Both eggs land at the same speed, and both have to stop. The stone doesn't move. So that egg has to stop almost at once.",["SAME SPEED.","*BOTH MUST STOP.","STONE WON'T MOVE:","*STOPS AT ONCE."]),
 ("That takes a huge push. Too much for the shell.",["THAT TAKES","*A HUGE PUSH."]),
 ("The sheet gives way. It takes its time, and slows the egg down bit by bit.",["THE SHEET GIVES WAY.","*IT TAKES ITS TIME."]),
 ("Same job, but with a small push that lasts longer.",["SAME JOB,","*SMALL PUSH,","LONGER TIME."]),
 ("Try it outside. Two friends hold up a bed sheet. Throw an egg into it, as hard as you can!",["*TRY IT OUTSIDE.","HOLD UP A SHEET.","THROW AN EGG.","*HARD!"])]
PAY=('X',84,100,"Which part of a car works like the sheet?",["WHICH PART OF A CAR","*WORKS LIKE THIS?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('rustle',0,(92-68)/30,dict(g=.35)),('thud',1,(93-44)/30,dict(g=.45)),('splash',1,(93-44)/30,dict(g=.4)),('rustle',3,(92-14)/30,dict(g=.35))]
