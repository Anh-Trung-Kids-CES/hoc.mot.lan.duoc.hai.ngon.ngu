"""Dùng chung cho các script Gemini. Khoá chỉ đọc từ biến môi trường GEMINI_API_KEY, không in, không ghi file."""
import os, sys, json, base64, urllib.request, urllib.error
BASE = 'https://generativelanguage.googleapis.com/v1beta'
def key():
    k = os.environ.get('GEMINI_API_KEY', '').strip()
    if not k: sys.exit('Chưa có GEMINI_API_KEY trong môi trường. Dừng, không gọi API.')
    return k
def call(method, path, body=None, timeout=300):
    url = path if path.startswith('http') else f'{BASE}/{path.lstrip("/")}'
    data = None if body is None else json.dumps(body).encode('utf-8')
    req = urllib.request.Request(url, data=data, method=method, headers={'x-goog-api-key': key(), 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r: return json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        msg = e.read().decode('utf-8', 'replace')[:600]
        if e.code == 402 or 'prepayment' in msg.lower() or 'depleted' in msg.lower():
            sys.exit('HẾT TIỀN (402 / credits depleted). Dừng ngay, báo chị. ' + msg)
        raise RuntimeError(f'HTTP {e.code}: {msg}')
def find_key(obj, name):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == name: return v
            r = find_key(v, name)
            if r is not None: return r
    elif isinstance(obj, list):
        for v in obj:
            r = find_key(v, name)
            if r is not None: return r
    return None
