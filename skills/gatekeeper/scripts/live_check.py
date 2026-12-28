#!/usr/bin/env python3
"""Gatekeeper live check. Plain page requests only: no logins, no forms, no attack strings.

Usage: python3 -I live_check.py https://site.example [more paths, like /portal/] [--out live.json]
       python3 -I live_check.py --headers headers.json      judge headers that another tool fetched
"""
import argparse, json, re, sys, time, urllib.error, urllib.parse, urllib.request

# Files that must never be public, with a word that proves it is the real file and not a friendly "not found" page.
PRIVATE = [("/.env", "="), ("/.git/HEAD", "ref:"), ("/.git/config", "[core]"), ("/backup.sql", "INSERT"), ("/.vercel/project.json", "projectId"), ("/package.json", '"dependencies"'), ("/phpinfo.php", "PHP Version"), ("/.DS_Store", "Bud1")]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        return None


def fetch(url, follow=True, origin=None):
    req = urllib.request.Request(url, headers={"User-Agent": "gatekeeper-check", **({"Origin": origin} if origin else {})})
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(NoRedirect)
    try:
        r = opener.open(req, timeout=20)
    except urllib.error.HTTPError as e:
        r = e
    return r.status if hasattr(r, "status") else r.code, r.headers, r.read(200_000).decode("utf8", "replace")


def judge(headers, page, body=""):
    h = {k.lower(): v for k, v in headers.items()}
    csp = h.get("content-security-policy", "")
    out = []
    add = lambda check, ok, text: out.append({"check": check, "ok": ok, "page": page, "text": text})
    add(8, "strict-transport-security" in h, "HSTS header (browser always uses HTTPS)")
    add(18, bool(csp), "Content-Security-Policy")
    if csp:
        script = next((d for d in csp.split(";") if d.strip().startswith("script-src")), next((d for d in csp.split(";") if d.strip().startswith("default-src")), ""))
        meta = re.search(r"<meta[^>]+Content-Security-Policy[^>]+script-src([^;>]*)", body, re.I)  # a second policy in the page counts too
        strict = lambda rule: "'unsafe-inline'" not in rule and "*" not in rule.split()
        add(18, strict(script) or bool(meta and strict(meta.group(1))), "Content-Security-Policy blocks unknown scripts (also look for a second policy inside the page)")
    add(18, h.get("x-content-type-options", "").lower() == "nosniff", "X-Content-Type-Options")
    add(18, "frame-ancestors" in csp or "x-frame-options" in h, "cannot be hidden inside another site's page")
    add(18, "referrer-policy" in h, "Referrer-Policy")
    if "x-powered-by" in h:
        add(10, False, "X-Powered-By tells strangers what software runs: " + h["x-powered-by"])
    cred = h.get("access-control-allow-credentials", "").lower() == "true"
    if h.get("access-control-allow-origin") == "*":
        out.append({"check": 7, "ok": None, "page": page, "text": "open CORS: fine for public pages, not for data behind a login"})
    if cred:
        add(7, "gatekeeper.example" not in h.get("access-control-allow-origin", ""), "CORS with credentials only for known sites")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("site", nargs="?")
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--headers", help="JSON file: {page: {header: value}}")
    ap.add_argument("--out")
    a = ap.parse_args()
    results = []
    if a.headers:
        for page, headers in json.load(open(a.headers, encoding="utf8")).items():
            results += judge(headers, page)
    elif a.site:
        u = urllib.parse.urlsplit(a.site if "://" in a.site else "https://" + a.site)
        base = "https://" + u.netloc
        try:
            for path in [u.path or "/", *a.paths]:
                status, headers, body = fetch(base + path, origin="https://gatekeeper.example")
                print("%s -> %s" % (path, status))
                results += judge(headers, path, body)
                for c in headers.get_all("Set-Cookie") or []:
                    low = c.lower()
                    results.append({"check": 8, "ok": "secure" in low and "httponly" in low and "samesite" in low, "page": path, "text": "cookie %s has Secure, HttpOnly, SameSite" % c.split("=")[0]})
                time.sleep(0.5)
        except OSError as e:
            sys.exit("Could not reach the site from here (%s). Fetch the page with another tool and use --headers." % e)
        try:
            status, headers, _ = fetch("http://" + u.netloc + "/", follow=False)
            results.append({"check": 8, "ok": status in (301, 302, 307, 308) and (headers.get("Location") or "").startswith("https://"), "page": "/", "text": "http address redirects to https"})
        except OSError:
            results.append({"check": 8, "ok": None, "page": "/", "text": "http address did not answer"})
        for path, proof in PRIVATE:
            try:
                status, _, body = fetch(base + path)
                bad = status == 200 and proof in body and "<html" not in body[:500].lower()
                results.append({"check": 20, "ok": not bad, "page": path, "text": "private file is not public"})
            except OSError:
                results.append({"check": 20, "ok": None, "page": path, "text": "no answer"})
            time.sleep(0.5)
    else:
        ap.error("give a site, or --headers")
    for r in results:
        print("  [%d] %s %s: %s" % (r["check"], {True: "ok   ", False: "LOOK ", None: "note "}[r["ok"]], r["page"], r["text"]))
    if a.out:
        json.dump(results, open(a.out, "w", encoding="utf8"), indent=1)


if __name__ == "__main__":
    main()
