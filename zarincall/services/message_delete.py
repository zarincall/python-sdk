"""
ZarinCall Python SDK — حذف پیام صوتی

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Message/Delete"


def message_delete(msg_id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    حذف یک پیام ارسالی

    این عملیات داده را حذف می‌کند؛ پیش از فراخوانی از درستی شناسه مطمئن شوید.

    :param msg_id: شناسه‌ی پیام
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["success"]؛ این سرویس data ندارد
    """
    return request(URL, {
        "MsgID": msg_id,
    }, timeout=timeout)
