STORY=[('A',63,110,[("Three sticks. Which one hits the ground first?",["THREE STICKS.","*WHICH ONE LANDS","FIRST?"])],None),
 ('W',28,108,[("Same lean. Same moment. Go!",["SAME LEAN.","SAME MOMENT.","*GO!"])],None),
 ('X',106,86,[("The short one! Then the middle one.",["*THE SHORT ONE!","THEN THE MIDDLE."])],None),
 ('C',146,100,[("And the tall one takes twice as long.",["THE TALL ONE:","*TWICE AS LONG."])],None),
 ('A',132,115,[("But watch its tip. It lands the hardest!",["BUT ITS TIP","*LANDS HARDEST!"])],None)]
EXPL=[("Here's why. Every tip has a curved path to the ground.",["HERE'S WHY.","EVERY TIP FALLS","*ALONG A CURVE."]),
 ("The tall one has much farther to go. Four times as far as the short one.",["TALL ONE:","*4 TIMES AS FAR."]),
 ("But gravity pulls no harder on it. So it can't keep up.",["GRAVITY IS","*NOT STRONGER","FOR TALL THINGS."]),
 ("Four times as tall, twice as long to fall. It goes with the square root.",["4 TIMES AS TALL,","*2 TIMES AS LONG."]),
 ("And on that long way, the tip keeps speeding up. It lands twice as fast.",["LONG WAY,","MORE SPEED.","*TIP: 2x FASTER."]),
 ("Try it! Balance a broom on your hand. Then a pencil. The broom gives you time.",["TRY IT:","A BROOM IS EASY.","*A PENCIL ISN'T."])]
PAY=('W',90,108,"Which is easier: broom up, or broom down?",["BROOM HEAD UP,","*OR DOWN?"])
CHORDS=[[43,50,55,59],[48,55,60,64],[45,52,57,60],[41,48,53,57]]
H_=(150,169,196)
FX=[('pop',1,(42-28)/30+62/30,dict(f=300,g=.25))]+[('thud',i,(h-s)/30,dict(g=.35+.2*j)) for i,s,n in((1,28,85),(2,106,84),(3,146,90),(4,132,110)) for j,h in enumerate(H_) if 0<h-s<n]
