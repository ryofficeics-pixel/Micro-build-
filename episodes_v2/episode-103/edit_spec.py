STORY=[('A',30,100,[("Do heavy things fall faster?",["DO HEAVY THINGS","*FALL FASTER?"])],None),
 ('W',0,95,[("A steel ball and a feather. Twice. One tube is pumped empty.",["STEEL BALL, FEATHER.","ONE TUBE HAS","*NO AIR IN IT."])],None),
 ('C',32,105,[("In air, the ball wins. Of course.",["IN AIR:","*THE BALL WINS."])],None),
 ('X',36,90,[("No air? Side by side!",["NO AIR?","*SIDE BY SIDE!"])],None),
 ('A',62,115,[("The feather over there is still falling.",["*THE OTHER FEATHER","IS STILL FALLING."])],None)]
EXPL=[("Here's why. Yes, gravity pulls harder on the heavy ball.",["HERE'S WHY.","GRAVITY PULLS HARDER","*ON THE BALL."]),
 ("But a heavy ball is also harder to get moving. The two cancel out, exactly.",["BUT IT'S HARDER","TO GET MOVING.","*THEY CANCEL OUT."]),
 ("So by itself, everything falls the same.",["BY ITSELF,","*EVERYTHING FALLS","THE SAME."]),
 ("Air spoils it. It pushes up on the feather, and soon holds its whole tiny weight.",["AIR SPOILS IT.","*IT HOLDS UP","THE FEATHER."]),
 ("The ball is far too heavy for the air to slow it down much.",["THE BALL?","*TOO HEAVY FOR AIR","TO SLOW MUCH."]),
 ("On the Moon there's no air. An astronaut dropped a hammer and a feather. They landed together!",["ON THE MOON:","HAMMER AND FEATHER","*LANDED TOGETHER!"])]
PAY=('X',44,85,"Lay a feather on a book. Now drop the book!",["FEATHER ON A BOOK.","*DROP THE BOOK!"])
CHORDS=[[48,55,60,64],[45,52,57,60],[43,50,55,59],[41,48,53,57]]
FX=[('pop',0,6/30,dict(f=300,g=.3)),('thud',0,43/30,dict(g=.3)),('pop',2,4/30,dict(f=300,g=.3)),('thud',2,41/30,dict(g=.3)),('pop',3,0.02,dict(f=300,g=.3)),('thud',3,37/30,dict(g=.3))]
