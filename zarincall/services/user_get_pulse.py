"""
ZarinCall Python SDK — دریافت مانده‌ی اعتبار

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/User/GetPulse"


def user_get_pulse(timeout: Optional[int] = None) -> ApiResult:
    """
    مانده‌ی اعتبار حساب بر حسب پالس

    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مانده‌ی اعتبار در result["data"]["Pulse"]
    """
    return request(URL, {}, timeout=timeout)
