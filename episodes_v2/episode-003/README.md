# Ep 3: Can you lift something ten times your weight?
Law: the lever. Weight x distance has to match on both sides of the turning point.

Numbers (1/25 scale, Bob 6.8 cm, 4.5 g):
- 9 V block battery 45 g = ten Bobs. Its centre sits 1.6 cm from the book edge (the pivot).
- Weightless stick: Bob would need 16 cm. Real craft stick (20 x 2.5 cm, 5.4 g) helps with its own weight, so balance is at (45 x 1.6 - 5.4 x 7) / 4.5 = 7.6 cm.
- In the scene the tipping is a rigid-body solve driven by his captured walk: starts at 8.2 cm, 13.6 degrees when the end meets the desk (book 4 cm high).
- Narration and explainer use the clean rule (ten times the weight, one tenth of the distance), ignoring the stick's weight.

Build: `act.py` > `cloth.py` > `scene.py` > `render.sh` (cameras `shots.py`) > `vo.py` > `diagram.js` > `finish.py`, all in `pipeline/v4/`; cast, props and physics in `stage.py`.
