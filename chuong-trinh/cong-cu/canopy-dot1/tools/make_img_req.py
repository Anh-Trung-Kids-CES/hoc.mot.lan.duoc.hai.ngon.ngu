"""Tạo các file yêu cầu lô vẽ tranh (không gọi API). Mỗi file ≤ 8 tờ để phần trả về không quá nặng.
python3 make_img_req.py img_jobs.json ref.jpg outdir [model]"""
import sys, json, base64, os
J = json.load(open(sys.argv[1])); REF = base64.b64encode(open(sys.argv[2], 'rb').read()).decode(); OUT = sys.argv[3]
MODEL = sys.argv[4] if len(sys.argv) > 4 else 'gemini-nano-banana-2.1'
os.makedirs(OUT, exist_ok=True)
sh = J['sheets']; files = []
for i in range(0, len(sh), 8):
    reqs = [{'key': s['id'], 'contents': [{'role': 'user', 'parts': [{'text': s['prompt']}, {'inlineData': {'mimeType': 'image/jpeg', 'data': REF}}]}],
             'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': '1:1', 'imageSize': '2K'}}} for s in sh[i:i + 8]]
    p = f'{OUT}/req_img_{i // 8 + 1:02d}.json'
    json.dump({'model': MODEL, 'display_name': f'canopy-dot1-img-{i // 8 + 1}', 'requests': reqs}, open(p, 'w'))
    files.append(p)
print(len(sh), 'tờ ->', len(files), 'file yêu cầu')
