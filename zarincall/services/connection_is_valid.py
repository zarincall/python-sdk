"""
ZarinCall Python SDK — بررسی اعتبار نشست

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Connection/IsValid"


def connection_is_valid(id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    بررسی معتبر بودن یک نشست

    :param id: شناسه‌ی نشست (UUID)
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["success"]؛ این سرویس data ندارد
    """
    return request(URL, {
        "ID": id,
    }, timeout=timeout)
