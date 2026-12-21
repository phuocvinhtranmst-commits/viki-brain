"""Phan tich 1 video: thong tin, khung hinh theo nhip, tam anh tong hop, loi thoai (faster-whisper).

  python analyze.py "<video>" [--out THU_MUC] [--every 3] [--model base] [--lang vi]

Dau ra trong THU_MUC (mac dinh: <video>_phan-tich):
  info.json        thoi luong, kich thuoc, fps, co tieng hay khong
  frames/f_0001.jpg ...  khung hinh moi N giay
  contact.jpg      tam anh ghep cac khung (de xem nhanh bo cuc)
  loi-thoai.txt, loi-thoai.srt, loi-thoai.json
Chi doc video, khong sua video goc. Can ffmpeg va ffprobe trong PATH; faster-whisper neu muon loi thoai.
"""
import argparse
import json
import os
import subprocess
import sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def probe(video):
    r = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", video])
    if r.returncode != 0:
        sys.exit("ffprobe loi: " + r.stderr.strip()[:300])
    d = json.loads(r.stdout)
    v = next((s for s in d["streams"] if s.get("codec_type") == "video"), {})
    a = next((s for s in d["streams"] if s.get("codec_type") == "audio"), None)
    fr = v.get("avg_frame_rate", "0/1").split("/")
    fps = round(float(fr[0]) / float(fr[1]), 2) if len(fr) == 2 and float(fr[1]) else None
    return {
        "file": os.path.basename(video),
        "duration_s": round(float(d["format"].get("duration", 0)), 2),
        "width": v.get("width"), "height": v.get("height"), "fps": fps,
        "has_audio": a is not None,
        "size_mb": round(int(d["format"].get("size", 0)) / 1048576, 2),
    }


def frames(video, out, every):
    fd = os.path.join(out, "frames")
    os.makedirs(fd, exist_ok=True)
    r = run(["ffmpeg", "-y", "-v", "error", "-i", video, "-vf", f"fps=1/{every},scale=480:-2",
             "-q:v", "4", os.path.join(fd, "f_%04d.jpg")])
    if r.returncode != 0:
        print("ffmpeg frames loi:", r.stderr.strip()[:300])
    return sorted(os.path.join(fd, f) for f in os.listdir(fd) if f.endswith(".jpg"))


def contact(files, out, cols=4):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("Bo qua contact.jpg (thieu pillow)")
        return
    files = files[:24]
    if not files:
        return
    ims = [Image.open(f).convert("RGB") for f in files]
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * h), "white")
    for i, im in enumerate(ims):
        x, y = (i % cols) * w, (i // cols) * h
        sheet.paste(im.resize((w, h)), (x, y))
        ImageDraw.Draw(sheet).text((x + 6, y + 4), str(i + 1), fill="yellow")
    sheet.save(os.path.join(out, "contact.jpg"), quality=80)


def ts(t):
    h, m, s = int(t // 3600), int(t % 3600 // 60), t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def transcribe(video, out, model_name, lang):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("Bo qua loi thoai (chua cai faster-whisper: python -m pip install faster-whisper)")
        return
    wav = os.path.join(out, "audio.wav")
    r = run(["ffmpeg", "-y", "-v", "error", "-i", video, "-vn", "-ac", "1", "-ar", "16000", wav])
    if r.returncode != 0 or not os.path.isfile(wav):
        print("Khong lay duoc am thanh (video khong co tieng?)")
        return
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segs, info = model.transcribe(wav, language=None if lang == "auto" else lang, beam_size=1, vad_filter=True)
    rows = [{"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()} for s in segs]
    with open(os.path.join(out, "loi-thoai.json"), "w", encoding="utf-8") as f:
        json.dump({"language": info.language, "segments": rows}, f, ensure_ascii=False, indent=1)
    with open(os.path.join(out, "loi-thoai.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(f"[{x['start']:.1f}s] {x['text']}" for x in rows))
    with open(os.path.join(out, "loi-thoai.srt"), "w", encoding="utf-8") as f:
        for i, x in enumerate(rows, 1):
            f.write(f"{i}\n{ts(x['start'])} --> {ts(x['end'])}\n{x['text']}\n\n")
    os.remove(wav)
    print(f"Loi thoai: {len(rows)} doan, ngon ngu {info.language}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out", default="")
    ap.add_argument("--every", type=float, default=3.0, help="giay giua 2 khung hinh")
    ap.add_argument("--model", default="base", help="tiny|base|small|medium (may 8GB RAM: base hoac small)")
    ap.add_argument("--lang", default="vi", help="vi|en|auto")
    a = ap.parse_args()
    video = os.path.abspath(a.video)
    if not os.path.isfile(video):
        sys.exit("Khong thay file: " + video)
    out = os.path.abspath(a.out or (os.path.splitext(video)[0] + "_phan-tich"))
    os.makedirs(out, exist_ok=True)
    info = probe(video)
    with open(os.path.join(out, "info.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=1)
    print(json.dumps(info, ensure_ascii=False))
    fs = frames(video, out, a.every)
    contact(fs, out)
    print(f"Khung hinh: {len(fs)} anh trong {os.path.join(out, 'frames')}")
    if info["has_audio"]:
        transcribe(video, out, a.model, a.lang)
    else:
        print("Video khong co tieng, bo qua loi thoai.")
    print("Xong:", out)


if __name__ == "__main__":
    main()
