"""
ZarinCall Python SDK
بررسی اتصال

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Connection/Check"


def connection_check(timeout: Optional[int] = None) -> ApiResult:
    """
    بررسی در دسترس بودن سرور زرین کال

    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: متن پاسخ سرور در result["R_Message"]
    """
    return request(URL, {}, timeout, method="GET")
