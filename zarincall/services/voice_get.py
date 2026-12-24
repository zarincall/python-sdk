"""
ZarinCall Python SDK — دریافت مشخصات فایل صوتی

https://www.zarincall.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Voice/Get"

# مهلت پیش‌فرض این سرویس به ثانیه — سرویس سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def voice_get(voice_id: str, timeout: int = TIMEOUT) -> ApiResult:
    """
    مشخصات یک فایل صوتی ذخیره‌شده

    فیلدهای Data:
    - VoiceID: شناسه‌ی فایل صوتی
    - AddDate / AddDateFarsi: تاریخ درج به میلادی و شمسی
    - Title: عنوان فایل صوتی
    - Duration: مدت به ثانیه
    - VoiceStatus: عدد صحیح (0، 2، 3)
    - MediaTypeName: نوع محتوا
    - DataSize: حجم به بایت
    - StoreForEver: وضعیت ذخیره‌ی بلندمدت

    :param voice_id: شناسه‌ی فایل صوتی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۳۰ ثانیه، چون سرویس سبک است
    :return: مشخصات فایل در result["data"]["Data"]
    """
    return request(URL, {
        "VoiceID": voice_id,
    }, timeout=timeout)
