"""
ZarinCall Python SDK — پایان نشست

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Connection/Terminate"


def connection_terminate(user_id: str, id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    خاتمه دادن به یک نشست

    :param user_id: شناسه‌ی کاربر (UUID)
    :param id: شناسه‌ی نشست (UUID)
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["success"]؛ این سرویس data ندارد
    """
    return request(URL, {
        "UserID": user_id,
        "ID": id,
    }, timeout=timeout)
