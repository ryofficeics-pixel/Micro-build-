STORY=[('A',60,98,[("Small one, big one, joined. Which one shrinks?",["SMALL ONE, BIG ONE.","*WHICH ONE SHRINKS?"])],None),
 ('W',1,125,[("Two balloons on one pipe. The tap is still closed.",["TWO BALLOONS.","ONE PIPE.","*THE TAP IS CLOSED."])],None),
 ('X',92,120,[("Open it. The big one fills the small one, right?",["OPEN IT.","*BIG FILLS SMALL. RIGHT?"])],None),
 ('C',126,120,[("Wrong! The small one empties into the big one.",["WRONG!","*SMALL EMPTIES INTO BIG."])],None),
 ('A',172,110,[("The big one just got even bigger.",["*THE BIG ONE","GOT EVEN BIGGER."])],None)]
EXPL=[("Here's why. The air goes from high pressure to low pressure. Always.",["HERE'S WHY.","AIR GOES FROM HIGH","*TO LOW PRESSURE."]),
 ("And the small balloon has more pressure. Its skin is curved more tightly.",["THE SMALL ONE","*HAS MORE PRESSURE."]),
 ("Think of a tight curve. The stretched skin pulls inward hard.",["TIGHT CURVE:","*IT PULLS IN HARD."]),
 ("On a big balloon the skin is almost flat. It pulls mostly sideways.",["ALMOST FLAT:","*IT PULLS SIDEWAYS."]),
 ("You know this. The first puff into a balloon is the hardest one.",["YOU KNOW THIS:","*THE FIRST PUFF","IS THE HARDEST."]),
 ("Your lungs have millions of tiny bubbles. A slippery film stops the small ones from emptying like this.",["YOUR LUNGS HAVE","MILLIONS OF BUBBLES.","*A FILM PROTECTS","THE SMALL ONES."])]
PAY=('C',150,120,"What if both were the same size?",["WHAT IF BOTH","*WERE THE SAME SIZE?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]]
FX=[('whoosh',0,(116-60)/30,dict(d=1.4,g=.2,f=380)),('pop',2,(112-92)/30,dict(f=260,g=.35)),('whoosh',2,(120-92)/30,dict(d=2.2,g=.26,f=400)),('whoosh',3,.1,dict(d=2.0,g=.22,f=380))]
