import json, re, pytest
from pipeline.yt import post as P

def f(name, md5): return dict(id=name, name=name, size='5', md5Checksum=md5)
C = dict(channel_id='CH', drive_folder='F', mode='live', trial_episodes=3, made_for_kids='no', skip=[], category='28', language='en')
def v(ep, privacy='public'): return dict(id=f'v{ep}', ep=ep, privacy=privacy)

def test_only_approved_files_count_and_full_size_comes_first():
    g = P.episodes([f('EP2.mp4', 'old'), f('EP2.mp4', 'full2'), f('EP2_small.mp4', 'small2'), f('EP10_small.mp4', 'small10'), f('EP11.mp4', 'old11'), f('dogfight.mp4', 'q')],
                   {2: ['full2', 'small2'], 10: ['full10', 'small10'], 11: ['full11', 'small11']})
    assert {n: x['md5Checksum'] for n, x in g.items()} == {2: 'full2', 10: 'small10'}

def test_every_finished_episode_has_approved_files():
    ok = P.approved(); assert all(len(ok.get(n, [])) >= 1 and all(re.fullmatch('[0-9a-f]{32}', m) for m in ok[n]) for n in P.finished())

def test_trial_posts_three_private_then_waits():
    c = C | dict(mode='trial')
    assert P.plan(c, {1, 2, 3, 4}, []) == ('upload', 1, 'private')
    assert P.plan(c, {1, 2, 3, 4}, [v(1, 'private'), v(2, 'private')]) == ('upload', 3, 'private')
    assert P.plan(c, {1, 2, 3, 4}, [v(i, 'private') for i in (1, 2, 3)])[0] == 'wait'

def test_live_first_publishes_the_trial_ones_then_new_ones():
    assert P.plan(C, {1, 2, 3, 4}, [v(1), v(2, 'private'), v(3, 'private')]) == ('publish', 2, 'public')
    assert P.plan(C, {1, 2, 3, 4}, [v(1), v(2), v(3)]) == ('upload', 4, 'public')

def test_never_posts_twice_even_if_one_was_deleted_or_hidden():
    assert P.plan(C, set(range(1, 9)), [v(1), v(2), v(3), v(5), v(6, 'private')]) == ('upload', 7, 'public')

def test_skip_and_end_of_list():
    assert P.plan(C | dict(skip=[4]), {4, 5}, [v(3)]) == ('upload', 5, 'public')
    assert P.plan(C, {1, 2}, [v(1), v(2)])[0] == 'wait'

def test_forced_episode_refused_when_already_up():
    with pytest.raises(SystemExit): P.plan(C, {1, 2}, [v(1)], force=1)
    assert P.plan(C, {1, 2, 9}, [v(1)], force=9) == ('upload', 9, 'public')

def test_marker_round_trip():
    assert P.marked(P.details(C, 132)['snippet']['description']) == 132
    assert P.marked('some other video') is None

def test_kids_setting_must_be_chosen():
    with pytest.raises(SystemExit): P.status(C | dict(made_for_kids='unset'), 'public')
    assert P.status(C, 'public') == dict(privacyStatus='public', selfDeclaredMadeForKids=False, license='youtube', embeddable=True)

def test_every_finished_episode_has_good_unique_text():
    import tomllib; c = tomllib.loads(P.CONFIG.read_text()); seen = {}
    for n in P.finished():
        s = P.details(c, n)['snippet']; t, d = s['title'], s['description']
        assert 10 < len(t) <= 100 and len(d.encode()) < 5000 and not re.search('[<>]', t + d), n
        assert sum(len(x) + 2 for x in s['tags']) < 480, n
        assert '100STYLE' in d and 'mocap.cs.cmu.edu' in d and 'Mindfront' in d and 'madmanny' in d, n
        assert not re.search(r'metre|colour|fibre|grey|vapour|(synchron|magnet|polar|real|organ|recogn)is(e|ing)', t + d + ' '.join(s['tags']), re.I), n
        assert t not in seen, (n, seen.get(t)); seen[t] = n
    assert len(seen) >= 132

class Web:
    """stands in for Google: records calls"""
    def __init__(s, channel='CH', vids=(), body=b'video'): s.log = []; s.ch = channel; s.vids = vids; s.body = body
    def __call__(s, method, url, token=None, body=None, headers=None, raw=False):
        s.log.append((method, url.split('?')[0].rsplit('/', 1)[-1], body))
        import hashlib
        if 'oauth2' in url: return {'access_token': 't'}, {}
        if '/channels' in url: return {'items': [{'id': s.ch, 'snippet': {'title': 'x'}, 'contentDetails': {'relatedPlaylists': {'uploads': 'U'}}}]}, {}
        if '/playlistItems' in url: return {'items': [{'contentDetails': {'videoId': x['id']}} for x in s.vids]}, {}
        if method == 'GET' and '/videos' in url: return {'items': [{'id': x['id'], 'snippet': {'description': f"Micro Build, Episode {x['ep']}"}, 'status': {'privacyStatus': x['privacy']}} for x in s.vids]}, {}
        if 'alt=media' in url: return s.body, {}
        if '/drive/' in url: return {'files': [dict(id='a', name='MICRO_BUILD_EP004_small.mp4', size='5', md5Checksum=hashlib.md5(b'video').hexdigest())]}, {}
        if 'uploadType' in url: return {}, {'Location': 'https://up/1'}
        return {'id': 'NEW', 'status': {'privacyStatus': 'public', 'uploadStatus': 'uploaded'}}, {}

@pytest.fixture(autouse=True)
def small_world(request, monkeypatch):
    if 'every' in request.node.name or 'marker' in request.node.name: return
    import hashlib; monkeypatch.setattr(P, 'finished', lambda: [1, 2, 3, 4, 5]); monkeypatch.setattr(P, 'approved', lambda: {4: [hashlib.md5(b'video').hexdigest()]})

ENV = dict(YT_CLIENT_ID='a', YT_CLIENT_SECRET='b', YT_REFRESH_TOKEN='c')
def test_wrong_channel_posts_nothing():
    w = Web(channel='OTHER')
    with pytest.raises(SystemExit): P.run(C, ENV, w)
    assert not [x for x in w.log if x[0] in ('PUT',) or x[1] == 'videos']

def test_whole_upload_and_damaged_download():
    w = Web(vids=[v(1), v(2), v(3)]); assert 'NEW' in P.run(C, ENV, w)
    assert [x[2] for x in w.log if x[0] == 'PUT'] == [b'video']
    w = Web(vids=[v(3)], body=b'vidio')
    with pytest.raises(SystemExit): P.run(C, ENV, w)
    assert not [x for x in w.log if x[0] == 'PUT']

def test_stops_rather_than_jumping_over_a_missing_file():
    w = Web(vids=[v(4)])
    with pytest.raises(SystemExit, match='Ep 5 is next'): P.run(C, ENV, w)
    assert not [x for x in w.log if x[0] == 'PUT']

def test_check_only_changes_nothing():
    w = Web(vids=[v(3)]); P.run(C, ENV, w, check=True)
    assert all(m == 'GET' or n == 'token' for m, n, _ in w.log)
