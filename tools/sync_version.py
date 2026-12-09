#!/usr/bin/env python3
"""يولّد أرقام الإصدار في README.md وindex.html من update.json — المصدر الوحيد اللي بيتحدّث مع كل إصدار.

الاستخدام:
  python3 tools/sync_version.py                     # يحدّث README.md وindex.html
  python3 tools/sync_version.py --check             # لا يكتب، ويفشل (exit 1) لو أي ملف مختلف عن update.json
  python3 tools/sync_version.py --verify-release    # كمان يقارن update.json بالإصدار المنشور فعلًا (GitHub API)

ليه: الأرقام (النسخة وversionCode والحجم والـsha256 واسم الملف) كانت مكتوبة بالإيد في مكانين،
فبقيت 2.0.8 في README و2.0.9 في الإصدارات. السكربت بياخدها من update.json وبيوقف لو نصّ مش لاقي مكانه،
بدل ما يعدّي بصمت. index.html بيستخدم علامات <!--VER-->…<!--/VER--> وهكذا.
"""
import json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPD = os.path.join(ROOT, "update.json")
README = os.path.join(ROOT, "README.md")
SITE = os.path.join(ROOT, "index.html")
REPO = "alsaer-app/alsaer-updates"

# بصمة شهادة التوقيع — متحسوبة من الـAPK المنشور نفسه (certificate DER من كتلة توقيع v2)،
# مش من الذاكرة، وثابتة على كل إصدارات 2.0.x. مش سر: البصمة دي جوه كل نسخة من التطبيق.
CERT_SHA256 = "647b477f5e19a79ec542b70d12476a166f3bf262ae7b5c2b1602bcc58a1c85e0"
CERT_SHA1 = "093b2963f1a7b3def4a6300a47a72f8f02110860"


def check_certs():
    """يتأكد إن بصمة الشهادة مكتوبة زي ما هي في الملفين — عشان ما يحصلش انحراف بين README والصفحة."""
    for path in (README, SITE):
        text = open(path, encoding="utf-8").read()
        for label, val in (("SHA-256", CERT_SHA256), ("SHA-1", CERT_SHA1)):
            if val not in text:
                sys.exit("sync_version: بصمة شهادة التوقيع %s ناقصة من %s" % (label, os.path.basename(path)))


def verify_release(data):
    """يقارن update.json بالإصدار المنشور فعلًا: نفس الـtag، ونفس اسم الملف وحجمه وبصمته."""
    url = "https://api.github.com/repos/%s/releases/latest" % REPO
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                              "User-Agent": "sync-version"})
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        req.add_header("Authorization", "Bearer " + tok)
    rel = json.load(urllib.request.urlopen(req, timeout=30))
    tag = str(rel.get("tag_name", ""))
    want_tag = "v" + str(data["versionName"])
    if tag != want_tag:
        return "أحدث إصدار منشور هو %s ومش %s" % (tag or "(فاضي)", want_tag)
    assets = [a for a in rel.get("assets", []) if a.get("name", "").endswith(".apk")]
    if len(assets) != 1:
        return "عدد ملفات APK في الإصدار %s هو %d بدل 1" % (tag, len(assets))
    a = assets[0]
    if a["name"] != str(data["apkUrl"]).rstrip("/").rsplit("/", 1)[-1]:
        return "اسم الملف في الإصدار %s مش زي apkUrl" % a["name"]
    if int(a["size"]) != int(data["sizeBytes"]):
        return "حجم الملف المنشور %d مش زي sizeBytes %d" % (a["size"], data["sizeBytes"])
    digest = str(a.get("digest") or "")
    if digest and digest.split(":", 1)[-1].lower() != str(data["sha256"]).lower():
        return "بصمة الملف المنشور مش زي sha256 في update.json"
    return None


def sync_readme(text, version, code, size_fmt, sha, apk):
    subs = [
        ("نسخة عربية", r"آخر نسخة: \*\*[^*]+\*\* \(versionCode \d+\)",
         "آخر نسخة: **%s** (versionCode %d)" % (version, code), 1),
        ("رابط التحميل العربي", r"تحميل Alsaer-v[0-9.]+\.apk", "تحميل %s" % apk, 1),
        ("الحجم", r"- الحجم: [\d,]+ بايت", "- الحجم: %s بايت" % size_fmt, 1),
        ("الهاش", r"- SHA-256: `[0-9a-f]{64}`", "- SHA-256: `%s`" % sha, 1),
        ("اسم الملف في النص والأوامر", r"Alsaer-v[0-9.]+\.apk", apk, 99),
        ("نسخة إنجليزية", r"\(version [0-9.]+, [\d,]+ bytes, SHA-256 `[0-9a-f]{64}`\)",
         "(version %s, %s bytes, SHA-256 `%s`)" % (version, size_fmt, sha), 1),
    ]
    for label, pat, rep, want in subs:
        text, n = re.subn(pat, rep, text)
        if n < 1 or n > want:
            sys.exit("sync_version: لقيت %d موضع لـ«%s» في README (المتوقّع 1..%d) — راجع نص README" % (n, label, want))
    return text


def sync_site(text, version, code, size_fmt, sha, apk):
    for name, val in (("VER", version), ("CODE", str(code)), ("SIZE", size_fmt), ("SHA", sha), ("APK", apk)):
        pat = r"<!--%s-->.*?<!--/%s-->" % (name, name)
        text, n = re.subn(pat, "<!--%s-->%s<!--/%s-->" % (name, val, name), text, flags=re.S)
        need = 99  # بعض العلامات بتتكرر (بصمة الملف واسم الملف في أوامر التحقق)
        if n < 1 or n > need:
            sys.exit("sync_version: لقيت %d علامة %s في index.html (المتوقّع 1..%d)" % (n, name, need))
    return text


def main():
    check = "--check" in sys.argv[1:]
    data = json.load(open(UPD, encoding="utf-8"))
    version = str(data["versionName"]).strip()
    code = int(data["versionCode"])
    size = int(data["sizeBytes"])
    sha = str(data["sha256"]).strip().lower()
    apk = str(data["apkUrl"]).rstrip("/").rsplit("/", 1)[-1]

    if not re.fullmatch(r"[0-9a-f]{64}", sha):
        sys.exit("sync_version: sha256 في update.json مش 64 حرف hex")
    if not re.fullmatch(r"Alsaer-v[0-9.]+\.apk", apk):
        sys.exit("sync_version: اسم ملف الـAPK غير متوقّع: %r" % apk)

    check_certs()

    if "--verify-release" in sys.argv[1:]:
        bad = verify_release(data)
        if bad:
            sys.exit("sync_version: " + bad)
        print("update.json مطابق للإصدار المنشور %s" % data["versionName"])

    size_fmt = "{:,}".format(size)
    changed = []
    for path, fn in ((README, sync_readme), (SITE, sync_site)):
        old = open(path, encoding="utf-8").read()
        new = fn(old, version, code, size_fmt, sha, apk)
        if new != old:
            changed.append(os.path.basename(path))
            if not check:
                open(path, "w", encoding="utf-8").write(new)

    if not changed:
        print("README وindex.html مطابقين لـ%s (%d)" % (version, code))
        return 0
    if check:
        print("مختلف عن update.json (%s / %d): %s — شغّل python3 tools/sync_version.py" % (version, code, " و".join(changed)))
        return 1
    print("اتحدّث لـ%s (%d) · %s بايت · %s — في %s" % (version, code, size_fmt, sha, " و".join(changed)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
