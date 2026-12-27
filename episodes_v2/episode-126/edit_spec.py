STORY=[('A',116,95,[("Which slide is the fastest?",["WHICH SLIDE","*IS THE FASTEST?"])],None),
 ('W',1,190,[("Same start, same finish. One is straight, one drops steeply, one is curved. Pick one!",["SAME START.","SAME FINISH.","STRAIGHT? STEEP? CURVED?","*PICK ONE!"])],None),
 ('X',114,100,[("Straight is the shortest way. So blue must win.",["STRAIGHT = SHORTEST.","*BLUE MUST WIN?"])],None),
 ('C',150,100,[("No! Red. Then yellow. Blue is last!",["*RED WINS!","BLUE IS LAST!"])],None),
 ('X',118,100,[("Once more. Watch the red one go.",["ONCE MORE.","*WATCH RED."])],None)]
EXPL=[("Here's why. On the straight slide, the ball speeds up slowly, all the way.",["HERE'S WHY.","STRAIGHT:","*SLOW START."]),
 ("The curve starts steep. So the ball gets fast early, and stays fast.",["THE CURVE:","*FAST EARLY,","STAYS FAST."]),
 ("Its way is longer. But high speed is worth more than a short way.",["LONGER WAY,","*MUCH FASTER."]),
 ("Too steep is not the best either. Then the flat part gets too long.",["TOO STEEP:","*THE FLAT PART","IS TOO LONG."]),
 ("This curve is the perfect mix. It beats the straight line by twenty percent.",["THE PERFECT MIX:","*20 % FASTER."]),
 ("It has a name, the cycloid. A dot on a rolling wheel draws it.",["THE CYCLOID.","*A ROLLING WHEEL","DRAWS IT."])]
PAY=('W',116,105,"What if the red ball starts halfway down?",["WHAT IF RED STARTS","*HALFWAY DOWN?"])
CHORDS=[[48,55,60,64],[43,50,55,59],[45,52,57,60],[48,55,60,64]]
FX=[('whoosh',0,.35,dict(d=2.0,g=.25,f=420)),('whoosh',1,118/30,dict(d=1.6,g=.25,f=420)),('whoosh',2,.4,dict(d=2.0,g=.25,f=420)),('whoosh',4,.3,dict(d=2.0,g=.25,f=420))]
