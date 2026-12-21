# راهنمای نصب و انتشار نسخهٔ جدید پروفایل GitHub

این بسته برای بازطراحی کامل ریپوی `mehrdadmb2/mehrdadmb2` آماده شده است. README، تصاویر SVG، کارت‌های پروژه، داشبورد زنده، تست‌ها و GitHub Actions به‌روزرسانی شده‌اند. این بسته سورس پروژه‌های متصل را تغییر نمی‌دهد؛ فقط داده‌های عمومی آن‌ها را می‌خواند.

## روش پیشنهادی در ویندوز

1. از ریپوی `mehrdadmb2/mehrdadmb2` یک Clone محلی بگیر یا آخرین نسخهٔ آن را Pull کن.
2. فایل ZIP جدید را در یک پوشهٔ جداگانه Extract کن.
3. PowerShell را در پوشهٔ Extract‌شده باز کن.
4. اسکریپت را با مسیر Clone خودت اجرا کن:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\APPLY-REFRESH.ps1 -RepoPath "C:\Users\YOUR_USER\source\mehrdadmb2"
```

قبل از جایگزینی، فایل‌های هم‌نام نسخهٔ فعلی در `.profile-refresh-backup` پشتیبان‌گیری می‌شوند. اسکریپت نسخه را به GitHub Push نمی‌کند؛ commit و push نهایی با خودت است.

## روش دستی

محتویات بسته را با حفظ ساختار پوشه‌ها روی Clone کپی کن. این نسخه علاوه بر README و تصاویر، workflowهای `featured-movies`، `live-profile-data`، `metrics`، `profile-health` و `snake` را نیز جایگزین می‌کند. به‌روزرسانی فید فعالیت و پوسترهای فیلم در یک workflow واحد انجام می‌شود تا دو فرایند هم‌زمان یک README را بازنویسی نکنند. هشت کارت SVG جدید در `assets/cards/` قرار دارند.

## تنظیمات GitHub Actions

در مسیر **Settings → Actions → General → Workflow permissions** گزینهٔ **Read and write permissions** را فعال کن.

تنها Secret اضافه‌ای که لازم است `METRICS_TOKEN` است و فقط برای workflow مربوط به Metrics استفاده می‌شود. Snake جدید با اکشن واقعی `Platane/snk` اجرا می‌شود و از `github.token` خود Actions استفاده می‌کند؛ بنابراین دیگر به `METRICS_TOKEN` وابسته نیست. برای داده‌های عمومی ArzPulse، PySmartHome-PC و IMDb Showcase نیز Secret جدیدی لازم نیست.

## اجرای اولیه

بعد از Push، به تب **Actions** برو و این موارد را یک بار دستی اجرا کن:

- `Live Profile Data` — به‌روزرسانی داشبورد بیت‌کوین، اتریوم، طلا، تتر و سنسورها.
- `Profile Content Refresh` — به‌روزرسانی پوسترهای IMDb و فید فعالیت README در یک اجرای واحد.
- `Contribution Snake` — تولید Snake واقعی و متحرک برای تم روشن و تاریک.
- `Profile Metrics` — تولید نمودارهای آمار GitHub؛ نیازمند `METRICS_TOKEN`.

`Profile Health Check` به‌صورت خودکار در Pushها و Pull Requestهای مرتبط اجرا می‌شود.

## نکات مهم

- Snake جدید از contribution calendar واقعی GitHub استفاده می‌کند و خروجی انیمیشنی SVG را در دو تم می‌سازد؛ دیگر از اسکریپت خطی قدیمی استفاده نمی‌شود.
- برای هر منبع خروجی concurrency مستقل تعریف شده است؛ دو بخش پویای README در یک workflow ترکیب شده‌اند و ابزار انتشار هنگام push هم‌زمان، آخرین commit ریموت را rebase می‌کند.
- اسکریپت `commit_generated.py` فقط فایل‌های مشخص‌شده را stage می‌کند، قبل از push آخرین وضعیت شاخه را fetch/rebase می‌کند و هرگز force-push انجام نمی‌دهد.
- قیمت‌ها از ریال به تومان تبدیل می‌شوند. طلا فقط زمانی Fresh است که ورودی‌های XAUT و USDT نیز تازه باشند.
- زمان‌بندی GitHub Actions تضمین لحظه‌ای بودن نیست؛ timestamp منبع در داشبورد قابل مشاهده است.
- داشبورد GitHub Page Insights فقط سایت‌ها و اپ‌هایی را اندازه می‌گیرد که SDK/API آن را متصل کرده‌اند و شمارندهٔ بازدید README یا پروفایل GitHub نیست.

## اعتبارسنجی و Push

از ریشهٔ Clone اجرا کن:

```powershell
python scripts/check_profile.py
python -m unittest discover -s tests -v
git diff --check
git status --short
git add -A
git commit -m "feat(profile): redesign profile and upgrade automation"
git push origin main
```

در صورت بروز مشکل، ابتدا لاگ workflow مربوطه را باز کن. برای جزئیات زمان‌بندی، Secretها، freshness و رفع خطاها فایل `SETUP.md` را بخوان.
