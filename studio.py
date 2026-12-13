"""StructSQL Studio : interface web locale. Lancer : python studio.py"""
import importlib, json, shutil, subprocess, sys, tempfile, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
try:
    importlib.import_module("src.AST.nodes")
except ModuleNotFoundError:  # dossier nommé "ast" alors que le code importe "AST"
    sys.modules["src.AST"] = importlib.import_module("src.ast")
    sys.modules["src.AST.nodes"] = importlib.import_module("src.ast.nodes")

from src.lexer.lexer import Lexer
from src.parser.parser import Parser
from src.AST.nodes import ASTBuilder
from src.semantic.analyser import Analyzer
from src.codegen.c_generator import CGenerator
from src.diagnostics.errors import Diagnostic

PHASES = ["lex", "syn", "sem", "gen", "run"]


def execute(code):
    cc = shutil.which("gcc") or shutil.which("clang")
    if not cc:
        raise RuntimeError("Aucun compilateur C trouvé. Installez GCC (MinGW sous Windows) et ajoutez-le au PATH.")
    runtime = ROOT / "src" / "runtime"
    with tempfile.TemporaryDirectory() as tmp:  # les .dat repartent de zéro
        c, exe = Path(tmp, "RUN.c"), Path(tmp, "run.exe")
        c.write_text(code, encoding="utf-8")
        build = subprocess.run([cc, str(c), str(runtime / "runtime.c"), "-I", str(runtime), "-o", str(exe)],
                               capture_output=True, text=True, errors="replace", timeout=30)
        if build.returncode:
            raise RuntimeError("Échec de la compilation C :\n" + build.stderr)
        r = subprocess.run([str(exe)], cwd=tmp, capture_output=True, text=True, errors="replace", timeout=10)
        return r.stdout + r.stderr, r.returncode


def analyse(source, phase):
    level, diag = PHASES.index(phase), Diagnostic()
    out = {"ok": False, "failed": "lex", "errors": []}
    try:
        tokens = Lexer(source, diag).tokenize()
        out["tokens"] = [[t.type.name, str(t.value), t.line, t.column] for t in tokens]
        if level >= 1 and not diag.has_errors():
            out["failed"] = "syn"
            matched = Parser(tokens, diag).parse()
        if level >= 2 and not diag.has_errors():
            out["failed"] = "sem"
            tree = ASTBuilder(matched).build()
            Analyzer(tree, diag).analyze()
        if level >= 3 and not diag.has_errors():
            out["failed"] = "gen"
            out["code"] = CGenerator(tree).generate()
            (ROOT / "output").mkdir(exist_ok=True)
            (ROOT / "output" / "RUN.c").write_text(out["code"], encoding="utf-8")
        if level >= 4 and not diag.has_errors():
            out["failed"] = "run"
            out["output"], status = execute(out["code"])
            if status:
                raise RuntimeError(f"Le programme s'est arrêté avec le code {status}.\n{out['output']}")
        out["ok"] = not diag.has_errors()
    except Exception as e:
        out["errors"].append({"message": str(e), "line": None, "column": None})
    out["errors"] += [{"message": f"{e.error_type.value} : {e.message}", "line": e.line, "column": e.column}
                      for e in diag.errors]
    return out


class Handler(BaseHTTPRequestHandler):
    def send(self, body, kind):
        self.send_response(200)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.send((ROOT / "studio.html").read_bytes(), "text/html")

    def do_POST(self):
        # refuse les requêtes venant d'autres sites (le serveur exécute du code)
        if (self.headers.get("Host", "").split(":")[0] not in ("127.0.0.1", "localhost")
                or self.headers.get("Content-Type") != "application/json"):
            return self.send_error(403)
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.send(json.dumps(analyse(data["source"], data["phase"])).encode(), "application/json")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    print("StructSQL Studio : http://127.0.0.1:8765  (Ctrl+C pour arrêter)")
    webbrowser.open("http://127.0.0.1:8765")
    server.serve_forever()
