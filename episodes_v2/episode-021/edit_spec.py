STORY=[('A',1,120,[("Which spoon is colder?",["WHICH SPOON","*IS COLDER?"])],None),
 ('C',1,120,[("Bob says the metal one. It feels cold.",["BOB SAYS THE METAL ONE.","*IT FEELS COLD."])],None),
 ('X',1,150,[("Same ice on each. Now, speed up time.",["SAME ICE ON EACH.","*NOW, SPEED UP TIME."])],None),
 ('W',30,121,[("The metal one melts it first.",["THE METAL ONE","*MELTS IT FIRST."])],None)]
EXPL=[("Neither was colder. They sat in the same room, so both are twenty degrees.",["NEITHER WAS COLDER.","THEY SAT IN","THE SAME ROOM,","*SO BOTH ARE 20 °C."]),
 ("But heat runs through steel a hundred times faster than through wood.",["BUT HEAT RUNS","THROUGH STEEL","*100 TIMES FASTER","THAN THROUGH WOOD."]),
 ("So steel pours the room's heat into the ice. Wood holds it back.",["SO STEEL POURS","THE ROOM'S HEAT","INTO THE ICE.","*WOOD HOLDS IT BACK."]),
 ("Your hand is warm. Steel drains it fast, and that feels cold.",["YOUR HAND IS WARM.","STEEL DRAINS IT FAST,","*AND THAT FEELS COLD."]),
 ("That's why pans are metal, and their handles are often wood.",["THAT'S WHY PANS","ARE METAL,","AND THEIR HANDLES","*ARE OFTEN WOOD."]),
 ("Try it. Touch a spoon, then a wooden board. Same room, same temperature.",["*TRY IT.","TOUCH A SPOON,","THEN A WOODEN BOARD.","SAME ROOM,","*SAME TEMPERATURE."])]
PAY=('Y',1,120,"What feels cold in your room?",["*WHAT FEELS COLD","IN YOUR ROOM?"])
CHORDS=[[43,50,55,60],[41,48,55,58],[45,52,57,60],[40,47,55,59]]
FX=[('whoosh','X0',1.4,dict(g=.3)),('pop',1,2.2,{})]
