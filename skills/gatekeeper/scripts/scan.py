#!/usr/bin/env python3
"""Gatekeeper scan. Reads a project folder and lists leads for the 117 checks. It never changes the project.

Usage: python3 -I scan.py <folder> [--out scan.json] [--no-net]
Package names and versions are looked up at npm, PyPI, NuGet and osv.dev. --no-net keeps them private. Code is never sent.
Secrets are masked. A lead is a place to look, not a proven problem.
"""
import argparse, json, os, re, subprocess, sys, urllib.error, urllib.parse, urllib.request

SKIP = {".git", "node_modules", "bin", "obj", "dist", "build", ".next", ".vercel", "venv", ".venv", "__pycache__", "vendor", "target", "coverage", ".gradle", "Pods"}
TEXT = {".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".html", ".htm", ".css", ".py", ".rb", ".php", ".go", ".java", ".kt", ".cs", ".razor", ".cshtml", ".xaml", ".swift", ".dart", ".rs", ".sql", ".prisma", ".json", ".yml", ".yaml", ".toml", ".ini", ".cfg", ".conf", ".env", ".sh", ".ps1", ".bat", ".nsi", ".md", ".txt", ".xml", ".csproj", ".gradle", ".tf", ".rules"}
CODE = TEXT - {".md", ".txt", ".css", ".xml", ".json"}
MAX = 1_500_000

SECRETS = [
    ("private key", r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY"),
    ("AWS key", r"\bAKIA[0-9A-Z]{16}\b"),
    ("Google API key", r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    ("GitHub token", r"\bgh[pousr]_[A-Za-z0-9]{36,}\b|\bgithub_pat_[A-Za-z0-9_]{50,}\b"),
    ("OpenAI or Anthropic key", r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_\-]{20,}\b"),
    ("Stripe key", r"\b[rs]k_live_[A-Za-z0-9]{16,}\b"),
    ("Razorpay key", r"\brzp_live_[A-Za-z0-9]{10,}\b"),
    ("Slack token", r"\bxox[abprs]-[A-Za-z0-9\-]{10,}\b"),
    ("Meta access token", r"\bEAA[A-Za-z0-9]{60,}\b"),
    ("SendGrid key", r"\bSG\.[A-Za-z0-9_\-]{16,}\.[A-Za-z0-9_\-]{16,}\b"),
    ("login token (JWT)", r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    ("database address with password", r"\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis|libsql)://[^\s:@/'\"]+:[^\s@'\"]{4,}@"),
    ("hard-coded password or key", r"(?i)(?:password|passwd|secret|api_?key|auth_?token|access_?token)['\"]?\s*[:=]\s*['\"][^'\"\s]{8,}['\"]"),
    ("value in a settings file", r"^[A-Z0-9_]*(?:PASSWORD|SECRET|TOKEN|API_?KEY|PRIVATE_?KEY)[A-Z0-9_]*=[^\s'\"$]{8,}\s*$"),
]
FAKE = re.compile(r"(?i)xxx|example|placeholder|your[_-]|changeme|dummy|<[a-z_ -]+>|\$\{|process\.env|\*{4}|autocomplete|new-password|current-password")

PAGES = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".razor", ".cshtml"}
# check number, extensions (None = all code), pattern, what to look at
PATTERNS = [
    (1, {".sql"}, r"(?i)using\s*\(\s*true\s*\)|disable row level security", "rule that lets everyone in"),
    (1, {".rules", ".json"}, r"allow (?:read|write)[^;]*:\s*if true|\"\.(?:read|write)\"\s*:\s*true", "open database rule"),
    (3, None, r"(?:req|request|ctx|c)\.(?:body|query)\.(?:role|isAdmin|is_admin|userId|user_id|price|amount|total|discount)\b", "server takes this value from the browser"),
    (5, None, r"\.innerHTML\s*[+]?=|insertAdjacentHTML|outerHTML\s*=|dangerouslySetInnerHTML|v-html=|\(MarkupString\)|document\.write\(", "text put into a page as HTML: is it escaped?"),
    (78, None, r"\beval\(|new Function\(|child_process|\bexecSync\(|os\.system\(|shell\s*=\s*True|Process\.Start\(|UseShellExecute", "runs a command or code"),
    (6, None, r"(?i)(?:query|execute|raw|all|run|prepare)\w*\(\s*(?:f[\"']|[\"'`][^\"'`\n]*(?:select|insert|update|delete)\b[^\"'`\n]*(?:\$\{|[\"']\s*\+))", "value glued into SQL"),
    (6, None, r"\$queryRawUnsafe|\$executeRawUnsafe|FromSqlRaw\(|ExecuteSqlRaw\(", "raw SQL helper"),
    (7, None, r"(?i)access-control-allow-origin['\"]?\s*[,:=]\s*['\"]\*|cors\(\s*\)|origin\s*:\s*(?:true|['\"]\*)", "open CORS"),
    (8, None, r"['\"]http://(?!localhost|127\.|0\.0\.0\.0|\[::1\]|www\.w3\.org|schemas\.|purl\.)[^'\"\s]+", "address without HTTPS"),
    (8, None, r"rejectUnauthorized\s*:\s*false|verify\s*=\s*False|ServerCertificateCustomValidationCallback|curl [^\n]*(?:-k\b|--insecure)", "HTTPS check switched off"),
    (10, None, r"(?i)\bdebug\s*[:=]\s*true\b|app\.run\([^)]*debug|UseDeveloperExceptionPage|productionBrowserSourceMaps\s*:\s*true", "debug mode"),
    (16, None, r"multer\(|formidable|UploadFile|IFormFile|InputFile|type=[\"']file[\"']|ZipFile\.|ZipArchive|extractall\(", "takes files from people: check type, size, path"),
    (78, None, r"BinaryFormatter|pickle\.loads?\(|yaml\.load\((?![^)]*Safe)|TypeNameHandling\.(?!None)|DtdProcessing\.Parse", "unsafe file reading"),
    (19, None, r"(?i)webhook", "webhook: is the signature checked?"),
    (21, None, r"(?i)['\"](?:admin|root|user|test|demo)['\"]\s*[,:]\s*['\"](?:admin|root|test|demo|password|123456|admin123)['\"]|skip_?(?:auth|login)|bypass_?auth", "test login or skipped login"),
    (22, None, r"Math\.random\(\)[^\n]*(?:token|code|otp|id)|(?:token|code|otp)[^\n]*Math\.random\(\)|\bnew Random\(\)[^\n]*(?:token|code|otp)", "guessable code or token"),
    (25, None, r"\b(?:TODO|FIXME|HACK|NotImplementedException|NotImplementedError)\b|(?i:\b(?:not implemented|mock data|dummy data|lorem ipsum)\b)", "unfinished part"),
    (25, None, r"catch\s*(?:\([^)]*\))?\s*\{\s*\}|except[^\n]*:\s*\n\s*pass\b", "error swallowed without a word"),
    (25, None, r"G-XXXXXXXXXX|UA-XXXX|YOUR_[A-Z_]+|REPLACE_ME", "setting was never filled in"),
    (2, None, r"(?i)\bjwt\.decode\(|algorithms?['\"]?\s*[:=]\s*\[?\s*['\"]none['\"]|verify_signature['\"]?\s*:\s*False", "login token read: is it verified too?"),
    (76, None, r"(?i)(?:fetch|axios(?:\.\w+)?|got|request|urlopen|requests\.\w+|httpx\.\w+|GetAsync)\(\s*(?:await\s+)?(?:req|request|ctx|c)\.(?:body|query|params|args|form|json|GET|POST)", "server fetches an address from the request"),
    (77, None, r"(?i)\b(?:create|update|insert|insertOne|updateOne|save|findByIdAndUpdate|set|values)\([^)\n]{0,60}\breq(?:uest)?\.(?:body|json)\s*[,)}]|\.\.\.\s*req(?:uest)?\.body\b|\bdata\s*:\s*req(?:uest)?\.body\b|Object\.assign\([^)\n]*req\.body\s*\)|\*\*\s*request\.(?:json|form|data|POST)", "whole request saved as it came"),
    (79, None, r"\.select\(\s*(?:['\"]\*['\"])?\s*\)", "all fields are read: are all of them sent out?"),
    (81, None, r"(?i)(?:redirect|location\.href\s*=|location\.assign)\(?\s*(?:\d+\s*,\s*)?(?:req|request|ctx|c|searchParams|params)\.(?:query|body|params|get|args)", "sends people to an address from the link"),
    (84, {".yml", ".yaml"}, r"pull_request_target|uses:\s*[\w.-]+/[\w./-]+@(?:main|master)\b", "build step that strangers could influence"),
    (84, {".html", ".htm", ".sh", ".yml", ".yaml"}, r"<script\b(?![^>]*\bintegrity=)[^>]*\bsrc=[\"'](?:https?:)?//[^>]*>|curl [^\n|]*\|\s*(?:sudo\s+)?(?:ba)?sh\b", "code loaded from outside without a fixed version"),
    (101, PAGES, r"\u2728|\bSparkles\b", "sparkles"),
    (102, PAGES, r"\bblur-(?:2xl|3xl)\b|filter:\s*blur\((?:[4-9]\d|\d{3,})px", "glowing blob?"),
    (107, PAGES, r"\banimate-(?:ping|pulse)\b", "blinking element: does it show a real status?"),
    (117, PAGES, r"(?i)\b(?:seamless(?:ly)?|effortless(?:ly)?|supercharge)\b", "empty marketing word"),
    (43, None, r"(?i)(?:md5|sha1|sha256)\W{0,4}[^\n]{0,40}passw|passw[^\n]{0,40}createHash\(\s*['\"](?:md5|sha1|sha256)|createHash\(\s*['\"](?:md5|sha1|sha256)['\"]\s*\)[^\n]{0,40}passw", "password with a fast hash"),
    (45, None, r"(?i)httpOnly\s*[:=]\s*false|secure\s*:\s*false|sameSite\s*[:=]\s*['\"]none", "weak cookie setting"),
    (45, None, r"(?i)localStorage\.setItem\(\s*['\"][^'\"]*(?:token|jwt|session|auth)", "login token kept in localStorage"),
    (58, {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".razor", ".cshtml"}, r"<img\b(?![^>]*\balt\s*=)[^>]*>", "picture without a description"),
    (61, None, r"https?://(?:localhost|127\.0\.0\.1)(?::\d+)?", "address of a developer's own computer"),
    (63, {".js", ".mjs", ".jsx", ".ts", ".tsx", ".vue", ".svelte"}, r"\bconsole\.(?:log|debug)\(|\bdebugger\b", "debug output"),
    (71, None, r"(?i)[\"'`]\s*select\s+\*\s+from\s+\w+\s*;?\s*[\"'`]", "reads a whole table: is there a limit?"),
    (32, None, r"(?i)openai|anthropic|generativeai|@ai-sdk|langchain|gemini-", "uses AI: checks 30 and 32 to 34 apply"),
    (28, None, r"(?i)razorpay|stripe|cashfree|phonepe|paytm|payu", "takes payments: checks 28 and 29 apply"),
    (36, None, r"(?i)(?:console\.\w+|print|logger?\.\w+|Log\w*\.\w+)\([^)\n]*(?:password|token|secret|otp|phone|email|aadhaar|req\.body)", "personal data or secret in a log"),
]
SENSITIVE_FILES = [
    (20, r"(?:^|/)\.env(?!\.example|\.sample|\.template)(?:\.[\w]+)?$", "environment file in the project"),
    (20, r"\.(?:pem|key|p12|pfx|jks|keystore)$|(?:^|/)id_rsa|service-?account[^/]*\.json$|credentials\.json$", "key or credentials file"),
    (35, r"\.(?:sqlite3?|db|dump|bak)$|backup[^/]*\.sql$", "database copy"),
    (36, r"\.(?:xlsx?|csv)$", "spreadsheet: real people's data?"),
    (36, r"\.log$", "log file"),
]


def git(root, *args, limit=None):
    try:
        # The project's own Git settings could start a program. These switch that off.
        safe = ["-c", "core.fsmonitor=", "-c", "core.hooksPath=/dev/null", "-c", "log.showSignature=false", "-c", "protocol.allow=never"]
        p = subprocess.run(["git", *safe, "-C", root, *args], capture_output=True, timeout=300, env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"})
        out = p.stdout.decode("utf8", "replace")
        return (out[:limit] if limit else out) if p.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def files(root):
    for folder, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        for n in sorted(names):
            p = os.path.join(folder, n)
            if not os.path.islink(p):
                yield os.path.relpath(p, root).replace(os.sep, "/"), p


def mask(s):
    s = s.strip()
    return s[:4] + "…(%d characters)" % len(s)


def secret_hits(line):
    for kind, rx in SECRETS:
        for m in re.finditer(rx, line):
            value = m.group(0)
            if FAKE.search(value):
                continue
            quoted = re.search(r"[:=]\s*['\"]([^'\"]+)['\"]", value) if kind.startswith("hard-coded") else None
            yield kind, mask(quoted.group(1) if quoted else value)
            break


def pieces(line, size=4000, overlap=300):
    """Cuts very long lines, such as minified browser files, so that none is skipped and none takes too long."""
    if len(line) <= size:
        return [line]
    return [line[i:i + size] for i in range(0, len(line), size - overlap)]


def plain(text):
    """File names come from the project. Control characters in them must not reach the terminal."""
    return re.sub(r"[\x00-\x1f\x7f-\x9f]", "?", str(text))


def scan_history(root):
    """Every line ever added, on every branch."""
    if git(root, "rev-parse", "--git-dir") is None:
        return {"checked": False, "why": "not a Git repository"}
    shallow = (git(root, "rev-parse", "--is-shallow-repository") or "").strip() == "true"
    count = int((git(root, "rev-list", "--all", "--count") or "0").strip() or 0)
    log = git(root, "log", "--all", "-p", "--no-color", "--no-ext-diff", "--no-textconv", "--unified=0", "--format=@@commit %h %cs") or ""
    hits, seen, commit, name = [], set(), "", ""
    for line in log.splitlines():
        if line.startswith("@@commit "):
            commit = line[9:]
        elif line.startswith("+++ "):
            name = line[6:]
        elif line.startswith("+"):
            for kind, value in (h for part in pieces(line[1:]) for h in secret_hits(part)):
                if (kind, value, name) not in seen:
                    seen.add((kind, value, name))
                    hits.append({"check": 20, "kind": kind, "value": value, "file": name, "commit": commit})
    gone = git(root, "log", "--all", "--diff-filter=D", "--name-only", "--format=") or ""
    removed = sorted({f for f in gone.splitlines() if f and any(re.search(rx, f) for _, rx, _ in SENSITIVE_FILES)})
    return {"checked": not shallow, "why": "shallow clone, fetch the full history" if shallow else "", "commits": count, "hits": hits, "sensitive_files_deleted_later": removed[:60]}


def get(url, data=None):
    req = urllib.request.Request(url, data=data, headers={"User-Agent": "gatekeeper-check", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)


def packages(root, listing):
    found = []
    for rel, path in listing:
        base = os.path.basename(rel)
        try:
            text = open(path, encoding="utf8", errors="replace").read(MAX) if base == "package.json" or re.match(r"requirements.*\.txt$", base) or base.endswith(".csproj") else ""
        except OSError:
            continue
        if base == "package.json":
            try:
                j = json.loads(text)
            except ValueError:
                continue
            for group in ("dependencies", "devDependencies"):
                found += [("npm", n, str(v), rel) for n, v in (j.get(group) or {}).items()]
        elif base.endswith(".csproj"):
            found += [("nuget", n, v, rel) for n, v in re.findall(r'<PackageReference\s+Include="([^"]+)"\s+Version="([^"]+)"', text)]
        elif text:
            for line in text.splitlines():
                m = re.match(r"\s*([A-Za-z0-9_.\-]+)(?:\[[^\]]*\])?\s*(==\s*[^\s;#]+)?", line)
                if m and not line.strip().startswith(("#", "-")):
                    found.append(("pypi", m.group(1), (m.group(2) or "").replace("==", "").strip(), rel))
    return found


def check_packages(found, net):
    where = {"npm": "https://registry.npmjs.org/%s", "pypi": "https://pypi.org/pypi/%s/json", "nuget": "https://api.nuget.org/v3-flatcontainer/%s/index.json"}
    eco = {"npm": "npm", "pypi": "PyPI", "nuget": "NuGet"}
    out, unreachable = [], set()
    for kind, name, version, rel in sorted(set(found)):
        item = {"kind": kind, "name": name, "version": version, "file": rel, "exists": None, "holes": None}
        if net and kind not in unreachable and not re.match(r"(?:file|link|workspace|git|https?):", version):
            try:
                j = get(where[kind] % urllib.parse.quote(name.lower() if kind == "nuget" else name, safe="@"))
                item["exists"] = True
                item["first_published"] = ((j.get("time") or {}).get("created") or "")[:10] if kind == "npm" else ""
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    item["exists"] = False
                else:
                    unreachable.add(kind)
            except (OSError, ValueError):
                unreachable.add(kind)
        exact = re.fullmatch(r"\d[\w.\-+]*", version or "")
        if net and exact and "osv" not in unreachable:
            try:
                j = get("https://api.osv.dev/v1/query", json.dumps({"version": version, "package": {"name": name, "ecosystem": eco[kind]}}).encode())
                item["holes"] = [v.get("id") for v in j.get("vulns", [])]
            except (OSError, ValueError):
                unreachable.add("osv")
        out.append(item)
    return out, sorted(unreachable)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--out")
    ap.add_argument("--no-net", action="store_true")
    a = ap.parse_args()
    root = os.path.abspath(a.folder)
    if not os.path.isdir(root):
        sys.exit("No such folder: " + root)

    listing = list(files(root))
    tracked = set((git(root, "ls-files") or "").splitlines())
    leads, read, skipped, squeezed = [], 0, [], []
    for rel, path in listing:
        for check, rx, note in SENSITIVE_FILES:
            if re.search(rx, rel):
                leads.append({"check": check, "file": rel, "line": 0, "note": note + (" (in Git)" if rel in tracked else " (not in Git)")})
        if re.search(r"\.(?:png|jpe?g|gif|webp|avif|mp4|webm|ttf|otf|woff2?)$", rel, re.I) and os.path.getsize(path) > 500_000:
            leads.append({"check": 68, "file": rel, "line": 0, "note": "big file: is it sent to phones? (%d KB)" % (os.path.getsize(path) // 1024)})
        ext = os.path.splitext(rel)[1].lower() or ("." + os.path.basename(rel).lstrip(".") if os.path.basename(rel).startswith(".env") else "")
        if ext not in TEXT and not ext.startswith(".env"):
            continue
        if os.path.getsize(path) > MAX:
            skipped.append(rel)
            continue
        try:
            text = open(path, encoding="utf8", errors="replace").read()
        except OSError:
            skipped.append(rel)
            continue
        read += 1
        if re.search(r"(?:package-lock|yarn\.lock|pnpm-lock|packages\.lock)", rel):
            continue
        for i, line in enumerate(text.splitlines(), 1):
            for kind, value in sorted({h for part in pieces(line) for h in secret_hits(part)}):
                leads.append({"check": 20, "file": rel, "line": i, "note": kind, "value": value})
        if any(len(line) > 4000 for line in text.splitlines()):
            text = "\n".join(line[:4000] for line in text.splitlines())
            squeezed.append(rel)
        for check, exts, rx, note in PATTERNS:
            if ext not in (exts or CODE):
                continue
            for n, m in enumerate(re.finditer(rx, text)):
                if n >= 40:
                    leads.append({"check": check, "file": rel, "line": 0, "note": note + ": more than 40 places"})
                    break
                leads.append({"check": check, "file": rel, "line": text.count("\n", 0, m.start()) + 1, "note": note})

    names = [r for r, _ in listing]
    has = lambda rx: any(re.search(rx, n) for n in names)
    noted = {l["note"].split(":")[0] for l in leads}
    kinds = [label for label, yes in [
        ("website", has(r"(?:^|/)index\.html$|next\.config|vite\.config")),
        ("server or API", has(r"(?:^|/)api/|server\.(?:js|ts|mjs|py)$|manage\.py$|Controllers?/|(?:^|/)routes?/")),
        ("desktop app", has(r"\.xaml$|electron|tauri\.conf|\.nsi$|\.iss$")),
        ("mobile app", has(r"AndroidManifest\.xml$|Info\.plist$|pubspec\.yaml$")),
        ("database", has(r"\.sql$|schema\.prisma$|firestore\.rules$|(?:^|/)migrations/")),
        ("uses AI", "uses AI" in noted), ("takes payments", "takes payments" in noted),
        ("has tests", has(r"(?:^|/)tests?/|\.test\.|\.spec\.|_test\.")),
        ("automatic checks (CI)", has(r"^\.github/workflows/|^\.gitlab-ci")),
        ("package lockfile", has(r"package-lock\.json$|yarn\.lock$|pnpm-lock|bun\.lock|poetry\.lock$|uv\.lock$|packages\.lock\.json$")),
        ("linter or type check", has(r"eslint|biome\.json|tsconfig\.json$|\.prettierrc|ruff\.toml|mypy\.ini|\.editorconfig$")), ("README", has(r"(?i)^readme")), ("licence notices", has(r"(?i)licen[cs]e|notice"))] if yes]
    pk, unreachable = check_packages(packages(root, listing), not a.no_net)
    result = {"folder": root, "commit": (git(root, "log", "-1", "--format=%h %cs") or "").strip(), "files": len(listing), "text_files_read": read, "too_big_or_unreadable": skipped, "long_lines_cut_for_code_patterns": squeezed,
              "signs": kinds, "leads": sorted(leads, key=lambda l: (l["check"], l["file"], l["line"])), "history": scan_history(root), "packages": pk, "could_not_reach": unreachable}
    if a.out:
        json.dump(result, open(a.out, "w", encoding="utf8"), indent=1, ensure_ascii=False)

    print("Folder %s, version %s, %d files, %d read" % (root, result["commit"] or "unknown", len(listing), read))
    print("Signs:", ", ".join(kinds) or "none")
    print("\nLeads (look at each one before you call it a problem):")
    groups = {}
    for l in result["leads"]:
        groups.setdefault((l["check"], l["note"]), []).append("%s:%s%s" % (plain(l["file"]), l["line"], " " + l["value"] if l.get("value") else ""))
    for (check, note), places in groups.items():
        print("  [%d] %s (%d): %s%s" % (check, note, len(places), ", ".join(places[:6]), " …" if len(places) > 6 else ""))
    h = result["history"]
    print("\nGit history:", "%d commits, %d possible secrets, %d sensitive files deleted later%s" % (h.get("commits", 0), len(h.get("hits", [])), len(h.get("sensitive_files_deleted_later", [])), "" if h["checked"] else " NOT COMPLETE: " + h["why"]) if "commits" in h else h["why"])
    for x in h.get("hits", [])[:20]:
        print("  [20] %s %s in %s, commit %s" % (x["kind"], plain(x["value"]), plain(x["file"]), x["commit"]))
    for f in h.get("sensitive_files_deleted_later", [])[:20]:
        print("  deleted later but still in history:", plain(f))
    print("\nPackages: %d" % len(pk), "| could not reach: " + ", ".join(unreachable) if unreachable else "")
    for p in pk:
        flag = "DOES NOT EXIST" if p["exists"] is False else "holes: " + ", ".join(p["holes"][:5]) if p["holes"] else ""
        if flag or p["exists"] is None:
            print("  [%s] %s %s %s %s" % ("24" if p["exists"] is False else "15", p["kind"], plain(p["name"]), plain(p["version"]), flag or "existence not checked"))
    if skipped:
        print("\nNot read (too big or unreadable):", ", ".join(plain(f) for f in skipped[:10]))
    if squeezed:
        print("These files have very long lines (minified code), so only the start of each line was checked for risky code:", ", ".join(plain(f) for f in squeezed[:10]))


if __name__ == "__main__":
    main()
