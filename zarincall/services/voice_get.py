"""
ZarinCall Python SDK — دریافت مشخصات فایل صوتی

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Voice/Get"


def voice_get(voice_id: str, timeout: Optional[int] = None) -> ApiResult:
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
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مشخصات فایل در result["data"]["Data"]
    """
    return request(URL, {
        "VoiceID": voice_id,
    }, timeout=timeout)
