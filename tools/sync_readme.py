#!/usr/bin/env python3
"""يولّد أرقام الإصدار في README.md من update.json — المصدر الوحيد اللي بيتحدّث مع كل إصدار.

الاستخدام:
  python3 tools/sync_readme.py                      # يحدّث README.md
  python3 tools/sync_readme.py --check              # لا يكتب، ويفشل (exit 1) لو README مختلف عن update.json
  python3 tools/sync_readme.py --verify-release     # كمان يقارن update.json بالإصدار المنشور فعلًا (GitHub API)

ليه: قبل كده الأرقام (النسخة وversionCode والحجم والـsha256) كانت مكتوبة بالإيد في مكانين،
فبقيت 2.0.8 في README و2.0.9 في الإصدارات. السكربت بياخدها من update.json وبيوقف لو نصّ في
README مش لاقي مكانه، بدل ما يعدّي بصمت.
"""
import json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPD = os.path.join(ROOT, "update.json")
README = os.path.join(ROOT, "README.md")


REPO = "alsaer-app/alsaer-updates"


def verify_release(data):
    """يقارن update.json بالإصدار المنشور فعلًا: نفس الـtag، ونفس اسم الملف وحجمه وبصمته."""
    url = "https://api.github.com/repos/%s/releases/latest" % REPO
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                              "User-Agent": "sync-readme"})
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


def main():
    check = "--check" in sys.argv[1:]
    data = json.load(open(UPD, encoding="utf-8"))
    version = str(data["versionName"]).strip()
    code = int(data["versionCode"])
    size = int(data["sizeBytes"])
    sha = str(data["sha256"]).strip().lower()
    apk = str(data["apkUrl"]).rstrip("/").rsplit("/", 1)[-1]

    if not re.fullmatch(r"[0-9a-f]{64}", sha):
        sys.exit("sync_readme: sha256 في update.json مش 64 حرف hex")
    if not re.fullmatch(r"Alsaer-v[0-9.]+\.apk", apk):
        sys.exit("sync_readme: اسم ملف الـAPK غير متوقّع: %r" % apk)

    if "--verify-release" in sys.argv[1:]:
        bad = verify_release(data)
        if bad:
            sys.exit("sync_readme: " + bad)
        print("update.json مطابق للإصدار المنشور %s" % data["versionName"])

    text = open(README, encoding="utf-8").read()
    size_fmt = "{:,}".format(size)

    # كل بديل: (اسم الحقل، النمط، البديل، عدد المرات المتوقّع)
    subs = [
        ("نسخة عربية", r"آخر نسخة: \*\*[^*]+\*\* \(versionCode \d+\)",
         "آخر نسخة: **%s** (versionCode %d)" % (version, code), 1),
        ("رابط التحميل العربي", r"تحميل Alsaer-v[0-9.]+\.apk",
         "تحميل %s" % apk, 1),
        ("الحجم", r"- الحجم: [\d,]+ بايت",
         "- الحجم: %s بايت" % size_fmt, 1),
        ("الهاش", r"- SHA-256: `[0-9a-f]{64}`",
         "- SHA-256: `%s`" % sha, 1),
        ("خطوة التثبيت", r"`Alsaer-v[0-9.]+\.apk`",
         "`%s`" % apk, 1),
        ("نسخة إنجليزية", r"\(version [0-9.]+, [\d,]+ bytes, SHA-256 `[0-9a-f]{64}`\)",
         "(version %s, %s bytes, SHA-256 `%s`)" % (version, size_fmt, sha), 1),
    ]

    new = text
    for label, pat, rep, want in subs:
        new, n = re.subn(pat, rep, new)
        if n != want:
            sys.exit("sync_readme: لقيت %d موضع لـ«%s» بدل %d — راجع نص README" % (n, label, want))

    if new == text:
        print("README مطابق لـ%s (%d)" % (version, code))
        return 0
    if check:
        print("README مختلف عن update.json (%s / %d): شغّل python3 tools/sync_readme.py" % (version, code))
        return 1
    open(README, "w", encoding="utf-8").write(new)
    print("README اتحدّث لـ%s (%d) · %s بايت · %s" % (version, code, size_fmt, sha))
    return 0


if __name__ == "__main__":
    sys.exit(main())
