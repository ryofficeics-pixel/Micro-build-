STORY=[('A',1,170,[("What keeps the ball floating in the air?",["WHAT KEEPS THE BALL","*FLOATING IN THE AIR?"])],None),
 ('W',84,182,[("Knock it sideways, and it swings right back.",["KNOCK IT SIDEWAYS.","*IT SWINGS BACK."])],None),
 ('C',30,170,[("There's no string. Just a hair dryer.",["NO STRING.","*JUST A HAIR DRYER."])],None),
 ('X',160,248,[("Again. It won't leave the wind.",["AGAIN.","*IT WON'T LEAVE","THE WIND."])],None),
 ('A',110,248,[("So what's pulling it back in?",["*WHAT'S PULLING IT","BACK IN?"])],None)]
EXPL=[("Here's why. The wind pushes up, just as hard as gravity pulls down.",["HERE'S WHY.","WIND PUSHES UP.","GRAVITY PULLS DOWN.","*A TIE."]),
 ("Higher up, the wind is weaker. So the ball finds one height, and stays.",["HIGHER UP,","WEAKER WIND.","*SO IT FINDS","ONE HEIGHT."]),
 ("But why not fall off the side? Watch the air. It clings to the ball, and bends around it.",["BUT WHY NOT","FALL OFF?","*AIR CLINGS TO THE","BALL, AND BENDS."]),
 ("The ball turns the wind outward. So the wind pushes the ball back in.",["THE BALL TURNS","THE WIND OUT.","*THE WIND PUSHES","THE BALL IN."]),
 ("You can even tilt the dryer. The ball still hangs on.",["TILT IT.","*IT STILL HANGS ON."]),
 ("Try it. A hair dryer on cool, and a ping-pong ball.",["*TRY IT.","HAIR DRYER ON COOL,","PING-PONG BALL."])]
PAY=('W',90,200,"How far could you tilt it?",["HOW FAR","*COULD YOU TILT IT?"])
CHORDS=[[45,52,57,60],[43,50,55,59],[41,48,53,57],[45,52,57,64]]
FX=[*[('whoosh',i,.1,dict(d=2.3,g=.4,f=480)) for i in range(6)],('pop',0,95/30,dict(f=250,g=.6)),('pop',1,12/30,dict(f=250,g=.6)),('pop',1,92/30,dict(f=250,g=.6)),('pop',2,66/30,dict(f=250,g=.5)),('pop',3,16/30,dict(f=250,g=.6)),('pop',4,66/30,dict(f=250,g=.5))]
