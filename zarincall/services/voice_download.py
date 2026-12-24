"""
ZarinCall Python SDK — دریافت محتوای فایل صوتی

https://www.zarincall.ir
"""

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Voice/Download"

# مهلت پیش‌فرض این سرویس به ثانیه — محتوای فایل حجیم است
TIMEOUT = 120


def voice_download(voice_id: str, timeout: int = TIMEOUT) -> ApiResult:
    """
    دریافت نام و محتوای Base64 فایل صوتی

    :param voice_id: شناسه‌ی فایل صوتی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۱۲۰ ثانیه، چون محتوای فایل حجیم است
    :return: نام فایل در result["data"]["FileName"] و محتوای Base64 در
        result["data"]["FileByteBase64"]
    """
    return request(URL, {
        "VoiceId": voice_id,
    }, timeout=timeout)
