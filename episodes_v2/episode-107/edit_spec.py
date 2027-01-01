GAP=.85
CAPY=dict()
STORY=[('X',22,92,[("One nail pops it. What do a hundred do?",["ONE NAIL POPS IT.","*WHAT DO 100 DO?"])],None),
 ('F',92,58,[("Poor Bob!",["*POOR BOB!"])],None),
 ('L',14,92,[("Luna takes a hundred nails. Bob covers his ears.",["LUNA: 100 NAILS.","*BOB COVERS HIS EARS."])],None),
 ('C',52,92,[("But no bang. It just gets flat!",["NO BANG.","*JUST FLAT!"])],None),
 ('D',108,92,[("Even when she leans on it. Still fine!",["SHE LEANS ON IT.","*STILL FINE!"])],None)]
EXPL=[("So why does one nail pop it? It has to hold up everything, on one tiny point. All that push on such a small spot is too much. The rubber tears.",["ONE NAIL HOLDS","EVERYTHING.","*ONE TINY POINT:","IT TEARS."]),
 ("On the bed of nails, many points share the push. Each nail pushes only a little. Not enough to break through.",["MANY POINTS","*SHARE THE PUSH.","EACH NAIL:","*ONLY A LITTLE."]),
 ("Push divided by area: that's called pressure. Twice the area, half the pressure.",["PUSH ÷ AREA","= PRESSURE.","*2X THE AREA,","HALF THE PRESSURE."]),
 ("That's why a wide backpack strap feels fine, and a thin string cuts into your shoulder.",["WIDE STRAP: FINE.","*THIN STRING: OUCH."]),
 ("Try it, with a grown-up. A balloon on one thumbtack. Then on a whole box of them, points up.",["*TRY IT,","WITH A GROWN-UP.","ONE THUMBTACK.","*THEN A WHOLE BOX."])]
PAY=('D',108,92,"What if there were only ten nails?",["WHAT IF THERE WERE","*ONLY TEN NAILS?"])
CHORDS=[[45,52,57,60],[43,50,55,59],[48,55,60,64],[41,48,53,57]]
FX=[('thud',0,(58-22)/30,dict(g=.45)),('whoosh',0,(60-22)/30,dict(d=.6,g=.22,f=420)),('rustle',2,1.1,dict(d=1.2,g=.18)),('rustle',3,.2,dict(d=1.,g=.18)),('rustle',4,.4,dict(d=1.,g=.16))]
