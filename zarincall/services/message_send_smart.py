"""
ZarinCall Python SDK — ارسال پیام صوتی هوشمند

https://www.zarincall.ir
"""

from typing import Any, Dict, List, Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Message/SendSmart"

# مهلت پیش‌فرض این سرویس به ثانیه — تبدیل متن هر گیرنده به صوت زمان‌بر است
TIMEOUT = 120


def smart_item(
    text: str,
    number: str,
    gender: int,
    speech_type: int,
    digit: int,
    sms: Optional[str] = None,
) -> Dict[str, Any]:
    """
    ساخت یک عضو از فهرست پیام‌های هوشمند

    :param text: متن اختصاصی گیرنده که به صوت تبدیل می‌شود
    :param number: شماره‌ی موبایل یا تلفن ثابت گیرنده با صفر ابتدایی
    :param gender: گوینده: آقا = 1، خانم = 2
    :param speech_type: موتور تبدیل: هوش مصنوعی = 1، نسل قبل = 2
    :param digit: عدد تعاملی که مخاطب شماره‌گیری می‌کند
    :param sms: متن پیامک تعاملی (اختیاری)
    :return: یک عضو آماده برای پارامتر data در message_send_smart
    """
    item: Dict[str, Any] = {
        "Text": text,
        "Number": number,
        "Gender": gender,
        "SpeechType": speech_type,
        "Digit": digit,
    }

    # متن پیامک فقط در صورت داشتن مقدار اضافه می‌شود
    if sms is not None:
        item["Sms"] = sms

    return item


def message_send_smart(data: List[Dict[str, Any]], timeout: int = TIMEOUT) -> ApiResult:
    """
    تبدیل متن اختصاصی هر گیرنده به صوت و برقراری تماس

    این سرویس تماس واقعی برقرار می‌کند و اعتبار حساب را مصرف می‌کند.

    :param data: فهرست پیام‌ها؛ هر عضو با smart_item ساخته می‌شود
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۱۲۰ ثانیه، چون تبدیل متن هر گیرنده به
        صوت زمان‌بر است
    :return: فهرست شناسه‌ی پیام‌ها در result["data"]["MsgIDs"]
    """
    return request(URL, {
        "Data": data,
    }, timeout=timeout)
