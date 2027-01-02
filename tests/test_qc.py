"""QC must PASS a conforming video and FAIL (with actionable text) on each violation."""
import subprocess, shutil
from pathlib import Path
import pytest
from pipeline.qc import qc


def mk(path, dur=48, size="1080x1920", fps=30, extra_vf="", audio=True):
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"testsrc2=size={size}:rate={fps}:duration={dur}"]
    if audio:
        cmd += ["-f", "lavfi", "-i", f"sine=frequency=300:duration={dur}:sample_rate=48000"]
    vf = "format=yuv420p" + (("," + extra_vf) if extra_vf else "")
    cmd += ["-vf", vf, "-c:v", "libx264", "-preset", "ultrafast", "-crf", "30"]
    if audio:
        cmd += ["-c:a", "aac", "-shortest"]
    subprocess.run(cmd + [str(path)], check=True)
    return path


@pytest.fixture(scope="module")
def good(tmp_path_factory):
    return mk(tmp_path_factory.mktemp("v") / "good.mp4")


def by(res, name):
    return next(r for r in res if r.name == name)


def test_good_video_passes_all_video_checks(good):
    res = qc.check_video(good)
    assert all(r.passed for r in res), [(r.name, r.message) for r in res if not r.passed]
    assert by(res, "video.frames").value == 1440      # 1350 body + 90 hook


def test_wrong_duration_fails(tmp_path):
    res = qc.check_video(mk(tmp_path / "s.mp4", dur=47))
    assert not by(res, "video.duration").passed and not by(res, "video.frames").passed
    assert "1440" in by(res, "video.frames").message


def test_wrong_resolution_fails(tmp_path):
    res = qc.check_video(mk(tmp_path / "r.mp4", size="720x1280"))
    assert not by(res, "video.resolution").passed


def test_wrong_fps_fails(tmp_path):
    res = qc.check_video(mk(tmp_path / "f.mp4", fps=24))
    assert not by(res, "video.fps").passed


def test_black_gap_detected_but_fade_tail_ignored(tmp_path, good):
    bad = mk(tmp_path / "b.mp4", extra_vf="drawbox=enable='between(t,10,11)':x=0:y=0:w=iw:h=ih:color=black:t=fill")
    r = by(qc.check_black_and_freeze(bad), "video.black_frames")
    assert not r.passed and "10." in r.message
    tail = mk(tmp_path / "t.mp4", extra_vf="fade=t=out:st=47.5:d=0.5")
    assert by(qc.check_black_and_freeze(tail), "video.black_frames").passed
    assert by(qc.check_black_and_freeze(good), "video.black_frames").passed


def test_corrupt_file_reports_actionable_error(tmp_path):
    p = tmp_path / "x.mp4"; p.write_bytes(b"not a video")
    res = qc.check_video(p)
    assert not res[0].passed and "assemble" in res[0].message


def test_voice_fingerprint_distinguishes_pitch(tmp_path):
    import wave, numpy as np
    def tone(f, p):
        t = np.arange(48000 * 3) / 48000
        x = sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 6)) * 0.12
        with wave.open(str(p), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes((x * 32767).astype("<i2").tobytes())
        return qc.voice_fingerprint(p)
    a, b = tone(200, tmp_path / "a.wav"), tone(120, tmp_path / "b.wav")
    assert abs(a["f0_median"] - 200) < 8 and abs(b["f0_median"] - 120) < 8


def test_result_levels():
    assert qc.Result("x", True, "m").level() == "PASS" and qc.Result("x", False, "m", "WARN").level() == "WARN"
