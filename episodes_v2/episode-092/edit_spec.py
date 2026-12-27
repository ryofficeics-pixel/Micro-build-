STORY=[('A',170,110,[("How far can books hang over an edge?",["HOW FAR CAN BOOKS","*HANG OVER AN EDGE?"])],None),
 ('W',22,146,[("The top one goes out by half. The top two, by a quarter.",["TOP ONE: HALF.","*TOP TWO:","A QUARTER."])],None),
 ('X',146,100,[("A sixth. An eighth. A tenth.",["A SIXTH.","AN EIGHTH.","*A TENTH."])],None),
 ('A',226,84,[("The top book is right past the edge!",["THE TOP BOOK IS","*PAST THE EDGE!"])],None),
 ('C',300,98,[("And now one nudge too many.",["*ONE NUDGE","TOO MANY..."])],None)]
EXPL=[("Here's why. Every book has a balance point, right in its middle.",["HERE'S WHY.","A BALANCE POINT","*IN THE MIDDLE."]),
 ("As long as that point is over something solid, the book stays put.",["OVER SOMETHING SOLID?","*IT STAYS."]),
 ("So one book can go out by half. Not a hair more.",["ONE BOOK:","*HALFWAY OUT."]),
 ("Two books share a balance point. It must stay over the edge, too.",["TWO BOOKS SHARE ONE.","*IT MUST STAY","OVER THE EDGE."]),
 ("That gives a half, a quarter, a sixth, an eighth. Four books already reach a whole length.",["1/2 + 1/4 + 1/6 + 1/8","*MORE THAN","A WHOLE BOOK!"]),
 ("And it never ends. With enough books, you could reach as far as you like.",["IT NEVER ENDS.","*ENOUGH BOOKS REACH","ANY DISTANCE."])]
PAY=('X',228,82,"How many books for twice as far?",["HOW MANY BOOKS","*FOR TWICE AS FAR?"])
CHORDS=[[48,55,60,64],[43,50,55,59],[45,52,57,60],[41,48,53,57]]
FX=[('rustle',1,(28-22)/30,dict(g=.3)),('rustle',1,(84-22)/30,dict(g=.3)),('rustle',2,(150-146)/30,dict(g=.3)),('rustle',2,(178-146)/30,dict(g=.3)),('rustle',2,(206-146)/30,dict(g=.3)),('thud',4,(346-300)/30,dict(g=.6)),('thud',4,(360-300)/30,dict(g=.5))]
