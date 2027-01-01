GAP=.85
CAPY=dict()
STORY=[('X',48,104,[("How high must a ball start to loop the loop?",["HOW HIGH MUST IT START","*TO LOOP THE LOOP?"])],None),
 ('H',18,106,[("Bob starts as high as the loop. It falls right off!",["AS HIGH AS","THE LOOP? NO!","*IT FALLS OFF."])],None),
 ('D',122,68,[("Luna says: higher!",["*HIGHER!"])],None),
 ('L',20,112,[("So, half as high again. And round it goes!",["HALF AS HIGH AGAIN.","*ROUND IT GOES!"])],None),
 ('C',72,100,[("Upside down, and it doesn't drop. Why not?",["UPSIDE DOWN...","*WHY DOESN'T","IT DROP?"])],None)]
EXPL=[("So why doesn't it fall? At the top, gravity pulls the ball down, off the track. But a fast ball wants to go straight on.",["AT THE TOP,","GRAVITY PULLS DOWN.","*A FAST BALL WANTS","TO GO STRAIGHT."]),
 ("If gravity bends its path just enough, it follows the loop. Too slow, and gravity wins. So it falls off.",["BENT JUST ENOUGH?","IT FOLLOWS THE LOOP.","*TOO SLOW?","GRAVITY WINS."]),
 ("Speed at the top comes from extra height. Measure in radiuses. The loop is two high.",["SPEED COMES","FROM HEIGHT.","*THE LOOP IS 2R."]),
 ("A rolling ball must start at two point seven. Plus a little more, for friction.",["START AT 2.7R.","*AND A BIT MORE","FOR FRICTION."]),
 ("Try it. Bend a cable channel into a loop, or swing a marble around in a bowl. How slow can it go?",["*TRY IT.","A MARBLE IN A BOWL.","*HOW SLOW","CAN IT GO?"])]
PAY=('X',60,100,"What if you start even higher?",["WHAT IF YOU START","*EVEN HIGHER?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[43,50,55,59],[48,55,60,64]]
FX=[('whoosh',0,.3,dict(d=1.6,g=.22,f=460)),('thud',1,(114-18)/30,dict(g=.4)),('whoosh',3,(56-20)/30,dict(d=1.8,g=.22,f=460)),('thud',4,(140-72)/30,dict(g=.45)),('thud',0,(140-48)/30,dict(g=.4))]
