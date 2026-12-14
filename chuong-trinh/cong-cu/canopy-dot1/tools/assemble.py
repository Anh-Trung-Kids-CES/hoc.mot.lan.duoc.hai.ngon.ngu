"""Ghép clip từ các đoạn đã tạo (wav) + file tên đã duyệt. python3 assemble.py seg_dir repo_root out_dir
Ghi out_dir/<clip>.mp3 và clip_map.json {clip_id: tên file}."""
import json, os, sys, subprocess, tempfile
SEG, REPO, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
S = json.load(open('seg_list.json')); plan = S['plan']
TRIM = 'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.12,areverse'
def norm(src, dst):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', TRIM, '-ac', '1', '-ar', '24000', dst], check=True)
tmp = tempfile.mkdtemp(); gap = os.path.join(tmp, 'gap.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '0.12', gap], check=True)
cache = {}; done = {}; miss = []
for cid, seq in plan.items():
    parts = []
    for kind, v in seq:
        src = os.path.join(SEG, v + '.wav') if kind == 'tts' else os.path.join(REPO, v)
        if not os.path.exists(src): miss.append((cid, v)); parts = None; break
        if src not in cache:
            cache[src] = os.path.join(tmp, f'n{len(cache)}.wav'); norm(src, cache[src])
        parts.append(cache[src])
    if not parts: continue
    seqf = []
    for i, p in enumerate(parts):
        if i: seqf.append(gap)
        seqf.append(p)
    lst = os.path.join(tmp, 'l.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in seqf))
    out = os.path.join(OUT, cid + '.mp3')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-ac', '1', '-ar', '24000', '-b:a', '48k', out], check=True)
    done[cid] = cid + '.mp3'
json.dump(done, open(os.path.join(OUT, 'clip_map.json'), 'w'), ensure_ascii=False, indent=0)
print('ghép', len(done), '| thiếu đoạn', len(miss), miss[:10])
