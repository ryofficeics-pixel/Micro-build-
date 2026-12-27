STORY=[('A',30,110,[("How high must a ball start to loop the loop?",["HOW HIGH MUST IT START","*TO LOOP THE LOOP?"])],None),
 ('X',44,114,[("As high as the loop? No! It falls off.",["AS HIGH AS","THE LOOP? NO!","*IT FALLS OFF."])],None),
 ('W',158,66,[("Now half as high again.",["*NOW HALF AS HIGH","AGAIN."])],None),
 ('X',196,80,[("Round it goes!",["*ROUND IT GOES!"])],None),
 ('C',178,130,[("Upside down, and it doesn't drop. Why not?",["UPSIDE DOWN...","*WHY DOESN'T","IT DROP?"])],None)]
EXPL=[("Here's why. At the top, gravity pulls the ball down, off the track.",["HERE'S WHY.","AT THE TOP,","*GRAVITY PULLS IT OFF."]),
 ("But a fast ball wants to go straight on. The track has to bend its path.",["A FAST BALL WANTS","*TO GO STRAIGHT."]),
 ("If gravity bends it just enough, the ball follows the circle. That's the slowest speed that works.",["GRAVITY BENDS IT, TOO.","JUST ENOUGH?","*IT FOLLOWS THE LOOP."]),
 ("Too slow, and gravity bends it more sharply than the track. So it falls off.",["TOO SLOW?","*GRAVITY BENDS IT","TOO MUCH."]),
 ("Speed at the top comes from extra height. Measure in radiuses. The loop is two high.",["SPEED COMES","FROM HEIGHT.","*THE LOOP IS 2R."]),
 ("A rolling ball must start at two point seven. Plus a little more, for friction.",["START AT 2.7R.","*AND A BIT MORE","FOR FRICTION."])]
PAY=('W',30,74,"What if you start even higher?",["WHAT IF YOU START","*EVEN HIGHER?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[43,50,55,59],[48,55,60,64]]
FX=[('pop',0,6/30,dict(f=300,g=.25)),('thud',0,(106-30)/30,dict(g=.35)),('thud',1,(106-44)/30,dict(g=.5)),('pop',2,(176-158)/30,dict(f=300,g=.3)),('whoosh',3,.4,dict(d=1.6,g=.25,f=460)),('whoosh',4,(200-178)/30,dict(d=1.8,g=.22,f=440)),('thud',4,(272-178)/30,dict(g=.4))]
