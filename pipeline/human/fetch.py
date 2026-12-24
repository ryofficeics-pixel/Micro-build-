"""Download CMU motion-capture clips by id prefix and convert them for the retargeter.
usage: MB_V2_WORK=... python fetch.py lift_knees=115_07 sit=113_15 run=09_01
Source: huggingface.co/datasets/codepawl/cmu-mocap-glb. Credit: mocap.cs.cmu.edu, funded by NSF EIA-0196217. Free to use in products; do not resell the raw data."""
import sys, os, json, subprocess, pathlib, urllib.request

BASE = 'https://huggingface.co/datasets/codepawl/cmu-mocap-glb/resolve/main/'; W = pathlib.Path(os.environ['MB_V2_WORK']); D = W / 'dl/mocap'; D.mkdir(parents=True, exist_ok=True); (W / 'v2').mkdir(exist_ok=True)


def get(u, p):
    if not p.exists():
        t = p.with_suffix('.part'); t.write_bytes(urllib.request.urlopen(urllib.request.Request(BASE + u, headers={'User-Agent': 'fetch'}), timeout=120).read()); t.rename(p)


if __name__ == '__main__':
    get('metadata.jsonl', D / 'cmu.jsonl'); M = [json.loads(l) for l in open(D / 'cmu.jsonl')]
    for x in sys.argv[1:]:
        n, i = x.split('='); m = next(m for m in M if m['id'].startswith(i + '-'))
        if not m['retarget_ok']: print('warning:', m['id'], m['retarget_issue'])
        get(m['files']['engine'], D / f'{n}.glb'); subprocess.run([sys.executable, str(pathlib.Path(__file__).parents[1] / 'v2/mocap.py'), n], check=True, stdout=subprocess.DEVNULL); print(n, m['id'], m['seconds'], 's')
