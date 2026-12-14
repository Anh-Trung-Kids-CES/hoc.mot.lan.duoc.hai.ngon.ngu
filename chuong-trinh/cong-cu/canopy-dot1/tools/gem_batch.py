"""Gửi và lấy lô Gemini (Batch API, rẻ hơn 50%).
  python3 gem_batch.py submit req.json [--max-requests N]   req.json: {"model","display_name","requests":[{"key","contents","generationConfig"}]}
  python3 gem_batch.py fetch batches/XXXX outdir"""
import sys, json, os, base64, wave, argparse
from gem_common import call, find_key
def cmd_submit(args):
    ap = argparse.ArgumentParser(); ap.add_argument('req'); ap.add_argument('--max-requests', type=int, default=20)
    a = ap.parse_args(args); spec = json.load(open(a.req, encoding='utf-8'))
    if len(spec['requests']) > a.max_requests: sys.exit(f'{len(spec["requests"])} yêu cầu > trần {a.max_requests}. Dừng.')
    reqs = [{'request': {'contents': r['contents'], 'generationConfig': r['generationConfig']}, 'metadata': {'key': r['key']}} for r in spec['requests']]
    body = {'batch': {'display_name': spec.get('display_name', 'canopy'), 'input_config': {'requests': {'requests': reqs}}}}
    r = call('POST', f'models/{spec["model"]}:batchGenerateContent', body, timeout=900)
    print('BATCH', r.get('name') or find_key(r, 'name'))
def save_part(part, outdir, key):
    d = part.get('inlineData') or part.get('inline_data')
    if not d: return None
    raw = base64.b64decode(d['data']); mime = d.get('mimeType') or d.get('mime_type', '')
    if mime.startswith('audio/'):
        path = os.path.join(outdir, key + '.wav')
        if raw[:4] == b'RIFF': open(path, 'wb').write(raw)
        else:
            with wave.open(path, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(raw)
    else:
        path = os.path.join(outdir, f'{key}.{"jpg" if "jpeg" in mime else "png"}'); open(path, 'wb').write(raw)
    return path
def parse_results(r, outdir):
    os.makedirs(outdir, exist_ok=True)
    items = find_key(r, 'inlinedResponses') or []
    while isinstance(items, dict): items = find_key(items, 'inlinedResponses') or []
    usage = []; saved = []
    for it in items:
        key = (it.get('metadata') or {}).get('key', f'r{len(saved)}'); resp = it.get('response') or {}
        if it.get('error') or not resp: print('LỖI yêu cầu', key, json.dumps(it.get('error'))[:300]); continue
        usage.append({'key': key, 'usage': resp.get('usageMetadata')}); got = False
        for c in resp.get('candidates', []):
            for p in (c.get('content') or {}).get('parts', []):
                path = save_part(p, outdir, key)
                if path: saved.append(path); got = True
        if not got: print('Không có ảnh/âm thanh cho', key, str(resp)[:200])
    json.dump(usage, open(os.path.join(outdir, 'usage.json'), 'w'), ensure_ascii=False, indent=1)
    return saved
def cmd_fetch(args):
    name, outdir = args[0], args[1]; r = call('GET', name, timeout=900); state = find_key(r, 'state') or ''
    print('state', state)
    if 'SUCCEEDED' not in str(state): print('Chưa xong (hoặc lỗi).', str(r)[:300]); return
    print('Đã lưu', len(parse_results(r, outdir)), 'file vào', outdir)
if __name__ == '__main__':
    cmds = {'submit': cmd_submit, 'fetch': cmd_fetch}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds: sys.exit(__doc__)
    cmds[sys.argv[1]](sys.argv[2:])
