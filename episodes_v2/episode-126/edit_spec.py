GAP=.85
CAPY=dict()
STORY=[('X',60,95,[("Which slide is the fastest?",["WHICH SLIDE","*IS THE FASTEST?"])],None),
 ('A',6,95,[("Bob takes the straight one. It's the shortest way!",["BOB: STRAIGHT.","*THE SHORTEST WAY!"])],None),
 ('B',70,100,[("But Luna's curve wins!",["*LUNA'S CURVE","WINS!"])],None),
 ('Q',20,110,[("Then Bob goes steep, as steep as he can. Ready? Go!",["BOB GOES STEEP.","VERY STEEP!","*READY? GO!"])],None),
 ('C',68,85,[("Close! But the curve wins again.",["CLOSE! BUT...","*THE CURVE","WINS AGAIN."])],None),
 ('D',130,90,[("How does she do that?",["*HOW DOES SHE","DO THAT?"])],None)]
EXPL=[("So why is the short way slow? On the straight slide, the ball speeds up slowly, all the way down.",["THE SHORT WAY:","*A SLOW START."]),
 ("The curve starts steep. So the ball gets fast early, and it stays fast.",["THE CURVE:","*FAST EARLY,","STAYS FAST."]),
 ("Too steep isn't the best either. Then the flat part gets too long.",["TOO STEEP:","*THE FLAT PART","IS TOO LONG."]),
 ("This curve is the perfect mix. It takes twenty percent less time than the straight line!",["THE PERFECT MIX:","*20 % LESS TIME!"]),
 ("And you can draw it! Put a pen on the rim of a rolling wheel.",["*DRAW IT!","A PEN ON A","ROLLING WHEEL."])]
PAY=('B',68,100,"What if Luna's ball starts halfway down?",["WHAT IF HERS STARTS","*HALFWAY DOWN?"])
CHORDS=[[48,55,60,64],[43,50,55,59],[45,52,57,60],[48,55,60,64]]
_a=dict(straight=119,steep=111,curve=108)      # frames at the finish
FX=[('whoosh',0,.2,dict(d=1.5,g=.22,f=420)),('thud',0,(_a['curve']+4-60)/30,dict(g=.2)),('whoosh',2,.05,dict(d=1.3,g=.2,f=420)),('thud',2,(_a['curve']+4-70)/30,dict(g=.25)),('thud',2,(_a['straight']+4-70)/30,dict(g=.2)),('whoosh',3,(66-20)/30,dict(d=1.3,g=.22,f=420)),('thud',4,(_a['curve']+4-68)/30,dict(g=.25)),('chime',4,(_a['curve']+8-68)/30,dict(f=523,g=.2))]
