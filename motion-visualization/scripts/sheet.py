#!/usr/bin/env python3
"""모션시각화 sheet: 여러 이미지(예: watch 프레임)를 모아보기 한 장으로 묶는다.

usage: python sheet.py <이미지 폴더 또는 파일들...> -o sheet.png [--cols 4] [--width 480] [--max 16]
ffmpeg를 파이썬에서 호출하므로 PowerShell에서 ffmpeg 직접 실행·glob·상대 경로 문제를 피한다.
"""
import argparse, glob, os, shutil, subprocess, sys, tempfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--width", type=int, default=480)
    ap.add_argument("--max", type=int, default=16)
    a = ap.parse_args()
    files = []
    for p in a.inputs:
        if os.path.isdir(p):
            files += sorted(f for f in glob.glob(os.path.join(p, "*")) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")))
        else:
            files.append(p)
    if not files:
        print("이미지 없음"); return 1
    if len(files) > a.max:
        step = len(files) / a.max
        files = [files[int(i * step)] for i in range(a.max)]
    work = tempfile.mkdtemp(prefix="mvsheet-")
    for i, f in enumerate(files):
        shutil.copyfile(f, os.path.join(work, "f%03d%s" % (i, os.path.splitext(f)[1].lower())))
    ext = os.path.splitext(files[0])[1].lower()
    rows = (len(files) + a.cols - 1) // a.cols
    out = os.path.abspath(a.out)
    tmp = os.path.join(work, "sheet.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(work, "f%03d" + ext),
                    "-vf", "scale=%d:-1,tile=%dx%d" % (a.width, a.cols, rows), "-frames:v", "1", "-update", "1", tmp], check=True)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    shutil.copyfile(tmp, out)
    shutil.rmtree(work, ignore_errors=True)
    print("모아보기: %s (%d장, %d×%d)" % (out, len(files), a.cols, rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
