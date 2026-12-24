"""
ZarinCall Python SDK — ارسال پیام صوتی تعاملی

https://www.zarincall.ir
"""

from typing import List, Optional

from .. import config
from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Message/SendIVC"


def message_send_ivc(
    voice_id: str,
    numbers: List[str],
    digit: int,
    sms: str,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    تماس تعاملی با دریافت عدد از مخاطب و ارسال پیامک

    این سرویس تماس واقعی برقرار می‌کند و اعتبار حساب را مصرف می‌کند.

    :param voice_id: شناسه‌ی فایل صوتی
    :param numbers: شماره‌ی گیرندگان، موبایل یا تلفن ثابت با صفر ابتدایی
    :param digit: عدد تعاملی که مخاطب شماره‌گیری می‌کند
    :param sms: متن پیامک تعاملی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: شناسه‌ی پیام در result["data"]["MsgID"]
    """
    return request(URL, {
        "VoiceId": voice_id,
        "Numbers": numbers,
        "Digit": digit,
        "Sms": sms,
    }, timeout=timeout)


def message_send_ivc_get(voice_id: str, numbers: str, digit: int, sms: Optional[str] = None, timeout: Optional[int] = None) -> ApiResult:
    """
    ارسال پیام صوتی با متد GET

    کلید در آدرس ارسال می‌شود و ممکن است در لاگ سرور یا پروکسی بماند؛ message_send پیشنهاد می‌شود.

    :param voice_id: شناسه‌ی فایل صوتی
    :param numbers: شماره‌ی گیرنده با صفر ابتدایی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: شناسه‌ی پیام در result["data"]["MsgID"]
    """
    return request(URL, {
        "apikey": config.TOKEN,
        "voiceId": voice_id,
        "numbers": numbers,
        "digit": digit,
        "sms": sms,
    }, timeout, method="GET")
