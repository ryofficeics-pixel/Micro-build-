STORY=[('A',56,110,[("Can a pencil line carry electricity?",["CAN A PENCIL LINE","*CARRY ELECTRICITY?"])],None),
 ('W',4,90,[("A battery. A lamp. And a gap. So we draw a wire.",["A BATTERY. A LAMP.","AND A GAP.","*WE DRAW A WIRE."])],None),
 ('X',62,80,[("Almost there. Touch! It glows.",["ALMOST THERE...","*IT GLOWS!"])],None),
 ('C',136,110,[("Now slide the contact. Shorter line, brighter lamp.",["SLIDE THE CONTACT.","*SHORTER LINE,","BRIGHTER LAMP."])],None),
 ('A',214,80,[("Longer line. Dim again.",["LONGER LINE.","*DIM AGAIN."])],None)]
EXPL=[("Here's why. Pencil lead isn't lead at all. It's graphite: carbon, in thin, flat sheets.",["HERE'S WHY.","PENCIL LEAD IS","*GRAPHITE."]),
 ("Some electrons in those sheets are free to move. So electricity can flow, a bit like in metal.",["SOME ELECTRONS","ARE FREE.","*ELECTRICITY FLOWS."]),
 ("But your line is a patchy layer of flakes. Electrons have to squeeze from flake to flake.",["A LINE IS JUST FLAKES.","*A BUMPY PATH."]),
 ("That holds them back. We call it resistance.",["THAT HOLDS","THEM BACK.","*RESISTANCE."]),
 ("Twice the length, twice the resistance. So less electricity gets through.",["TWICE THE LENGTH,","*TWICE THE","RESISTANCE."]),
 ("Old volume knobs work like this. A contact slides along a strip of carbon.",["OLD VOLUME KNOBS","*SLIDE ALONG","CARBON TOO."])]
PAY=('C',150,100,"What if you draw the line twice as wide?",["WHAT IF THE LINE","*IS TWICE AS WIDE?"])
CHORDS=[[43,50,55,59],[45,52,57,60],[48,55,60,64],[43,50,55,62]]
FX=[('rustle',0,.1,dict(g=.3)),('rustle',1,.5,dict(g=.35)),('rustle',1,1.4,dict(g=.3)),('rustle',2,.2,dict(g=.35)),('pop',2,(98-62)/30,dict(f=300,g=.35))]
