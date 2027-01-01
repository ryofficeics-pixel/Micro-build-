GAP=.85
CAPY=dict()
STORY=[('X',76,95,[("How does a yo-yo climb back up?",["HOW DOES A YO-YO","*CLIMB BACK UP?"])],None),
 ('A',20,95,[("Bob lets go. It falls, and it spins!",["BOB LETS GO.","IT FALLS,","*AND IT SPINS!"])],None),
 ('W',92,80,[("End of the string. And up it goes!",["END OF THE STRING.","*UP IT GOES!"])],None),
 ('B',148,100,[("But it doesn't get back to his hand.",["BUT NOT BACK","*TO HIS HAND."])],None),
 ('L',62,95,[("Luna gives it a small tug at the bottom.",["LUNA'S TRICK:","*A SMALL TUG","AT THE BOTTOM."])],None),
 ('D',134,82,[("And it jumps right into her hand!",["*RIGHT INTO","HER HAND!"])],None)]
EXPL=[("So why does it climb? The string has to unroll, so a yo-yo can't fall without spinning.",["IT CAN'T FALL","*WITHOUT SPINNING."]),
 ("Nearly all the energy of the fall goes into the spin. Here, ninety-three percent! That's why it comes down so slowly.",["THE FALL'S ENERGY","GOES INTO SPIN.","*93 %!","SO IT FALLS SLOWLY."]),
 ("Then the string ends, but the wheel keeps spinning. So it rolls the string up again, and climbs.",["THE STRING ENDS.","THE WHEEL","KEEPS SPINNING.","*IT ROLLS ITSELF UP."]),
 ("Every trip loses a little to rubbing. Your tug puts it back.",["RUBBING","TAKES A LITTLE.","*YOUR TUG","PUTS IT BACK."]),
 ("Try it! Two plates on a short pencil, with a string wound round it. Let it roll down!",["*TRY IT!","TWO PAPER PLATES,","A SHORT PENCIL,","*A STRING."])]
PAY=('X',118,97,"Would it still climb with a really fat axle?",["WOULD IT CLIMB","*WITH A FAT AXLE?"])
CHORDS=[[45,52,57,60],[41,48,53,57],[43,50,55,59],[48,55,60,64]]
FX=[('hum',0,.1,dict(f=150,d=2.4,g=.25)),('whoosh',1,(50-20)/30,dict(d=1.2,g=.18,f=340)),('thud',2,(111-92)/30,dict(g=.2)),('hum',2,.1,dict(f=150,d=2.3,g=.3)),('hum',4,.1,dict(f=150,d=2.6,g=.25)),('thud',4,(105-62)/30,dict(g=.2)),('pop',5,(159-134)/30,dict(g=.2)),('chime',5,(163-134)/30,dict(f=523,g=.2))]
