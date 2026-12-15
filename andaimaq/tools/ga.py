# uso: ga.py <método> <url> [corpo.json] — chama APIs do Google Analytics com a conta de serviço (escopo só leitura)
import json, sys, time, urllib.request, urllib.parse, jwt, os
SA = os.path.join(os.path.dirname(__file__), '..', 'gsc', 'sa.json')
TOK = os.path.join(os.path.dirname(__file__), '..', 'gsc', 'token-ga.json')
def token():
    try:
        t = json.load(open(TOK))
        if t['exp'] > time.time() + 60: return t['access_token']
    except Exception: pass
    k = json.loads(os.environ['GA_SA_JSON']) if os.environ.get('GA_SA_JSON') else json.load(open(SA)); now = int(time.time())
    a = jwt.encode({'iss': k['client_email'], 'scope': 'https://www.googleapis.com/auth/analytics.readonly', 'aud': k['token_uri'], 'iat': now, 'exp': now + 3600}, k['private_key'], algorithm='RS256')
    r = json.load(urllib.request.urlopen(urllib.request.Request(k['token_uri'], data=urllib.parse.urlencode({'grant_type': 'urn:ietf:params:oauth:grant-type:jwt-bearer', 'assertion': a}).encode())))
    json.dump({'access_token': r['access_token'], 'exp': now + r.get('expires_in', 3600)}, open(TOK, 'w')); os.chmod(TOK, 0o600)
    return r['access_token']
def call(method, url, body=None):
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None, headers={'Authorization': 'Bearer ' + token(), 'Content-Type': 'application/json'})
    try: return json.load(urllib.request.urlopen(req))
    except urllib.error.HTTPError as e: return {'erro': e.code, 'detalhe': e.read().decode()[:500]}
if __name__ == '__main__':
    m, u = sys.argv[1:3]; b = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
    print(json.dumps(call(m, u, b), ensure_ascii=False, indent=1))
