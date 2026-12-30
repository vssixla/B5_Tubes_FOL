"""Pemuatan KB eksternal, isolasi proses, serta validasi query baca-saja."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
KB = ROOT / 'prolog_kb.pl'
FAULTS = {'F01', 'F06', 'F08', 'F09', 'F11'}
TOKEN = re.compile(r'[A-Za-z_][A-Za-z_0-9]*|\d+(?:\.\d+)?|[(),]')


def inventory():
    """Baca fakta dan aturan dari file asli; bukan menghitung angka tetap."""
    facts, rules = {}, {}
    current = None
    for line in KB.read_text(encoding='utf-8').splitlines():
        m = re.search(r'% (F\d+)$', line)
        if m:
            facts[m[1]] = line.split('%', 1)[0].strip()
        m = re.match(r'% Rule (\d+)', line)
        if m:
            current = f'R{int(m[1]):02d}'
        elif current and ':-' in line and not line.startswith('%'):
            rules[current] = line.strip()
            current = None
    return facts, rules


def signature(term):
    """Aritas tingkat luar; struktur seperti lokasi/2 tetap satu argumen."""
    name, tail = term.split('(', 1)
    depth = 0
    n = 1
    for c in tail:
        if c == '(':
            depth += 1
        elif c == ')':
            if depth == 0:
                break
            depth -= 1
        elif c == ',' and depth == 0:
            n += 1
    return name.strip(), n


def validate(query):
    """Hanya satu predikat KB, dengan term atom/angka/variabel/struktur."""
    q = query.strip().removesuffix('.').strip()
    if not q or len(q) > 500:
        raise ValueError('Query kosong atau terlalu panjang.')
    tokens = TOKEN.findall(q)
    if ''.join(tokens) != re.sub(r'\s+', '', q):
        raise ValueError('Gunakan satu predikat KB tanpa operator atau perintah Prolog.')
    if len(tokens) > 150:
        raise ValueError('Query terlalu kompleks.')
    pos = 0
    def term(level=0):
        nonlocal pos
        if level > 10 or pos >= len(tokens):
            raise ValueError('Term tidak lengkap atau terlalu kompleks.')
        name = tokens[pos]
        if not re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*|\d+(?:\.\d+)?', name):
            raise ValueError('Term tidak valid.')
        pos += 1
        args = []
        if pos < len(tokens) and tokens[pos] == '(':
            if not name[0].islower():
                raise ValueError('Nama predikat/fungtor harus huruf kecil.')
            pos += 1
            args.append(term(level+1))
            while pos < len(tokens) and tokens[pos] == ',':
                pos += 1
                args.append(term(level+1))
            if pos >= len(tokens) or tokens[pos] != ')':
                raise ValueError('Kurung query tidak lengkap.')
            pos += 1
        return name, args
    name, args = term()
    facts, rules = inventory()
    allowed = {signature(t.split(':-')[0]) for t in [*facts.values(), *rules.values()]}
    if pos != len(tokens) or (name, len(args)) not in allowed:
        raise ValueError('Predikat atau aritas tidak sesuai dengan KB.')
    return q


def run_many(queries, active):
    """Setiap batch menggunakan proses SWI-Prolog baru, terisolasi antarsesi."""
    facts, rules = inventory()
    queries = [validate(q) for q in queries]
    active = set(active)
    if not active <= FAULTS:
        raise ValueError('ID fakta skenario tidak dikenal.')
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'scenario.pl'
        # Deklarasi dynamic menjaga predikat tetap terdefinisi saat fakta kosong.
        signatures = sorted({signature(t) for t in facts.values()})
        lines = [f':- dynamic {n}/{a}.' for n, a in signatures]
        lines += [v for k,v in facts.items() if k not in FAULTS or k in active]
        lines += list(rules.values())
        path.write_text('\n'.join(lines)+'\n', encoding='utf-8')
        request = json.dumps({'kb': str(path), 'queries': queries})
        proc = subprocess.run([sys.executable, str(ROOT/'inference_engine.py'), '--worker'], input=request, capture_output=True, text=True, encoding='utf-8', timeout=30)
        if proc.returncode:
            raise RuntimeError(proc.stderr.strip() or 'Proses Prolog gagal.')
        return json.loads(proc.stdout)


def worker():
    """Worker tidak menyimpan hasil dan hanya memuat KB untuk satu batch."""
    from pyswip import Prolog
    req = json.load(sys.stdin)
    prolog = Prolog()
    kb_path = req["kb"].replace("\\", "/")
    kb_path = kb_path.replace("'", "''")
    list(prolog.query(f"consult('{kb_path}')"))
    out = []
    for query in req['queries']:
        try:
            result = list(prolog.query(query, maxresult=100))
            out.append({'status': 'VALID' if result else 'TIDAK VALID', 'bindings': result})
        except Exception as exc:
            out.append({'status': 'ERROR', 'error': str(exc), 'bindings': []})
    print(json.dumps(out, default=str))


if __name__ == '__main__':
    worker()
