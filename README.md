<div dir="rtl">

# زرین کال – SDK رسمی Python

## ۱. معرفی زرین کال

**زرین کال** پلتفرم تخصصی **پیام صوتی، تماس تعاملی و هوشمند و کد تایید تلفنی (OTP)** است که صدای کسب‌وکار شما را در چند ثانیه به مشتریانتان می‌رساند. با یک **وب‌سرویس RESTful**، نرم‌افزار شما مستقیماً با موبایل و تلفن ثابت تماس می‌گیرد؛ از ارسال کد تایید تا اطلاع‌رسانی گروهی و گفت‌وگوی تعاملی. با **پایداری ۹۹.۹٪**، پیام‌های مهم خود را با اطمینان به زرین کال بسپارید. همین امروز رایگان ثبت‌نام کنید و با **تماس هدیه** شروع کنید.

### ویژگی‌های کلیدی

- **کد تایید تلفنی (OTP)** روی موبایل و تلفن ثابت
- **کد تایید با پیش‌اعلان صوتی (OTP2)** برای پخش نام برند یا نکات امنیتی پیش از کد
- **پیام صوتی تکی و گروهی** برای اطلاع‌رسانی و کمپین‌های تلفنی
- **تماس تعاملی** با شماره‌گیری مخاطب و پاسخ پیامکی
- **تماس هوشمند**؛ تبدیل متن به صوت با هوش مصنوعی و برقراری تماس
- **شروع رایگان با تماس هدیه** از پنل `https://my.zarincall.ir`
- **کلید به تعداد نامحدود** و امکان **محدودیت IP برای هر کلید**
- احراز هویت استاندارد **Bearer Token** و ورودی و خروجی **JSON**
- **نمونه‌کد آماده برای زبان‌های برنامه‌نویسی** در `https://ws.zarincall.ir/code`
- **محیط تست و مدل‌های JSON** در `https://ws.zarincall.ir/test` و **OpenAPI** در `https://ws.zarincall.ir/json`
- **مستندات Postman** در `https://documenter.getpostman.com/view/15680541/TzRPjUYw`
- **پایداری ۹۹.۹٪**


## ۲. ثبت‌نام و دریافت کلید

1. **ثبت‌نام**: در پنل https://my.zarincall.ir حساب کاربری رایگان بسازید. حساب جدید **تماس هدیه** دارد.
2. **ساخت کلید**: وارد پنل https://my.zarincall.ir شوید و از منوی **وب سرویس ← کلیدها** کلید بسازید. تعداد کلیدها **نامحدود** است و برای هر کلید می‌توانید **محدودیت IP** تعیین کنید.
3. **قرار دادن کلید در SDK**: کلید را کپی کنید و در متغیر محیطی `ZARINCALL_TOKEN` (یا `TOKEN` در `config.py`) قرار دهید، سپس به بخش ۳ «شروع سریع» بروید. مانده‌ی اعتبار در همان پنل https://my.zarincall.ir و با سرویس `User/GetPulse` دیده می‌شود.

> برای هر نرم‌افزار یک کلید مجزا بسازید و پس از تحویل پروژه کلید را حذف کنید.

## ۳. شروع سریع

پیش‌نیاز: Python 3.10 یا بالاتر، و کلیدی که در https://my.zarincall.ir ساخته‌اید.

دریافت پروژه و نصب:

</div>

```bash
git clone https://github.com/zarincall/python-sdk.git
cd python-sdk
pip install .
```

<div dir="rtl">

تنظیم کلید در Linux و macOS:

</div>

```bash
export ZARINCALL_TOKEN="YOUR_API_TOKEN"
```

<div dir="rtl">

تنظیم کلید در Windows (PowerShell):

</div>

```powershell
$env:ZARINCALL_TOKEN = "YOUR_API_TOKEN"
```

<div dir="rtl">

سه تنظیم `TOKEN`، `TIMEOUT` و `SSL_VERIFY` کنار هم در فایل `zarincall/config.py` قرار دارند و `timeout` علاوه بر آن در هر فراخوانی قابل تغییر است. اگر این فایل را ویرایش می‌کنید، پیش از <code dir="ltr">pip install .</code> این کار را انجام دهید یا پس از ویرایش دوباره نصب کنید.

### نمونه کد شروع سریع

شماره‌ی خودتان را به‌جای شماره‌ی نمونه بنویسید. این کد یک تماس واقعی برقرار می‌کند.

</div>

```python
from zarincall import message_send_otp

result = message_send_otp("482913", "09120000000")

if result["R_Success"]:
    print("شناسه‌ی پیام:", result["MsgID"])
else:
    print("ارسال انجام نشد:", result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

### احراز هویت

احراز هویت با استاندارد **Bearer Token** انجام می‌شود.

- کلید را در پنل https://my.zarincall.ir از منوی **وب سرویس ← کلیدها** بسازید؛ تعداد کلیدها نامحدود است.
- فقط متغیر محیطی `ZARINCALL_TOKEN` (یا `config.TOKEN`) را تنظیم کنید. SDK آن را به‌صورت خودکار در هدر <code dir="ltr">Authorization: Bearer {token}</code> همه‌ی درخواست‌ها قرار می‌دهد و هیچ تابعی پارامتر کلید ندارد.
- کلید نامعتبر یا تنظیم‌نشده با `R_Success = False` و `R_Code = 403` برمی‌گردد (بخش ۹).
- محدودیت IP هر کلید از همان پنل قابل تنظیم است.
- کلید را فقط سمت سرور نگه‌داری کنید.

### تنظیم Timeout

متغیر `TIMEOUT` در فایل `zarincall/config.py` برای همه‌ی سرویس‌ها ۹۰ ثانیه است. در هر فراخوانی می‌توانید آن را با آرگومان `timeout` تغییر دهید:

</div>

```python
result = message_send_otp("482913", "09120000000", timeout=10)
```

<div dir="rtl">

با پایان این زمان، خروجی همان ساختار با `R_Success = False` و متن خطا در `R_Message` است و هیچ استثنایی پرتاب نمی‌شود.

### اعتبارسنجی SSL

تنظیم `config.SSL_VERIFY` به‌صورت پیش‌فرض `True` است و گواهی سرور `ws.zarincall.ir` را از طریق `verify` در `requests` بررسی می‌کند. این تنظیم سراسری است، برای همه‌ی توابع یکسان اعمال می‌شود و در هر فراخوانی قابل تغییر نیست.

اگر محیط داخلی شما خطای گواهی می‌دهد، راه‌حل درست به‌روزرسانی `certifi` است:

</div>

```bash
pip install --upgrade certifi
```

<div dir="rtl">

فقط در صورت ضرورت و **فقط به‌صورت موقت** مقدار آن را `False` کنید.

> **هشدار:** خاموش کردن `SSL_VERIFY` امنیت ارتباط را از بین می‌برد.

## ۴. قرارداد خروجی

خروجی هر تابع همان پاسخ وب‌سرویس زرین کال است، با همان ساختار و همان نام فیلدها در OpenAPI. چهار فیلد وضعیت در همه‌ی سرویس‌ها وجود دارد:

| فیلد | نوع | توضیح |
|---|---|---|
| `R_Success` | `bool` | فقط در صورت موفق بودن درخواست `True` است |
| `R_Code` | `int` | کد نتیجه‌ی سرویس |
| `R_Error` | `str` یا `None` | عنوان خطای سرویس |
| `R_Message` | `str` یا `None` | پیام سرویس یا دلیل خطا |

فیلدهای نتیجه‌ی هر سرویس، مثل `MsgID` یا `Pulse`، کنار همین چهار فیلد می‌آیند.

> **همیشه اول `R_Success` را بررسی کنید، سپس فیلدهای نتیجه را بخوانید.**

الگوی استاندارد مدیریت خطا:

</div>

```python
from zarincall import user_get_pulse

result = user_get_pulse()

if not result["R_Success"]:
    print(f"خطا: {result['R_Message'] or result['R_Error']} (code: {result['R_Code']})")
else:
    print("مانده‌ی اعتبار:", result["Pulse"])
```

<div dir="rtl">

هیچ تابع سرویسی استثنا پرتاب نمی‌کند و به `try/except` نیاز ندارید. اگر پاسخی از سرور نرسد یا قابل خواندن نباشد، همین چهار فیلد با `R_Success = False`، `R_Code = 0` و متن خطا در `R_Message` برمی‌گردند.

## ۵. فهرست کامل وب‌سرویس‌ها

| سرویس | نام فارسی | شرح مختصر | پیاده‌سازی |
|---|---|---|---|
| `Connection/New` | ایجاد نشست | ایجاد توکن موقت برای اتصال سامانه‌ی شما به زرین کال | [connection_new.py](zarincall/services/connection_new.py) |
| `Connection/Confirm` | تایید نشست | تایید توکن موقت با کد پیامک‌شده و دریافت شناسه‌ی نشست | [connection_confirm.py](zarincall/services/connection_confirm.py) |
| `Connection/IsValid` | بررسی اعتبار نشست | بررسی معتبر بودن یک نشست | [connection_is_valid.py](zarincall/services/connection_is_valid.py) |
| `Connection/Terminate` | پایان نشست | خاتمه دادن به یک نشست | [connection_terminate.py](zarincall/services/connection_terminate.py) |
| `Connection/Check` | بررسی اتصال | بررسی در دسترس بودن سرور زرین کال | [connection_check.py](zarincall/services/connection_check.py) |
| `Message/Send` (GET) | ارسال پیام صوتی | ارسال پیام صوتی با متد GET | [message_send.py](zarincall/services/message_send.py) |
| `Message/Send` (POST) | ارسال پیام صوتی | ارسال پیام صوتی به یک یا چند گیرنده | [message_send.py](zarincall/services/message_send.py) |
| `Message/SendIVC` (GET) | ارسال پیام صوتی تعاملی | تماس تعاملی با متد GET | [message_send_ivc.py](zarincall/services/message_send_ivc.py) |
| `Message/SendIVC` (POST) | ارسال پیام صوتی تعاملی | تماس تعاملی با دریافت عدد از مخاطب و ارسال پیامک | [message_send_ivc.py](zarincall/services/message_send_ivc.py) |
| `Message/SendSmart` | ارسال پیام صوتی هوشمند | تبدیل متن اختصاصی هر گیرنده به صوت و برقراری تماس | [message_send_smart.py](zarincall/services/message_send_smart.py) |
| `Message/SendOTP` | ارسال کد تایید تلفنی (OTP) | خواندن کد تایید برای گیرنده با تماس تلفنی | [message_send_otp.py](zarincall/services/message_send_otp.py) |
| `Message/SendOTP2` | ارسال کد تایید با پیش‌اعلان (OTP2) | پخش پیام صوتی دلخواه پیش از خواندن کد تایید | [message_send_otp2.py](zarincall/services/message_send_otp2.py) |
| `Message/Delete` | حذف پیام صوتی | حذف یک پیام ارسالی | [message_delete.py](zarincall/services/message_delete.py) |
| `Message/Get` | دریافت اطلاعات پیام صوتی | وضعیت ارسال و تعداد موفق و ناموفق یک پیام | [message_get.py](zarincall/services/message_get.py) |
| `User/GetPulse` | دریافت مانده‌ی اعتبار | مانده‌ی اعتبار حساب بر حسب پالس | [user_get_pulse.py](zarincall/services/user_get_pulse.py) |
| `User/TransferPulse` | انتقال اعتبار به کاربر | انتقال پالس از حساب کسب‌وکار به کاربر زیرمجموعه | [user_transfer_pulse.py](zarincall/services/user_transfer_pulse.py) |
| `User/SignUp` | ثبت‌نام کاربر | ثبت‌نام کاربر زیرمجموعه‌ی کسب‌وکار | [user_sign_up.py](zarincall/services/user_sign_up.py) |
| `Voice/UploadBase64` | بارگذاری فایل صوتی | بارگذاری فایل صوتی با محتوای Base64 | [voice_upload_base64.py](zarincall/services/voice_upload_base64.py) |
| `Voice/Get` | دریافت مشخصات فایل صوتی | مشخصات یک فایل صوتی ذخیره‌شده | [voice_get.py](zarincall/services/voice_get.py) |
| `Voice/Delete` | حذف فایل صوتی | حذف یک فایل صوتی ذخیره‌شده | [voice_delete.py](zarincall/services/voice_delete.py) |
| `Voice/List` | فهرست فایل‌های صوتی | فهرست صفحه‌بندی‌شده‌ی فایل‌های صوتی حساب | [voice_list.py](zarincall/services/voice_list.py) |
| `Voice/Download` | دریافت محتوای فایل صوتی | دریافت نام و محتوای Base64 فایل صوتی | [voice_download.py](zarincall/services/voice_download.py) |
| `Voice/TextToVoice` | تبدیل متن به فایل صوتی | ساخت فایل صوتی از متن با گوینده‌ی آقا یا خانم | [voice_text_to_voice.py](zarincall/services/voice_text_to_voice.py) |

## ۶. راهنمای هر سرویس

### ایجاد نشست — Connection/New

ایجاد توکن موقت برای اتصال سامانه‌ی شما به زرین کال.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `business_id` | `str` | بله | شناسه‌ی کسب‌وکار (UUID) — از پشتیبانی زرین کال دریافت می‌شود | <code dir="ltr">"a3d67f28-94b1-4c5e-8f70-16e2b5c9d84a"</code> |
| `user_id` | `str` | بله | شناسه‌ی کاربر (UUID) | <code dir="ltr">"5b9e3d17-0c84-4f2a-b6d1-7e4a92c8f035"</code> |
| `mobile` | `str` | بله | شماره‌ی موبایل کاربر با صفر ابتدایی | <code dir="ltr">"09120000000"</code> |
| `description` | `str` | بله | شرح نشست | `"اتصال نرم‌افزار فروش"` |

</div>

```python
from zarincall import connection_new

result = connection_new(
    business_id="a3d67f28-94b1-4c5e-8f70-16e2b5c9d84a", user_id="5b9e3d17-0c84-4f2a-b6d1-7e4a92c8f035",
    mobile="09120000000", description="اتصال نرم‌افزار فروش",
)
if result["R_Success"]:
    print(result["Token"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "Token": "c92b7e04-6a1d-4835-b3f9-58d0e7a4162c",
}
```

<div dir="rtl">

> مقدار `BusinessID` را از پشتیبانی زرین کال دریافت کنید. توکن موقت در `connection_confirm` تایید می‌شود.

### تایید نشست — Connection/Confirm

تایید توکن موقت با کد پیامک‌شده و دریافت شناسه‌ی نشست.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `token` | `str` | بله | توکن موقت دریافت‌شده از connection_new | <code dir="ltr">"c92b7e04-6a1d-4835-b3f9-58d0e7a4162c"</code> |
| `verify_code` | `str` | بله | کد پیامک‌شده | <code dir="ltr">"730416"</code> |

</div>

```python
from zarincall import connection_confirm

result = connection_confirm(
    token="c92b7e04-6a1d-4835-b3f9-58d0e7a4162c",
    verify_code="730416",
)
if result["R_Success"]:
    print(result["ID"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "ID": "e1840c6b-2f9d-4a73-95be-c07d3f61a852",
}
```

<div dir="rtl">

### بررسی اعتبار نشست — Connection/IsValid

بررسی معتبر بودن یک نشست.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `id` | `str` | بله | شناسه‌ی نشست (UUID) | <code dir="ltr">"e1840c6b-2f9d-4a73-95be-c07d3f61a852"</code> |

</div>

```python
from zarincall import connection_is_valid

result = connection_is_valid("e1840c6b-2f9d-4a73-95be-c07d3f61a852")
if result["R_Success"]:
    print("نشست معتبر است.")
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
}
```

<div dir="rtl">

این سرویس فیلد نتیجه ندارد؛ نتیجه را از `R_Success` بخوانید.

### پایان نشست — Connection/Terminate

خاتمه دادن به یک نشست.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `user_id` | `str` | بله | شناسه‌ی کاربر (UUID) | <code dir="ltr">"5b9e3d17-0c84-4f2a-b6d1-7e4a92c8f035"</code> |
| `id` | `str` | بله | شناسه‌ی نشست (UUID) | <code dir="ltr">"e1840c6b-2f9d-4a73-95be-c07d3f61a852"</code> |

</div>

```python
from zarincall import connection_terminate

result = connection_terminate(
    user_id="5b9e3d17-0c84-4f2a-b6d1-7e4a92c8f035",
    id="e1840c6b-2f9d-4a73-95be-c07d3f61a852",
)
if result["R_Success"]:
    print("نشست پایان یافت.")
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
}
```

<div dir="rtl">

این سرویس فیلد نتیجه ندارد؛ نتیجه را از `R_Success` بخوانید.

### بررسی اتصال — Connection/Check

بررسی در دسترس بودن سرور زرین کال.

این سرویس پارامتر ورودی ندارد.

</div>

```python
from zarincall import connection_check

result = connection_check()

if result["R_Success"]:
    print(result["R_Message"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

پاسخ سرور فقط یک متن است که با `ok` شروع می‌شود و SDK آن را در `R_Message` می‌گذارد؛ مثل `ok-639337525814345107`.

> **نکته:** این سرویس به کلید نیاز ندارد، پس درستی کلید را نشان نمی‌دهد.

### ارسال پیام صوتی — Message/Send (GET)

ارسال پیام صوتی با متد GET.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `voice_id` | `str` | بله | شناسه‌ی فایل صوتی | `6F2C9A14-73B8-4D05-9E61-C8A7150B3D92` |
| `numbers` | `str` | بله | شماره‌ی گیرنده با صفر ابتدایی | `09120000000` |

</div>

```python
from zarincall import message_send_get

result = message_send_get("6F2C9A14-73B8-4D05-9E61-C8A7150B3D92", "09120000000")

if result["R_Success"]:
    print(result["MsgID"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "MsgID": "A41D7E30-5C96-4B28-8F17-2E90B6D4735C",
}
```

<div dir="rtl">

> **نکته:** این سرویس تماس واقعی برقرار می‌کند و اعتبار حساب شما را مصرف می‌کند. در متد GET، کلید در آدرس ارسال می‌شود و ممکن است در لاگ سرور یا پروکسی بماند؛ نسخه‌ی POST پیشنهاد می‌شود.

### ارسال پیام صوتی — Message/Send (POST)

ارسال پیام صوتی به یک یا چند گیرنده.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `voice_id` | `str` | بله | شناسه‌ی فایل صوتی | <code dir="ltr">"8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13"</code> |
| `numbers` | <code dir="ltr">List[str]</code> | بله | شماره‌ی گیرندگان، موبایل یا تلفن ثابت با صفر ابتدایی | <code dir="ltr">["09120000000"]</code> |

</div>

```python
from zarincall import message_send

result = message_send(
    voice_id="8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13",
    numbers=["09120000000"],
)
if result["R_Success"]:
    print(result["MsgID"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "MsgID": "F47A2C90-51BE-4D68-9E07-3A8C6B1D5E24",
}
```

<div dir="rtl">

> این سرویس تماس واقعی برقرار می‌کند و اعتبار حساب را مصرف می‌کند.

### ارسال پیام صوتی تعاملی — Message/SendIVC (GET)

تماس تعاملی با متد GET.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `voice_id` | `str` | بله | شناسه‌ی فایل صوتی | `6F2C9A14-73B8-4D05-9E61-C8A7150B3D92` |
| `numbers` | `str` | بله | شماره‌ی گیرنده با صفر ابتدایی | `09120000000` |
| `digit` | `int` | بله | عدد تعاملی که مخاطب شماره‌گیری می‌کند | `2` |
| `sms` | `str` | خیر | متن پیامک تعاملی | `درخواست شما ثبت شد.` |

</div>

```python
from zarincall import message_send_ivc_get

result = message_send_ivc_get("6F2C9A14-73B8-4D05-9E61-C8A7150B3D92", "09120000000", 2)

if result["R_Success"]:
    print(result["MsgID"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "MsgID": "A41D7E30-5C96-4B28-8F17-2E90B6D4735C",
}
```

<div dir="rtl">

> **نکته:** این سرویس تماس واقعی برقرار می‌کند و اعتبار حساب شما را مصرف می‌کند. در متد GET، کلید در آدرس ارسال می‌شود و ممکن است در لاگ سرور یا پروکسی بماند؛ نسخه‌ی POST پیشنهاد می‌شود.

### ارسال پیام صوتی تعاملی — Message/SendIVC (POST)

تماس تعاملی با دریافت عدد از مخاطب و ارسال پیامک.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `voice_id` | `str` | بله | شناسه‌ی فایل صوتی | <code dir="ltr">"8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13"</code> |
| `numbers` | <code dir="ltr">List[str]</code> | بله | شماره‌ی گیرندگان، موبایل یا تلفن ثابت با صفر ابتدایی | <code dir="ltr">["09120000000"]</code> |
| `digit` | `int` | بله | عدد تعاملی که مخاطب شماره‌گیری می‌کند | `5` |
| `sms` | `str` | بله | متن پیامک تعاملی | `"درخواست شما ثبت شد."` |

</div>

```python
from zarincall import message_send_ivc

result = message_send_ivc(
    voice_id="8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13", numbers=["09120000000"],
    digit=5, sms="درخواست شما ثبت شد.",
)
if result["R_Success"]:
    print(result["MsgID"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "MsgID": "F47A2C90-51BE-4D68-9E07-3A8C6B1D5E24",
}
```

<div dir="rtl">

> این سرویس تماس واقعی برقرار می‌کند و اعتبار حساب را مصرف می‌کند.

### ارسال پیام صوتی هوشمند — Message/SendSmart

تبدیل متن اختصاصی هر گیرنده به صوت و برقراری تماس.

پارامتر `data` فهرستی از پیام‌هاست (<code dir="ltr">List[Dict[str, Any]]</code>، اجباری) و هر عضو آن با تابع `smart_item` و این پارامترها ساخته می‌شود:

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `text` | `str` | بله | متن اختصاصی گیرنده که به صوت تبدیل می‌شود | `"نوبت شما فردا ساعت ده است."` |
| `number` | `str` | بله | شماره‌ی موبایل یا تلفن ثابت گیرنده با صفر ابتدایی | <code dir="ltr">"09120000000"</code> |
| `gender` | `int` | بله | گوینده: آقا = 1، خانم = 2 | `2` |
| `speech_type` | `int` | بله | موتور تبدیل: هوش مصنوعی = 1، نسل قبل = 2 | `1` |
| `digit` | `int` | بله | عدد تعاملی که مخاطب شماره‌گیری می‌کند | `5` |
| `sms` | <code dir="ltr">Optional[str]</code> | خیر | متن پیامک تعاملی | `"نوبت شما تایید شد."` |

</div>

```python
from zarincall import message_send_smart, smart_item

item = smart_item("نوبت شما فردا ساعت ده است.", "09120000000", gender=2, speech_type=1, digit=5)
result = message_send_smart([item])
if result["R_Success"]:
    print(result["MsgIDs"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "MsgIDs": ["F47A2C90-51BE-4D68-9E07-3A8C6B1D5E24"],
}
```

<div dir="rtl">

> این سرویس تماس واقعی برقرار می‌کند و اعتبار حساب را مصرف می‌کند.

### ارسال کد تایید تلفنی (OTP) — Message/SendOTP

خواندن کد تایید برای گیرنده با تماس تلفنی.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `code` | `str` | بله | کد تاییدی که برای گیرنده خوانده می‌شود | <code dir="ltr">"482913"</code> |
| `number` | `str` | بله | شماره‌ی موبایل یا تلفن ثابت گیرنده با صفر ابتدایی | <code dir="ltr">"09120000000"</code> |

</div>

```python
from zarincall import message_send_otp

result = message_send_otp(code="482913", number="09120000000")
if result["R_Success"]:
    print(result["MsgID"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "MsgID": "F47A2C90-51BE-4D68-9E07-3A8C6B1D5E24",
}
```

<div dir="rtl">

> این سرویس تماس واقعی برقرار می‌کند و اعتبار حساب را مصرف می‌کند. کد را در برنامه‌ی خود تولید و نگه‌داری کنید؛ نمونه‌ی کامل در بخش ۷ آمده است.

### ارسال کد تایید با پیش‌اعلان (OTP2) — Message/SendOTP2

پخش پیام صوتی دلخواه پیش از خواندن کد تایید.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `voice_id` | `str` | بله | شناسه‌ی فایل صوتی پیش‌اعلان | <code dir="ltr">"8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13"</code> |
| `code` | `str` | بله | کد تاییدی که برای گیرنده خوانده می‌شود | <code dir="ltr">"482913"</code> |
| `number` | `str` | بله | شماره‌ی موبایل یا تلفن ثابت گیرنده با صفر ابتدایی | <code dir="ltr">"09120000000"</code> |

</div>

```python
from zarincall import message_send_otp2

result = message_send_otp2(
    voice_id="8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13", code="482913",
    number="09120000000",
)
if result["R_Success"]:
    print(result["MsgID"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "MsgID": "F47A2C90-51BE-4D68-9E07-3A8C6B1D5E24",
}
```

<div dir="rtl">

> این سرویس تماس واقعی برقرار می‌کند و اعتبار حساب را مصرف می‌کند.

### حذف پیام صوتی — Message/Delete

حذف یک پیام ارسالی.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `msg_id` | `str` | بله | شناسه‌ی پیام | <code dir="ltr">"F47A2C90-51BE-4D68-9E07-3A8C6B1D5E24"</code> |

</div>

```python
from zarincall import message_delete

result = message_delete("F47A2C90-51BE-4D68-9E07-3A8C6B1D5E24")
if result["R_Success"]:
    print("پیام حذف شد.")
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
}
```

<div dir="rtl">

این سرویس فیلد نتیجه ندارد؛ نتیجه را از `R_Success` بخوانید.

> این عملیات داده را حذف می‌کند؛ پیش از فراخوانی از درستی شناسه مطمئن شوید.

### دریافت اطلاعات پیام صوتی — Message/Get

وضعیت ارسال و تعداد موفق و ناموفق یک پیام.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `msg_id` | `str` | بله | شناسه‌ی پیام | <code dir="ltr">"F47A2C90-51BE-4D68-9E07-3A8C6B1D5E24"</code> |

</div>

```python
from zarincall import message_get

result = message_get("F47A2C90-51BE-4D68-9E07-3A8C6B1D5E24")
if result["R_Success"]:
    info = result["Data"]
    print(info["SendStatus"], info["RecSuccess"], info["RecFailed"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "Data": {
        "MsgID": "F47A2C90-51BE-4D68-9E07-3A8C6B1D5E24",
        "VoiceID": "8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13",
        "Title": "پیام خوش‌آمد",
        "AddDate": "2026-01-10T09:30:00",
        "AddDateFarsi": "1404/10/20 09:30:00",
        "ScheduleDate": "2026-01-10T09:30:00",
        "ScheduleDateFarsi": "1404/10/20 09:30:00",
        "RecCount": 50,
        "SendStatus": 3,
        "SendDate": "2026-01-10T09:31:00",
        "SendDateFarsi": "1404/10/20 09:31:00",
        "RecSuccess": 48,
        "RecFailed": 2,
        "SendDes": None,
    },
}
```

<div dir="rtl">

> فیلد `SendStatus` یکی از مقدارهای `0`، `1`، `2`، `3`، `4`، `5`، `6` و `8` است.

### دریافت مانده‌ی اعتبار — User/GetPulse

مانده‌ی اعتبار حساب بر حسب پالس.

این سرویس پارامتر ورودی ندارد.

</div>

```python
from zarincall import user_get_pulse

result = user_get_pulse()
if result["R_Success"]:
    print(result["Pulse"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "Pulse": 25000,
}
```

<div dir="rtl">

### انتقال اعتبار به کاربر — User/TransferPulse

انتقال پالس از حساب کسب‌وکار به کاربر زیرمجموعه.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `user_id` | `str` | بله | شناسه‌ی کاربر گیرنده‌ی اعتبار (UUID) | <code dir="ltr">"5b9e3d17-0c84-4f2a-b6d1-7e4a92c8f035"</code> |
| `pulse_amount` | `int` | بله | مقدار پالس برای انتقال | `5000` |
| `description` | `str` | بله | شرح انتقال | `"شارژ حساب کاربر"` |

</div>

```python
from zarincall import user_transfer_pulse

result = user_transfer_pulse(
    user_id="5b9e3d17-0c84-4f2a-b6d1-7e4a92c8f035", pulse_amount=5000,
    description="شارژ حساب کاربر",
)
if result["R_Success"]:
    print("اعتبار منتقل شد.")
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
}
```

<div dir="rtl">

این سرویس فیلد نتیجه ندارد؛ نتیجه را از `R_Success` بخوانید.

> این سرویس اعتبار را از حساب شما منتقل می‌کند؛ پیش از فراخوانی، شناسه‌ی کاربر و مقدار پالس را بررسی کنید.

### ثبت‌نام کاربر — User/SignUp

ثبت‌نام کاربر زیرمجموعه‌ی کسب‌وکار.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `mobile` | `str` | بله | شماره‌ی موبایل کاربر با صفر ابتدایی | <code dir="ltr">"09120000000"</code> |
| `domain` | <code dir="ltr">Optional[str]</code> | خیر | دامنه‌ی کسب‌وکار — از پشتیبانی زرین کال دریافت می‌شود | <code dir="ltr">"zarincall.ir"</code> |
| `owner_code` | <code dir="ltr">Optional[str]</code> | خیر | کد کاربر معرف، برای کارمزد معرفی | <code dir="ltr">"uc2040"</code> |
| `first_name` | <code dir="ltr">Optional[str]</code> | خیر | نام | `"نام کاربر"` |
| `last_name` | <code dir="ltr">Optional[str]</code> | خیر | نام خانوادگی | `"نام خانوادگی کاربر"` |
| `company` | <code dir="ltr">Optional[str]</code> | خیر | نام شرکت یا کسب‌وکار | `"نام شرکت"` |
| `email` | <code dir="ltr">Optional[str]</code> | خیر | آدرس ایمیل | <code dir="ltr">"info@zarincall.ir"</code> |

</div>

```python
from zarincall import user_sign_up

result = user_sign_up(
    mobile="09120000000", domain="zarincall.ir",
    first_name="نام کاربر", last_name="نام خانوادگی کاربر",
)
if result["R_Success"]:
    print(result["ID"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "ID": "5b9e3d17-0c84-4f2a-b6d1-7e4a92c8f035",
}
```

<div dir="rtl">

> مقدار `Domain` را از پشتیبانی زرین کال دریافت کنید.

### بارگذاری فایل صوتی — Voice/UploadBase64

بارگذاری فایل صوتی با محتوای Base64.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `file_name` | `str` | بله | نام فایل همراه با پسوند | <code dir="ltr">"welcome.wav"</code> |
| `file_byte_base64` | `str` | بله | محتوای فایل به‌صورت Base64؛ با read_file_base64 ساخته می‌شود | <code dir="ltr">"UklGRiQAAABXQVZF..."</code> |

</div>

```python
from zarincall import read_file_base64, voice_upload_base64

content = read_file_base64("welcome.wav")
if not content:
    print("فایل صوتی پیدا نشد.")
else:
    result = voice_upload_base64("welcome.wav", content)
    print(result["VoiceID"] if result["R_Success"] else result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "VoiceID": "8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13",
}
```

<div dir="rtl">

> تابع `read_file_base64` محتوای فایل را به Base64 تبدیل می‌کند و اگر فایل پیدا نشود یا قابل خواندن نباشد، رشته‌ی خالی برمی‌گرداند.

### دریافت مشخصات فایل صوتی — Voice/Get

مشخصات یک فایل صوتی ذخیره‌شده.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `voice_id` | `str` | بله | شناسه‌ی فایل صوتی | <code dir="ltr">"8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13"</code> |

</div>

```python
from zarincall import voice_get

result = voice_get("8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13")
if result["R_Success"]:
    info = result["Data"]
    print(info["Title"], info["Duration"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "Data": {
        "VoiceID": "8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13",
        "AddDate": "2026-01-10T09:30:00",
        "AddDateFarsi": "1404/10/20 09:30:00",
        "Title": "پیام خوش‌آمد",
        "Duration": 12,
        "VoiceStatus": 2,
        "MediaTypeName": "audio/wav",
        "DataSize": 192044,
        "StoreForEver": False,
    },
}
```

<div dir="rtl">

> فیلد `VoiceStatus` یکی از مقدارهای `0`، `2` و `3` است.

### حذف فایل صوتی — Voice/Delete

حذف یک فایل صوتی ذخیره‌شده.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `voice_id` | `str` | بله | شناسه‌ی فایل صوتی | <code dir="ltr">"8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13"</code> |

</div>

```python
from zarincall import voice_delete

result = voice_delete("8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13")
if result["R_Success"]:
    print("فایل صوتی حذف شد.")
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
}
```

<div dir="rtl">

این سرویس فیلد نتیجه ندارد؛ نتیجه را از `R_Success` بخوانید.

> این عملیات داده را حذف می‌کند؛ پیش از فراخوانی از درستی شناسه مطمئن شوید.

### فهرست فایل‌های صوتی — Voice/List

فهرست صفحه‌بندی‌شده‌ی فایل‌های صوتی حساب.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `add_date_from` | <code dir="ltr">Optional[str]</code> | خیر | فیلتر از تاریخ (date-time میلادی) | <code dir="ltr">"2026-01-01T00:00:00"</code> |
| `add_date_to` | <code dir="ltr">Optional[str]</code> | خیر | فیلتر تا تاریخ (date-time میلادی) | <code dir="ltr">"2026-01-31T23:59:59"</code> |
| `voice_status` | <code dir="ltr">Optional[int]</code> | خیر | فیلتر وضعیت؛ یکی از 0، 2 و 3 | `2` |
| `page` | `int` | خیر | شماره‌ی صفحه؛ پیش‌فرض 1 | `1` |
| `page_size` | `int` | خیر | تعداد در هر صفحه؛ پیش‌فرض 100 | `20` |
| `search` | <code dir="ltr">Optional[str]</code> | خیر | کلیدواژه برای جستجو | `"خوش‌آمد"` |

</div>

```python
from zarincall import voice_list

result = voice_list(page=1, page_size=20)
if result["R_Success"]:
    for voice in result["DataList"]:
        print(voice["VoiceID"], voice["Title"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "DataList": [
        {
            "VoiceID": "8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13",
            "AddDate": "2026-01-10T09:30:00",
            "AddDateFarsi": "1404/10/20 09:30:00",
            "Title": "پیام خوش‌آمد",
            "Duration": 12,
            "VoiceStatus": 2,
            "MediaTypeName": "audio/wav",
            "DataSize": 192044,
            "StoreForEver": False,
        }
    ],
}
```

<div dir="rtl">

> همه‌ی پارامترها اختیاری هستند. `VoiceStatus` یکی از مقدارهای `0`، `2` و `3` است.

### دریافت محتوای فایل صوتی — Voice/Download

دریافت نام و محتوای Base64 فایل صوتی.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `voice_id` | `str` | بله | شناسه‌ی فایل صوتی | <code dir="ltr">"8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13"</code> |

</div>

```python
import base64

from zarincall import voice_download

result = voice_download("8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13")
if result["R_Success"]:
    with open("welcome.wav", "wb") as file:
        file.write(base64.b64decode(result["FileByteBase64"]))
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "FileName": "welcome.wav",
    "FileByteBase64": "UklGRiQAAABXQVZF...",
}
```

<div dir="rtl">

### تبدیل متن به فایل صوتی — Voice/TextToVoice

ساخت فایل صوتی از متن با گوینده‌ی آقا یا خانم.

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `title` | `str` | بله | عنوان فایل صوتی | `"پیام خوش‌آمد"` |
| `gender` | `int` | بله | گوینده: آقا = 1، خانم = 2 | `2` |
| `text` | `str` | بله | متنی که به صوت تبدیل می‌شود | `"به خانواده‌ی مشتریان ما خوش آمدید."` |
| `save_days` | `int` | بله | مدت نگه‌داری فایل به روز؛ 0 یعنی فقط تبدیل | `7` |
| `speech_type` | `int` | بله | موتور تبدیل: هوش مصنوعی = 1، نسل قبل = 2 | `1` |

</div>

```python
from zarincall import voice_text_to_voice

result = voice_text_to_voice(
    title="پیام خوش‌آمد", gender=2, text="به خانواده‌ی مشتریان ما خوش آمدید.",
    save_days=7, speech_type=1,
)
if result["R_Success"]:
    print(result["VoiceID"])
else:
    print(result["R_Message"] or result["R_Error"])
```

<div dir="rtl">

نمونه‌ی خروجی:

</div>

```python
{
    "R_Success": True,
    "R_Code": 200,
    "R_Error": None,
    "R_Message": None,
    "VoiceID": "8C1F6A52-7D3E-4B90-A6C4-2E5B9D0F7A13",
    "VoiceBase64": None,
}
```

<div dir="rtl">

> با `save_days` بزرگ‌تر از صفر، شناسه‌ی فایل در `VoiceID` و با `save_days=0`، محتوای فایل در `VoiceBase64` برمی‌گردد.

## ۷. سناریوهای پرکاربرد

در هر سه سناریو، ورودی پیش از ارسال بررسی می‌شود تا اعتبار حساب بابت درخواست نامعتبر مصرف نشود، هر مرحله یک فراخوانی دارد و با ناموفق بودن هر مرحله، برنامه پیام را نمایش می‌دهد و متوقف می‌شود.

### ورود با کد تایید تلفنی

کد با `secrets` در برنامه‌ی شما تولید و همراه با زمان انقضا ذخیره می‌شود. کد پس از مصرف حذف می‌شود و ارسال مجدد تا ۶۰ ثانیه ممکن نیست.

</div>

```python
import secrets
import time
from zarincall import message_send_otp
codes = {}  # فقط برای تست؛ در محیط عملیاتی از session یا Redis استفاده کنید


def send_code(number):
    if not (number.isascii() and number.isdigit() and len(number) == 11 and number[0] == "0"):
        return "شماره‌ی گیرنده معتبر نیست."
    if number in codes and time.time() < codes[number]["resend_at"]:
        return "برای ارسال مجدد کمی صبر کنید."
    code = str(100000 + secrets.randbelow(900000))
    result = message_send_otp(code, number)
    if not result["R_Success"]:
        return f"ارسال انجام نشد: {result['R_Message'] or result['R_Error']}"
    codes[number] = {"code": code, "resend_at": time.time() + 60, "expires_at": time.time() + 120}
    return "کد تایید ارسال شد."


def check_code(number, user_code):
    saved = codes.get(number)
    if not saved or saved["code"] != user_code or time.time() > saved["expires_at"]:
        return False
    del codes[number]
    return True
```

<div dir="rtl">

در Django یا Flask، کد را در session یا Redis نگه دارید و تعداد دفعات ورود کد نادرست را محدود کنید.

> **هشدار:** کد تایید را در پاسخ HTTP یا لاگ برنگردانید.

### پیام صوتی از روی متن

متن به فایل صوتی تبدیل می‌شود، شناسه‌ی فایل به سرویس ارسال داده می‌شود و `MsgID` برای دریافت وضعیت نگه‌داری می‌شود.

</div>

```python
from zarincall import message_get, message_send, voice_text_to_voice


def send_text(text, numbers):
    if not text.strip() or not numbers:
        return print("متن و شماره‌ی گیرندگان را وارد کنید.")
    voice = voice_text_to_voice("پیام خوش‌آمد", 2, text, save_days=7, speech_type=1)
    if not voice["R_Success"]:
        return print("ساخت فایل صوتی انجام نشد:", voice["R_Message"] or voice["R_Error"])
    sent = message_send(voice["VoiceID"], numbers)
    if not sent["R_Success"]:
        return print("ارسال انجام نشد:", sent["R_Message"] or sent["R_Error"])
    return sent["MsgID"]  # این شناسه را در پایگاه داده نگه دارید


# در یک درخواست جداگانه و پس از ارسال
def show_status(msg_id):
    result = message_get(msg_id)
    if not result["R_Success"]:
        return print("دریافت وضعیت انجام نشد:", result["R_Message"] or result["R_Error"])
    info = result["Data"]
    print("موفق:", info["RecSuccess"], "ناموفق:", info["RecFailed"])
```

<div dir="rtl">

### بررسی مانده‌ی اعتبار پیش از ارسال گروهی

حداقل اعتبار را متناسب با تعداد گیرندگان و نیاز برنامه‌ی خود تعیین کنید.

</div>

```python
from zarincall import message_send, user_get_pulse

MIN_PULSE = 1000  # حداقل اعتبار مورد نیاز برنامه‌ی شما


def send_group(voice_id, numbers):
    if not voice_id or not numbers:
        return "شناسه‌ی فایل صوتی و شماره‌ی گیرندگان را وارد کنید."
    balance = user_get_pulse()
    if not balance["R_Success"]:
        return f"دریافت اعتبار انجام نشد: {balance['R_Message'] or balance['R_Error']}"
    if balance["Pulse"] < MIN_PULSE:
        return "اعتبار حساب برای این ارسال کافی نیست."
    result = message_send(voice_id, numbers)
    if not result["R_Success"]:
        return f"ارسال انجام نشد: {result['R_Message'] or result['R_Error']}"
    return f"پیام ارسال شد. شناسه‌ی پیام: {result['MsgID']}"
```

<div dir="rtl">

## ۸. بررسی اتصال و کلید

این دو گام هیچ تماسی برقرار نمی‌کنند.

**گام اول، مسیر شبکه:**

</div>

```bash
curl https://ws.zarincall.ir/apiv2/Connection/Check
```

<div dir="rtl">

پاسخ متنی که با `ok` شروع می‌شود یعنی سرور در دسترس است. این سرویس به کلید نیاز ندارد، پس درستی کلید را نشان نمی‌دهد. همین بررسی با سرویس `Connection/Check` در خود SDK هم انجام می‌شود.

**گام دوم، درستی کلید:**

</div>

```python
from zarincall import user_get_pulse

result = user_get_pulse()

if result["R_Success"]:
    print("کلید معتبر است. مانده‌ی اعتبار:", result["Pulse"])
else:
    print(f"{result['R_Message'] or result['R_Error']} (code: {result['R_Code']})")
```

<div dir="rtl">

کد `403` یعنی کلید نامعتبر است یا IP سرور شما برای آن کلید مجاز نیست.

## ۹. مدیریت خطا

فقط `R_Success` را بررسی کنید:

- مقدار `R_Success = True` یعنی سرویس موفق بوده و فیلدهای نتیجه قابل استفاده‌اند.
- هر چیزی غیر از آن یعنی ناموفق؛ دلیل در `R_Message` یا `R_Error` و کد آن در `R_Code` است.
- مقدار `R_Code = 403` یعنی کلید نامعتبر است یا محدودیت IP آن اجازه‌ی دسترسی نمی‌دهد.

پاسخ سرور با هر کد HTTP، حتی ۴۰۳، با همین ساختار برمی‌گردد.

خطاهای رایج:

| وضعیت | راه‌حل |
|---|---|
| کلید تنظیم نشده است | متغیر محیطی `ZARINCALL_TOKEN` را تنظیم و برنامه را دوباره اجرا کنید |
| مسیر خروجی سرور بسته است | دسترسی خروجی سرور به `ws.zarincall.ir` روی پورت 443 را باز کنید |
| `SSLError` روی سیستم‌های قدیمی | `certifi` را با `pip install --upgrade certifi` به‌روز کنید و `SSL_VERIFY` را روشن نگه دارید |

> فراخوانی را در حلقه‌ی بی‌نهایت قرار ندهید. تلاش مجدد خودکار توصیه نمی‌شود، چون هر فراخوانی هزینه دارد.

## ۱۰. نکات امنیتی و عملیاتی

- این SDK را فقط سمت سرور (Django، Flask، FastAPI یا سرویس پس‌زمینه) اجرا کنید. آن را در برنامه‌ی توزیع‌شده به کاربر نهایی (اپ دسکتاپ، اسکریپت یا فایل PyInstaller) قرار ندهید، چون کلید از فایل توزیع‌شده قابل استخراج است.
- کلید را در گیت نگذارید؛ از متغیر محیطی یا فایل <code dir="ltr">.env</code> خارج از مخزن استفاده کنید.
- پس از تحویل پروژه کلید را حذف کنید تا مالک پروژه کلید خودش را بسازد.
- روی فرم‌ها قفل ضد ارسال دوباره بگذارید.
- ورودی کاربر را پیش از ارسال اعتبارسنجی کنید.
- این SDK همگام (sync) است. در کد async آن را با `asyncio.to_thread` یا `run_in_executor` صدا بزنید:

</div>

```python
result = await asyncio.to_thread(message_send_otp, "482913", "09120000000")
```

<div dir="rtl">

## ۱۱. پشتیبانی و منابع

- وب‌سایت: https://www.zarincall.ir
- پنل کاربری: https://my.zarincall.ir
- نمونه‌کد سایر زبان‌ها: https://ws.zarincall.ir/code
- محیط تست: https://ws.zarincall.ir/test
- OpenAPI: https://ws.zarincall.ir/json
- مستندات Postman: https://documenter.getpostman.com/view/15680541/TzRPjUYw
- مخزن: https://github.com/zarincall/python-sdk
- تعرفه‌ها: [zarincall.ir/pricing](https://www.zarincall.ir/pricing/)
- تلفن: `90009955`
- ایمیل: info@zarincall.ir
- نشانی: تهران، خیابان مطهری، پلاک ۲۸
- شبکه‌های اجتماعی: [تلگرام](https://t.me/zarincall)، [بله](https://ble.ir/zarincall)، [روبیکا](https://rubika.ir/zarincall)، [اینستاگرام](https://instagram.com/zarincall)، [لینکدین](https://linkedin.com/company/zarincall)

</div>
