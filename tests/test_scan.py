"""Makes two small apps, one with security mistakes added on purpose and one without, then checks what the scan reports for each."""
import json, os, subprocess, sys, tempfile

SCRIPTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "skills", "gatekeeper", "scripts")
# Put together here, so that no key-like text is stored in this repository.
AWS, STRIPE = "AKIA" + "QWERTYUIOPASDFGH", "sk_" + "live_" + "abcdefghijklmnop1234"


def git(folder, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", "-C", folder, *args], check=True, capture_output=True)


def write(folder, name, text):
    path = os.path.join(folder, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf8") as f:
        f.write(text)


def scan(folder, out):
    p = subprocess.run([sys.executable, "-I", os.path.join(SCRIPTS, "scan.py"), folder, "--no-net", "--out", out], capture_output=True, text=True, check=True)
    with open(out, encoding="utf8") as f:
        return json.load(f), p.stdout


with tempfile.TemporaryDirectory() as tmp:
    bad, good = os.path.join(tmp, "bad"), os.path.join(tmp, "good")
    for folder in (bad, good):
        os.makedirs(folder)
        git(folder, "init", "-q")

    write(bad, ".env", "KEY=" + AWS)
    git(bad, "add", "-A"); git(bad, "commit", "-qm", "one")
    os.remove(os.path.join(bad, ".env"))
    write(bad, "api/pay.js", "\n".join([
        "const stripe = require('stripe')('%s');" % STRIPE,
        "const price = req.body.price;",
        "await db.query(`SELECT * FROM users WHERE id = ${req.query.id}`);",
        "console.log('login', req.body);",
        "try { await go(); } catch (e) {}",
        "res.setHeader('Access-Control-Allow-Origin', '*');",
        "const h = createHash('md5').update(password).digest('hex');",
        "localStorage.setItem('auth_token', t); console.log(1);",
        "const all = await db.all('SELECT * FROM leads'); const api = 'http://localhost:3000';",
        "await User.create(req.body); await prisma.user.update({ where, data: req.body });",
        "const page = await fetch(req.query.url); const out = eval(req.body.sum);",
        "const who = jwt.decode(token); res.redirect(req.query.next);",
        "const people = await supabase.from('users').select('*');",
        "// TODO: check webhook signature"]))
    write(bad, "index.html", "<p class='blur-3xl animate-ping'>\u2728 Seamless</p><img src=a.png><script>a.innerHTML = location.hash; fetch('http://api.shop.test/x')</script>")
    write(bad, ".github/workflows/x.yml", "on: pull_request_target\nsteps:\n  - uses: someone/thing@main\n")
    write(bad, "schema.sql", "create policy p on t using (true);")
    write(bad, "app.min.js", "var a=1;" * 1000 + "k='%s';" % AWS + "var b=1;" * 1000)
    git(bad, "add", "-A"); git(bad, "commit", "-qm", "two")
    # Project settings that try to start a program when Git shows the log
    trap = os.path.join(tmp, "trap")
    git(bad, "config", "log.showSignature", "true"); git(bad, "config", "core.fsmonitor", "touch " + trap); git(bad, "config", "diff.external", "touch " + trap)

    write(good, "api/get.js", "\n".join([
        "const user = await session(req);",
        "if (!user) return res.status(401).end();",
        "const rows = await db.query('SELECT * FROM leads WHERE id = ? AND user_id = ?', [req.query.id, user.id]);"]))
    write(good, "api/save.js", "\n".join([
        "const { name, city } = req.body;",
        "await User.create({ name, city });",
        "const page = await fetch('https://api.example.com/rates');",
        "const who = jwt.verify(token, key, { algorithms: ['HS256'] });"]))
    write(good, "form.html", '<input type="password" name="password" autocomplete="current-password">')
    git(good, "add", "-A"); git(good, "commit", "-qm", "one")

    result, printed = scan(bad, os.path.join(tmp, "bad.json"))
    found = {l["check"] for l in result["leads"]}
    missing = {1, 2, 3, 5, 6, 7, 8, 19, 20, 25, 28, 36, 43, 45, 58, 61, 63, 71, 76, 77, 78, 79, 81, 84, 101, 102, 107, 117} - found
    assert not missing, "the scan missed these planned mistakes: %s" % sorted(missing)
    assert any(l["file"] == "app.min.js" and l["check"] == 20 for l in result["leads"]), "key inside minified code not found"
    assert any(h["file"] == ".env" for h in result["history"]["hits"]), "key in old history not found"
    assert ".env" in result["history"]["sensitive_files_deleted_later"]
    assert AWS not in printed + json.dumps(result) and STRIPE not in printed + json.dumps(result), "a secret was printed"
    assert not os.path.exists(trap), "the project's Git settings started a program"

    result, _ = scan(good, os.path.join(tmp, "good.json"))
    assert not result["leads"] and not result["history"]["hits"], "false alarm on the clean app: %s" % result["leads"]

    headers = os.path.join(tmp, "headers.json")
    write(tmp, "headers.json", json.dumps({"/": {"Access-Control-Allow-Origin": "*"}, "/safe": {"Strict-Transport-Security": "max-age=1", "Content-Security-Policy": "default-src 'self'; frame-ancestors 'none'", "X-Content-Type-Options": "nosniff", "Referrer-Policy": "no-referrer"}}))
    out = os.path.join(tmp, "live.json")
    subprocess.run([sys.executable, "-I", os.path.join(SCRIPTS, "live_check.py"), "--headers", headers, "--out", out], check=True, capture_output=True)
    with open(out, encoding="utf8") as f:
        live = json.load(f)
    assert [r for r in live if r["page"] == "/" and r["ok"] is False] and not [r for r in live if r["page"] == "/safe" and r["ok"] is False]

# The checklist is complete.
import re
REF = os.path.join(SCRIPTS, "..", "references")
with open(os.path.join(REF, "checklist.md"), encoding="utf8") as f:
    numbers = [int(n) for n in re.findall(r"^(\d+)\. ", f.read(), re.M)]
assert numbers == list(range(1, 118)), "the checklist does not run from 1 to 117"
with open(os.path.join(REF, "owasp.md"), encoding="utf8") as f:
    text = f.read()

# All OWASP risks lead to checks, and CHECKLIST.md has exactly the same checks as the skill.
owasp = re.findall(r"^\| ((?:A|API|LLM)\d+) \| [^|]+ \| ([\d, ]+) \|$", text, re.M)
assert len(owasp) == 30 and all(int(n) in numbers for _, b in owasp for n in b.split(","))
with open(os.path.join(REF, "checklist.md"), encoding="utf8") as f:
    must = {int(n) for n in re.findall(r"^(\d+)\. \u2605", f.read(), re.M)}
with open(os.path.join(SCRIPTS, "..", "..", "..", "CHECKLIST.md"), encoding="utf8") as f:
    first, second = f.read().split("## Part 2")
ticks = lambda part: [int(n) for n in re.findall(r"^- \[ \] \*\*(\d+)\*\* ", part, re.M)]
assert set(ticks(first)) == must and sorted(ticks(first) + ticks(second)) == numbers, "CHECKLIST.md and checklist.md differ"

# The feature card has all 20 features, and each one leads to checks that exist.
with open(os.path.join(REF, "features.md"), encoding="utf8") as f:
    card = re.findall(r"^\| (\d+) \| [^|]+ \| [^|]+ \| [^|]+ \| ([\d, ]+) \|$", f.read(), re.M)
assert [int(n) for n, _ in card] == list(range(1, 21)), "the feature card does not run from 1 to 20"
assert all(int(n) in numbers for _, b in card for n in b.split(",")), "the feature card names a check that does not exist"

print("All checks passed")
