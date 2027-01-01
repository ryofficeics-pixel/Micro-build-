GAP=.85
CAPY=dict()
STORY=[('X',92,90,[("Can two paper cups fly?",["CAN TWO","*PAPER CUPS FLY?"])],None),
 ('A',34,120,[("Bob throws them. Nope... they just drop.",["BOB THROWS THEM.","NOPE...","*THEY JUST DROP."])],None),
 ('W',20,90,[("Luna winds a rubber band around the middle.",["LUNA ADDS","*A RUBBER BAND."])],None),
 ('X',84,102,[("Let go! They spin backwards... and climb!",["LET GO!","THEY SPIN BACKWARDS...","*AND CLIMB!"])],None),
 ('D',158,142,[("Then they float down, right into Bob's hands.",["THEN THEY FLOAT DOWN,","*INTO BOB'S HANDS!"])],None)]
EXPL=[("So why do they fly? Spinning cups drag the air next to them around and around.",["SPINNING CUPS","*DRAG THE AIR","*AROUND WITH THEM."]),
 ("On top, the spin and the wind go the same way, so the air hurries past. Underneath, they fight, and it slows down.",["ON TOP:","THE AIR HURRIES.","UNDERNEATH:","*IT SLOWS DOWN."]),
 ("So the air leaves the cups bent downward. Push air down, and the cups get pushed up!",["THE AIR GOES DOWN.","*THE CUPS GO UP!"]),
 ("Our cups turn twenty-two times every second. A spinning football bends around a wall the same way.",["*22 TURNS A SECOND!","A SPINNING BALL","*CURVES THE SAME WAY."]),
 ("Try it! Tape two cups together, bottom to bottom. Wind rubber bands around the middle, pull back, and let go.",["*TRY IT!","TAPE TWO CUPS.","WIND RUBBER BANDS.","*PULL AND LET GO!"])]
PAY=('D',190,105,"How far could yours fly?",["HOW FAR COULD","*YOURS FLY?"])
CHORDS=[[48,55,60,64],[45,52,57,60],[41,48,53,57],[43,50,55,59]]
FX=[('whoosh',0,7/30,dict(d=1.4,g=.3)),('whoosh',1,(64-34)/30,dict(d=.9,g=.3)),('thud',1,(149-34)/30,dict(g=.35)),('rustle',2,16/30,dict(d=1.2,g=.25)),('pop',2,(87-20)/30,dict(f=330,g=.3)),('pop',3,3/30,dict(f=330,g=.25)),('whoosh',3,14/30,dict(d=2.0,g=.3)),('thud',4,(184-158)/30,dict(g=.25)),('chime',4,(200-158)/30,dict(f=523))]
