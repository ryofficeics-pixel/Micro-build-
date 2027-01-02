GAP=.85
CAPY=dict()
STORY=[('X',150,98,[("How far can books hang over an edge?",["HOW FAR CAN BOOKS","*HANG OVER AN EDGE?"])],None),
 ('P',14,118,[("Bob pulls one out. Past the middle, it falls!",["BOB PULLS ONE OUT.","*IT FALLS!"])],None),
 ('S',20,82,[("Luna moves the top one by half. Then two, by a quarter.",["TOP ONE: HALF.","*TOP TWO:","A QUARTER."])],None),
 ('C',102,112,[("And so on. Now the top book is right past the edge!",["AND SO ON...","*THE TOP BOOK IS","PAST THE EDGE!"])],None),
 ('D',214,126,[("But one little nudge, and down they come.",["BUT ONE NUDGE...","*AND DOWN","THEY COME."])],None)]
EXPL=[("So why does one book fall? It has a balance point, right in its middle. Over something solid, it stays. Past the edge, it tips.",["A BALANCE POINT","IN THE MIDDLE.","*PAST THE EDGE?","IT TIPS."]),
 ("Two books share a balance point. It must stay over the edge, too.",["TWO BOOKS SHARE ONE.","*IT MUST STAY","OVER THE EDGE."]),
 ("That gives a half, a quarter, a sixth, an eighth. Four books already reach a whole length.",["1/2 + 1/4 + 1/6 + 1/8","*MORE THAN","A WHOLE BOOK!"]),
 ("And it never ends. With enough books, you could reach as far as you like.",["IT NEVER ENDS.","*ENOUGH BOOKS REACH","ANY DISTANCE."]),
 ("Try it. Ten playing cards on the edge of a table. Start with the top one.",["*TRY IT.","TEN CARDS,","ONE TABLE EDGE.","*TOP ONE FIRST."])]
PAY=('X',176,76,"How many books for twice as far?",["HOW MANY BOOKS","*FOR TWICE AS FAR?"])
CHORDS=[[48,55,60,64],[43,50,55,59],[45,52,57,60],[41,48,53,57]]
FX=[('thud',1,(77-14)/30,dict(g=.5)),('chime',3,(190-102)/30,dict(f=523)),('thud',4,(270-214)/30,dict(g=.5)),('thud',4,(278-214)/30,dict(g=.5))]
