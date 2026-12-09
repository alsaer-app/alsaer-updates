<div dir="rtl">

<p align="center"><img src="docs/banner.jpg" alt="السائر إلى الله" width="100%"></p>

<p align="center">
  <a href="https://github.com/alsaer-app/alsaer-updates/releases/latest"><img src="https://img.shields.io/github/v/release/alsaer-app/alsaer-updates?color=0F6F63&label=%D8%A3%D8%AD%D8%AF%D8%AB%20%D9%86%D8%B3%D8%AE%D8%A9" alt="أحدث نسخة"></a>
  <img src="https://img.shields.io/badge/%D8%A3%D9%86%D8%AF%D8%B1%D9%88%D9%8A%D8%AF-7.0%20%D9%88%D8%A3%D8%AD%D8%AF%D8%AB-0F6F63?logo=android&logoColor=white" alt="أندرويد 7.0 وأحدث">
  <img src="https://img.shields.io/badge/%D9%85%D8%AC%D8%A7%D9%86%D9%8A-%D8%B5%D8%AF%D9%82%D8%A9-0F6F63" alt="مجاني - صدقة">
</p>

# السائر إلى الله

تطبيق أندرويد عربي للعبادة اليومية: المصحف، مواقيت الصلاة، الأذكار، والفتاوى والأحاديث، مع متابعة ذاتية للعادات والصيام. مجاني بالكامل، صدقة، غير تجاري، بلا إعلانات ولا تتبع ولا حساب.

هذا المستودع مخصص لتنزيل التطبيق ومتابعة التحديثات فقط. لا يحتوي على شيفرة التطبيق.

## التحميل

آخر نسخة: **2.0.9** (versionCode 10234)

- **[⬇ تحميل Alsaer-v2.0.9.apk](https://github.com/alsaer-app/alsaer-updates/releases/latest)**
- الحجم: 16,409,504 بايت
- SHA-256: `4b06d0d4971bdecd24cb2d7551019571f6552ff045218aa7568e5e7dcd0a8855`
- أقل إصدار أندرويد مدعوم: **7.0 (API 24)**

- صفحة التطبيق: https://alsaer-app.github.io/alsaer-updates/

التطبيق مش منشور على Google Play، والتنزيل مباشر من هنا. الإصدارات الأقدم موجودة في [سجل الإصدارات](https://github.com/alsaer-app/alsaer-updates/releases) للرجوع فقط؛ استخدم دائمًا آخر نسخة.

## طريقة التثبيت

1. افتح صفحة الإصدارات واضغط على ملف `Alsaer-v2.0.9.apk` لتنزيله.
2. لو المتصفح سأل «تنزيل على أي حال» اضغط تنزيل، لأن أندرويد بيحذّر من أي ملف APK مش من المتجر.
3. افتح الملف من مجلد التنزيلات.
4. لو ظهرت رسالة «التثبيت من مصادر غير معروفة»، اسمح للمتصفح أو مدير الملفات بالتثبيت مرة واحدة.
5. اضغط «تثبيت» ثم «فتح».

لو عندك نسخة أقدم مثبّتة، التحديث بيتثبّت فوقها بنفس التوقيع وبياناتك بتفضل في مكانها.

## التحقق من الملف والتوقيع

الملف اللي بتنزّله لازم يطابق بصمتين: بصمة الملف نفسه، وبصمة شهادة التوقيع اللي وقّعته. الاتنين مش سريين — هما جوه كل نسخة من التطبيق أصلًا، ونشرهم هو اللي بيخلّي التحقق ممكن.

- بصمة الملف (SHA-256): `4b06d0d4971bdecd24cb2d7551019571f6552ff045218aa7568e5e7dcd0a8855`
- شهادة التوقيع — SHA-256: `647b477f5e19a79ec542b70d12476a166f3bf262ae7b5c2b1602bcc58a1c85e0`
- شهادة التوقيع — SHA-1: `093b2963f1a7b3def4a6300a47a72f8f02110860`

خطوات التحقق:

1. نزّل الملف `Alsaer-v2.0.9.apk` من [صفحة الإصدارات](https://github.com/alsaer-app/alsaer-updates/releases/latest).
2. احسب بصمة الملف وقارنها بالبصمة اللي فوق:
   - ويندوز (PowerShell): `Get-FileHash .\Alsaer-v2.0.9.apk -Algorithm SHA256`
   - ماك أو لينكس: `sha256sum Alsaer-v2.0.9.apk`
   - أندرويد: من Termux `sha256sum Alsaer-v2.0.9.apk`، أو أي مدير ملفات بيعرض SHA-256 للملف.
3. تأكد إن الشهادة اللي وقّعت الملف هي شهادة الإصدار الرسمي:
   - على الكمبيوتر: `apksigner verify --print-certs Alsaer-v2.0.9.apk` (من Android SDK build-tools)، والسطر `Signer #1 certificate SHA-256 digest` لازم يساوي بصمة الشهادة فوق.
   - على الهاتف: أي أداة بتعرض توقيع الحزمة (Signer SHA-256) هتطلع نفس البصمة.

ولو حبيت تتأكد بالتجربة: أندرويد نفسه بيرفض تثبيت أي تحديث موقّع بمفتاح مختلف عن النسخة المثبّتة، فأي ملف مش من عندنا مش هيثبت فوق التطبيق.

## لقطات من التطبيق

الصور من إصدار 2.0.9، بمقاس شاشة 412×915، بلا أي تعديل.

### الوضع الفاتح

<p align="center">
  <img src="docs/shots/light-home.png" width="31%" alt="الرئيسية">
  <img src="docs/shots/light-prayers.png" width="31%" alt="الصلاة">
  <img src="docs/shots/light-quran.png" width="31%" alt="القرآن">
</p>
<p align="center">
  <sub><b>الرئيسية</b> — الترحيب والتاريخ الهجري وقوس الصلوات الخمس، ثم آية اليوم وذكر الوقت</sub><br>
  <sub><b>الصلاة</b> — مواقيت المدينة والعدّ التنازلي للصلاة التالية وسجل اليوم</sub><br>
  <sub><b>القرآن</b> — الورد اليومي ورواية حفص أو ورش وموعد انتهاء الختمة</sub>
</p>

<p align="center">
  <img src="docs/shots/light-reader.png" width="31%" alt="قارئ المصحف">
  <img src="docs/shots/light-library.png" width="31%" alt="المكتبة">
  <img src="docs/shots/light-me.png" width="31%" alt="أنا">
</p>
<p align="center">
  <sub><b>قارئ المصحف</b> — سورة الفاتحة مع تتبّع الآية وأدوات التفسير ومظهر الصفحة</sub><br>
  <sub><b>المكتبة</b> — ٢٩ قسمًا في ٦ مجموعات مع بحث داخلي</sub><br>
  <sub><b>أنا</b> — الإعدادات والنسخ الاحتياطي والمطوّر والحقوق</sub>
</p>

### الوضع الداكن

<p align="center">
  <img src="docs/shots/dark-home.png" width="31%" alt="الرئيسية بالوضع الداكن">
  <img src="docs/shots/dark-prayers.png" width="31%" alt="الصلاة بالوضع الداكن">
  <img src="docs/shots/dark-quran.png" width="31%" alt="القرآن بالوضع الداكن">
</p>
<p align="center">
  <sub><b>الرئيسية</b> — نفس التخطيط على خلفية داكنة، وكارت الترحيب والقوس كما هما</sub><br>
  <sub><b>الصلاة</b> — بلاطة الصلاة التالية وحدها ذهبية، والباقي داكن</sub><br>
  <sub><b>القرآن</b> — نفس الكروت والأزرار بالثيم الداكن</sub>
</p>

<p align="center">
  <img src="docs/shots/dark-reader.png" width="31%" alt="قارئ المصحف بالوضع الداكن">
  <img src="docs/shots/dark-library.png" width="31%" alt="المكتبة بالوضع الداكن">
  <img src="docs/shots/dark-me.png" width="31%" alt="أنا بالوضع الداكن">
</p>
<p align="center">
  <sub><b>قارئ المصحف</b> — صفحة المصحف نفسها داكنة بنص فاتح وإطار ذهبي</sub><br>
  <sub><b>المكتبة</b> — نفس الأقسام بأيقونات ذهبية على خلفية داكنة</sub><br>
  <sub><b>أنا</b> — نفس البلاطات الثلاث</sub>
</p>

## ما في التطبيق

- **المصحف الكامل**: بخط عثماني، بروايتي حفص وورش، مع تجويد ملوّن.
- **مواقيت الصلاة**: حساب محلي حسب مدينتك، وقبلة، وتنبيهات مجدولة تعمل بعد إعادة تشغيل الهاتف.
- **الأذكار والأدعية**: حصن المسلم وأذكار الصباح والمساء وبعد الصلاة، بعدّاد لكل ذكر.
- **الفتاوى والأحاديث**: فتاوى ابن باز وكتب الحديث، بالبحث والمفضلة.
- **الصوت**: راديو قرآن، وقُرّاء متعددون، وسيرة نبوية وبودكاست (يحتاج إنترنت).
- **المتابعة الذاتية**: العادات، جدول الصيام، ختمة القرآن، متابعة الحفظ، وحاسبة الزكاة.
- **واجهة بست لغات** إضافة إلى العربية، بثيم فاتح وداكن، والنصوص الدينية تبقى بالعربية.
- **يعمل بلا حساب**: بياناتك على جهازك، والنسخ الاحتياطي اختياري ومشفّر.

## الخصوصية

لا يوجد خادم لنا، ولا إعلانات، ولا أدوات تحليلات. التفاصيل الكاملة في [سياسة الخصوصية](https://alsaer-app.github.io/alsaer-updates/privacy.html).

## التواصل

للملاحظات والمشاكل: [Issues](https://github.com/alsaer-app/alsaer-updates/issues).

## الحقوق

© ٢٠٢٦ السائر إلى الله — جميع الحقوق محفوظة. التطبيق مجاني، صدقة، غير تجاري، بلا إعلانات ولا تتبع.

</div>

---

## English

**Alsaer** (السائر إلى الله) is a free, non-commercial Arabic Android app for daily worship: the full Quran with tajweed, prayer times and reminders, adhkar, fatwas and hadith, audio (radio, reciters, podcast) and self-tracking. No ads, no analytics, no account.

- **Download:** [latest APK](https://github.com/alsaer-app/alsaer-updates/releases/latest) (version 2.0.9, 16,409,504 bytes, SHA-256 `4b06d0d4971bdecd24cb2d7551019571f6552ff045218aa7568e5e7dcd0a8855`)
- **Requires:** Android 7.0 (API 24) or newer
- **Not on Google Play.** Install the APK directly: download it, open it, and allow installs from your browser or file manager when Android asks.
- **Privacy:** [policy](https://alsaer-app.github.io/alsaer-updates/privacy.html) — no server, no tracking, data stays on your device.
- **Feedback:** [Issues](https://github.com/alsaer-app/alsaer-updates/issues).

## Verifying the download

Two fingerprints must match: the file itself, and the certificate that signed it. Both are public — they ship inside every copy of the app.

- File SHA-256: `4b06d0d4971bdecd24cb2d7551019571f6552ff045218aa7568e5e7dcd0a8855`
- Signing certificate SHA-256: `647b477f5e19a79ec542b70d12476a166f3bf262ae7b5c2b1602bcc58a1c85e0`
- Signing certificate SHA-1: `093b2963f1a7b3def4a6300a47a72f8f02110860`

1. Download `Alsaer-v2.0.9.apk` from the [releases page](https://github.com/alsaer-app/alsaer-updates/releases/latest).
2. Check the file hash: `sha256sum Alsaer-v2.0.9.apk` (macOS/Linux), `Get-FileHash .\Alsaer-v2.0.9.apk -Algorithm SHA256` (Windows PowerShell), or `sha256sum` in Termux on Android. It must match the file SHA-256 above.
3. Check the signing certificate: `apksigner verify --print-certs Alsaer-v2.0.9.apk` (Android SDK build-tools). The `Signer #1 certificate SHA-256 digest` line must match the certificate SHA-256 above.

Android refuses to install an update signed with a different key, so a file signed with another key cannot replace the official app.

- **Copyright:** © 2026 Alsaer (السائر إلى الله). All rights reserved. The app is free, a charity, non-commercial.
