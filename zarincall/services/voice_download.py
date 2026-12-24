"""
ZarinCall Python SDK — دریافت محتوای فایل صوتی

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Voice/Download"


def voice_download(voice_id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    دریافت نام و محتوای Base64 فایل صوتی

    :param voice_id: شناسه‌ی فایل صوتی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نام فایل در result["data"]["FileName"] و محتوای Base64 در
        result["data"]["FileByteBase64"]
    """
    return request(URL, {
        "VoiceId": voice_id,
    }, timeout=timeout)
