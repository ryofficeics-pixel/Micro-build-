GAP=.85
CAPY=dict()
STORY=[('X',8,120,[("Why is Bob upside down in here?",["WHY IS BOB","*UPSIDE DOWN?"])],None),
 ('A',12,149,[("This box is a camera. No lens, just a tiny hole. And Bob, waving.",["A CAMERA","WITH NO LENS.","*JUST A TINY HOLE."])],None),
 ('L',30,90,[("Luna can't stop laughing.",["LUNA CAN'T","*STOP LAUGHING."])],None),
 ('T',26,110,[("She pulls the paper back. And Bob gets bigger!",["PULL THE PAPER BACK:","*BOB GETS BIGGER!"])],None),
 ('C',100,90,[("He dances, and so does his picture!",["HE DANCES.","*SO DOES HIS PICTURE!"])],None)]
EXPL=[("So why is he upside down? Light leaves every spot of Bob, in every direction. On bare paper it all mixes, and you see nothing.",["WHY UPSIDE DOWN?","LIGHT GOES EVERYWHERE.","*ON BARE PAPER","IT ALL MIXES."]),
 ("The tiny hole lets just one thin ray through from each spot.",["THE HOLE LETS","*ONE THIN RAY","FROM EACH SPOT."]),
 ("Those rays are straight, and they cross in the hole. His hat lands low, his boots land high.",["RAYS CROSS","IN THE HOLE.","HAT LANDS LOW.","*BOOTS LAND HIGH."]),
 ("Move the paper twice as far away, and the picture is twice as big.",["TWICE AS FAR:","*TWICE AS BIG."]),
 ("Try it. A box, a pinhole, and baking paper. Point it at a bright window.",["TRY IT:","A BOX, A PINHOLE,","BAKING PAPER.","*FACE A WINDOW."])]
PAY=('T',85,106,"A camera with no lens. And it works!",["NO LENS.","*AND IT WORKS!"])
CHORDS=[[43,50,55,59],[45,52,57,60],[48,55,60,64],[41,48,53,57]]
FX=[('rustle', 3, 0.6, {'d': 1.8, 'g': 0.3}), ('pop', 1, 0.567, {})]
