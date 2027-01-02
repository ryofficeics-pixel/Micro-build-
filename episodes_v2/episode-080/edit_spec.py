GAP=.85
CAPY=dict()
STORY=[('X',96,104,[("Can lemons light a lamp?",["CAN LEMONS","*LIGHT A LAMP?"])],None),
 ('O',14,138,[("Copper and zinc in every lemon. Bob tries one lemon. Nothing.",["COPPER AND ZINC.","ONE LEMON.","*NOTHING."])],None),
 ('G',111,90,[("Two lemons. A tiny glow!",["TWO LEMONS.","*A TINY GLOW!"])],None),
 ('R',18,124,[("Three. Brighter. And four!",["THREE: BRIGHTER.","*AND FOUR!"])],None),
 ('B',138,87,[("Now that's a lamp.",["*NOW THAT'S","A LAMP."])],None)]
EXPL=[("So why does it work? Zinc dissolves in sour lemon juice. And it leaves electrons behind.",["ZINC DISSOLVES","IN LEMON JUICE.","*IT LEAVES","ELECTRONS BEHIND."]),
 ("Copper hardly does. So give them a wire, and the electrons run across to the copper. That's electricity.",["GIVE THEM A WIRE","*AND THEY RUN","TO THE COPPER."]),
 ("One lemon pushes with just under one volt. This lamp needs almost two.",["ONE LEMON: 0.9 VOLTS","THE LAMP NEEDS","*ALMOST TWO."]),
 ("In a row, the pushes add up. That's why more lemons work.",["IN A ROW,","*THE PUSHES ADD UP."]),
 ("Try it with a grown-up. Copper coins, zinc nails, and four lemons. Don't eat them afterwards.",["*TRY IT.","COPPER, ZINC,","FOUR LEMONS.","*DON'T EAT THEM."])]
PAY=('X',104,104,"Would a potato work too?",["WOULD A POTATO","*WORK TOO?"])
CHORDS=[[45,52,57,60],[43,50,55,59],[48,55,60,64],[43,50,55,62]]
FX=[('pop', 1, 0.6666666666666666, {'f': 220, 'g': 0.3}), ('pop', 1, 1.9333333333333333, {'f': 220, 'g': 0.3}), ('pop', 2, 0.433, {'f': 250, 'g': 0.35}), ('pop', 3, 0.3333333333333333, {'f': 280, 'g': 0.35}), ('pop', 3, 2.8666666666666667, {'f': 310, 'g': 0.4}), ('chime', 4, 0.5, {'f': 523})]
