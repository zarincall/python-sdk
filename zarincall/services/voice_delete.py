"""
ZarinCall Python SDK — حذف فایل صوتی

https://www.zarincall.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Voice/Delete"

# مهلت پیش‌فرض این سرویس به ثانیه — سرویس سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def voice_delete(voice_id: str, timeout: int = TIMEOUT) -> ApiResult:
    """
    حذف یک فایل صوتی ذخیره‌شده

    این عملیات داده را حذف می‌کند؛ پیش از فراخوانی از درستی شناسه مطمئن شوید.

    :param voice_id: شناسه‌ی فایل صوتی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۳۰ ثانیه، چون سرویس سبک است
    :return: نتیجه در result["success"]؛ این سرویس data ندارد
    """
    return request(URL, {
        "VoiceID": voice_id,
    }, timeout=timeout)
