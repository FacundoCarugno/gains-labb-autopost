"""Renueva el token de larga duracion de Instagram (refresh_access_token). Nunca imprime el token.
Si Meta devuelve un token distinto al guardado, el secreto de GitHub habria que actualizarlo a mano: falla a proposito."""
import os, sys, hashlib, datetime
sys.path.insert(0, os.path.dirname(__file__))
from igapi import IG, ApiError

def update_secret(pat, repo, name, value):
    import json, base64, urllib.request
    from nacl import encoding, public
    h = {"Authorization": f"Bearer {pat}", "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    def call(method, path, body=None):
        req = urllib.request.Request("https://api.github.com" + path, method=method, headers=h, data=json.dumps(body).encode() if body else None)
        with urllib.request.urlopen(req, timeout=30) as r: return json.loads(r.read().decode() or "{}")
    k = call("GET", f"/repos/{repo}/actions/secrets/public-key")
    pk = public.PublicKey(k["key"].encode(), encoding.Base64Encoder())
    enc = base64.b64encode(public.SealedBox(pk).encrypt(value.encode())).decode()
    call("PUT", f"/repos/{repo}/actions/secrets/{name}", {"encrypted_value": enc, "key_id": k["key_id"]})

def main():
    tok, igid = os.environ.get("IG_ACCESS_TOKEN"), os.environ.get("IG_USER_ID")
    if not tok or not igid:
        print("FALTAN secretos IG_ACCESS_TOKEN / IG_USER_ID"); return 1
    ig = IG(tok, igid)
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).isoformat(timespec="seconds")
    try:
        r = ig.refresh_token()
    except ApiError as e:
        line = f"{now} ERROR renovando token: {e}"; print(line); open("logs/token.log", "a").write(line + "\n"); return 2
    new = r.get("access_token", "")
    exp = int(r.get("expires_in", 0))
    days = exp // 86400
    same = hashlib.sha256(new.encode()).hexdigest() == hashlib.sha256(tok.encode()).hexdigest()
    line = f"{now} token renovado: vence en {days} dias; {'mismo token (no hay que cambiar el secreto)' if same else 'TOKEN DISTINTO: actualizar IG_ACCESS_TOKEN a mano'}"
    if not same:
        pat = os.environ.get("GH_PAT"); repo = os.environ.get("GITHUB_REPOSITORY")
        if pat and repo:
            try:
                update_secret(pat, repo, "IG_ACCESS_TOKEN", new)
                line = f"{now} token renovado ({days} dias) y secreto IG_ACCESS_TOKEN actualizado automaticamente"
                print(line); open("logs/token.log", "a").write(line + "\n"); return 0
            except Exception as e:
                line += f" | no se pudo actualizar el secreto solo: {type(e).__name__}"
        else:
            line += " | falta el secreto GH_PAT para actualizarlo solo"
        print(line); open("logs/token.log", "a").write(line + "\n"); return 3
    print(line); open("logs/token.log", "a").write(line + "\n")
    if days < 20: print("Vencimiento menor a 20 dias tras renovar: revisar"); return 4
    return 0

if __name__ == "__main__":
    sys.exit(main())
