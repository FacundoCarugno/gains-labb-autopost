"""Renueva el token de larga duracion de Instagram (refresh_access_token). Nunca imprime el token.
Si Meta devuelve un token distinto al guardado, el secreto de GitHub habria que actualizarlo a mano: falla a proposito."""
import os, sys, hashlib, datetime
sys.path.insert(0, os.path.dirname(__file__))
from igapi import IG, ApiError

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
    print(line); open("logs/token.log", "a").write(line + "\n")
    if not same: return 3
    if days < 20: print("Vencimiento menor a 20 dias tras renovar: revisar"); return 4
    return 0

if __name__ == "__main__":
    sys.exit(main())
