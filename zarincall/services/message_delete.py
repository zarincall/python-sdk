"""
ZarinCall Python SDK — حذف پیام صوتی

https://www.zarincall.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Message/Delete"

# مهلت پیش‌فرض این سرویس به ثانیه — سرویس سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def message_delete(msg_id: str, timeout: int = TIMEOUT) -> ApiResult:
    """
    حذف یک پیام ارسالی

    این عملیات داده را حذف می‌کند؛ پیش از فراخوانی از درستی شناسه مطمئن شوید.

    :param msg_id: شناسه‌ی پیام
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۳۰ ثانیه، چون سرویس سبک است
    :return: نتیجه در result["success"]؛ این سرویس data ندارد
    """
    return request(URL, {
        "MsgID": msg_id,
    }, timeout=timeout)
