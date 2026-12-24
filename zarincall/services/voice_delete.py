"""
ZarinCall Python SDK — حذف فایل صوتی

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Voice/Delete"


def voice_delete(voice_id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    حذف یک فایل صوتی ذخیره‌شده

    این عملیات داده را حذف می‌کند؛ پیش از فراخوانی از درستی شناسه مطمئن شوید.

    :param voice_id: شناسه‌ی فایل صوتی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["success"]؛ این سرویس data ندارد
    """
    return request(URL, {
        "VoiceID": voice_id,
    }, timeout=timeout)
