"""Posts the next Micro Build episode from the Drive folder to YouTube. One run = at most one episode.
python -m pipeline.yt.post            post (or, in live mode, first make a trial episode public)
python -m pipeline.yt.post --check    test the access, show what would be posted, change nothing
python -m pipeline.yt.post --ep 12    post this episode, if it is not up yet
python -m pipeline.yt.post --text 12  show title and description only
What is already up is read from the channel itself (the line "Micro Build, Episode N"), so nothing is posted twice.
Needs YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN; DRIVE_REFRESH_TOKEN only if the Drive folder is on another account."""
import argparse, hashlib, json, os, re, sys, tomllib, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]; CONFIG = Path(__file__).with_name('config.toml'); APPROVED = CONFIG.with_name('approved.json'); EP = ROOT / 'episodes_v2'
YT = 'https://www.googleapis.com/youtube/v3/'
US = [('metre', 'meter'), ('colour', 'color'), ('fibre', 'fiber'), ('grey', 'gray'), ('neighbour', 'neighbor'), ('centre', 'center'), ('vapour', 'vapor'), ('synchronis', 'synchroniz'), ('magnetis', 'magnetiz'), ('polaris', 'polariz')]
CREDITS = """Credits
Motion: mocap.cs.cmu.edu (NSF EIA-0196217); 100STYLE dataset, Ian Mason et al. (CC BY 4.0), adapted
Trousers: Mindfront (CC BY 4.0). Boots: madmanny (CC BY). Both adapted
Narration: computer-generated voice"""

def http(method, url, token=None, body=None, headers=None, raw=False):
    h = dict(headers or {}); h |= {'Authorization': 'Bearer ' + token} if token else {}
    if isinstance(body, dict): body = json.dumps(body).encode(); h.setdefault('Content-Type', 'application/json; charset=UTF-8')
    try:
        with urllib.request.urlopen(urllib.request.Request(url, body, h, method=method), timeout=300) as r: d = r.read(); return (d if raw else json.loads(d or b'{}')), r.headers
    except urllib.error.HTTPError as e: sys.exit(f"Google refused ({method} {url.split('?')[0]}): {e.code} {e.read().decode(errors='replace')[:600]}")

# ---- text
def american(s):
    for a, b in US: s = re.sub(a, lambda m: b.upper() if m[0].isupper() else b.capitalize() if m[0][0].isupper() else b, s, flags=re.I)
    return s

def rows():
    for l in (EP / 'PLAN.md').read_text().splitlines():
        c = [x.strip() for x in l.strip('|').split('|')]
        if len(c) >= 5 and c[0].isdigit(): yield int(c[0]), c

def finished(): return [n for n, c in rows() if c[4].startswith('done')]

def details(c, n):
    row = dict(rows())[n]; own = c.get('episode', {}).get(str(n), {}); j = EP / f'episode-{n:03d}/ep.json'
    lines = [american(x) for x in (own.get('lines') or [x[1] for x in json.loads(j.read_text())['vo']])]
    hook = lines[0]; k = next((i for i, x in enumerate(lines) if x.startswith(("Here's why", 'So what changed', 'So why'))), 1)
    why = [re.sub(r"^Here's why[.:]\s*", '', x) for x in lines[k:]]; why = [x for x in why if x]
    tryit = [i for i, x in enumerate(why) if x.startswith('Try it')]; t = tryit[0] if tryit else len(why)
    law = american(own.get('law', row[3])); law = law[0].upper() + law[1:]
    text = [hook, 'The physics: ' + law + '.', ' '.join(why[:t]), ' '.join(why[t:]),
            'Luna and Bob are thumb-sized builders in a human-sized world. One object, one law of physics.', f'Micro Build, Episode {n}', CREDITS, '#shorts #physics #science']
    tags = ['physics', 'science', 'shorts', 'miniature', 'tiny people', 'experiment', 'Micro Build', re.sub(r'\s*\(.*?\)', '', american(row[1])).lower().replace(',', '')[:40]]
    return {'snippet': {'title': own.get('title', hook), 'description': '\n\n'.join(x for x in text if x), 'tags': tags, 'categoryId': c['category'], 'defaultLanguage': c['language'], 'defaultAudioLanguage': c['language']}}

def marked(description): m = re.search(r'^Micro Build, Episode (\d+)$', description, re.M); return int(m[1]) if m else None

# ---- decisions
def status(c, privacy):
    if c['made_for_kids'] not in ('yes', 'no'): sys.exit('made_for_kids is not chosen yet (pipeline/yt/config.toml)')
    return dict(privacyStatus=privacy, selfDeclaredMadeForKids=c['made_for_kids'] == 'yes', license='youtube', embeddable=True)

def approved(): return {int(k): v for k, v in json.loads(APPROVED.read_text()).items()}

def episodes(files, ok):
    """per episode the Drive file that is byte for byte an approved one (older cuts and duplicates lie in the same folder); full size before small"""
    by = {f.get('md5Checksum'): f for f in files}
    return {n: next(by[m] for m in v if m in by) for n, v in ok.items() if any(m in by for m in v)}

def plan(c, ready, up, force=None):
    """ready: all finished episodes"""
    done = {x['ep'] for x in up}
    if force:
        if force in done: sys.exit(f'Ep {force} is already on the channel')
        if force not in ready: sys.exit(f'Ep {force} is not finished')
        return 'upload', force, 'private' if c['mode'] == 'trial' else 'public'
    if c['mode'] == 'trial':
        n = next((i for i in range(1, c['trial_episodes'] + 1) if i in ready and i not in done and i not in c['skip']), None)
        return ('upload', n, 'private') if n else ('wait', None, 'trial episodes are up; waiting for mode = "live"')
    if c['mode'] != 'live': sys.exit('mode must be "trial" or "live"')
    n = min((x['ep'] for x in up if x['privacy'] == 'private' and x['ep'] <= c['trial_episodes']), default=None)
    if n: return 'publish', n, 'public'
    n = min((i for i in ready if i > max(done, default=0) and i not in c['skip']), default=None)      # above the highest one posted, so a deleted video never comes back
    return ('upload', n, 'public') if n else ('wait', None, 'every finished episode is up')

# ---- Google
def token(web, env, refresh):
    q = dict(client_id=env['YT_CLIENT_ID'], client_secret=env['YT_CLIENT_SECRET'], refresh_token=refresh, grant_type='refresh_token')
    return web('POST', 'https://oauth2.googleapis.com/token', body=urllib.parse.urlencode(q).encode())[0]['access_token']

def pages(web, url, tok, key):
    nxt = ''
    while nxt is not None:
        d = web('GET', url + (f'&pageToken={nxt}' if nxt else ''), tok)[0]; yield from d.get(key, []); nxt = d.get('nextPageToken')

def on_channel(web, tok, uploads):
    ids = [x['contentDetails']['videoId'] for x in pages(web, f'{YT}playlistItems?part=contentDetails&maxResults=50&playlistId={uploads}', tok, 'items')]; up = []
    for i in range(0, len(ids), 50):
        for v in web('GET', f"{YT}videos?part=snippet,status&maxResults=50&id={','.join(ids[i:i + 50])}", tok)[0]['items']:
            n = marked(v['snippet']['description'])
            if n: up.append(dict(id=v['id'], ep=n, privacy=v['status']['privacyStatus']))
    return up

def run(c, env, web=http, check=False, force=None):
    miss = [k for k in ('YT_CLIENT_ID', 'YT_CLIENT_SECRET', 'YT_REFRESH_TOKEN') if not env.get(k)]
    if miss: sys.exit('missing secrets: ' + ', '.join(miss))
    tok = token(web, env, env['YT_REFRESH_TOKEN']); dtok = token(web, env, env['DRIVE_REFRESH_TOKEN']) if env.get('DRIVE_REFRESH_TOKEN') else tok
    ch = web('GET', YT + 'channels?part=snippet,contentDetails&mine=true', tok)[0].get('items', [])
    if [x['id'] for x in ch] != [c['channel_id']]: sys.exit(f"signed in to the wrong channel: {[x['snippet']['title'] for x in ch]}. Authorize again and pick the right one")
    q = urllib.parse.quote(f"'{c['drive_folder']}' in parents and trashed = false and name contains 'MICRO_BUILD_EP'")
    files = list(pages(web, f'https://www.googleapis.com/drive/v3/files?q={q}&pageSize=1000&supportsAllDrives=true&includeItemsFromAllDrives=true&fields=nextPageToken,files(id,name,size,md5Checksum)', dtok, 'files'))
    if not files: sys.exit('no episodes seen in the Drive folder: this Google account cannot open it, so DRIVE_REFRESH_TOKEN is needed')
    fin = finished(); ready = {n: f for n, f in episodes(files, approved()).items() if n in fin}; lost = [n for n in fin if n not in ready and n not in c['skip']]
    up = on_channel(web, tok, ch[0]['contentDetails']['relatedPlaylists']['uploads'])
    what, n, how = plan(c, set(fin), up, force)
    print(f"channel {ch[0]['snippet']['title']}: {len(up)} Micro Build videos up; {len(ready)} of {len(fin)} finished episodes in Drive ({sum(int(f['size']) > 1e7 for f in ready.values())} full size); next: {what} {n or ''} ({how})")
    if lost: print('WARNING: no approved copy in the Drive folder of Ep', *lost)
    if check or what == 'wait': return what
    st = status(c, how)
    if what == 'publish':
        i = next(x['id'] for x in up if x['ep'] == n); web('PUT', YT + 'videos?part=status', tok, {'id': i, 'status': st})
        return f'Ep {n} is now public: https://youtube.com/shorts/{i}'
    if n not in ready: sys.exit(f'Ep {n} is next, but the Drive folder has no approved copy of it; nothing posted')
    f = ready[n]; data = web('GET', f"https://www.googleapis.com/drive/v3/files/{f['id']}?alt=media&supportsAllDrives=true", dtok, raw=True)[0]
    if len(data) != int(f['size']) or hashlib.md5(data).hexdigest() != f['md5Checksum']: sys.exit(f"{f['name']} arrived damaged; nothing posted")
    loc = web('POST', 'https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status&notifySubscribers=true', tok, details(c, n) | {'status': st},
              {'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(len(data))})[1]['Location']
    r = web('PUT', loc, tok, data, {'Content-Type': 'video/mp4'})[0]      # not repeated on failure: the next run looks at the channel first
    got = r['status']['privacyStatus']
    return f"Ep {n} posted from {f['name']}: https://youtube.com/shorts/{r['id']} ({got})" + ('' if got == how else f' WARNING: asked for {how}')

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('--check', action='store_true'); a.add_argument('--ep', type=int); a.add_argument('--text', type=int); a = a.parse_args(); C = tomllib.loads(CONFIG.read_text())
    if a.text: d = details(C, a.text)['snippet']; print(d['title'], d['description'], d['tags'], sep='\n\n')
    else: print(run(C, os.environ, check=a.check, force=a.ep))
