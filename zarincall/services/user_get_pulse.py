"""
ZarinCall Python SDK — دریافت مانده‌ی اعتبار

https://www.zarincall.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/User/GetPulse"

# مهلت پیش‌فرض این سرویس به ثانیه — سرویس سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def user_get_pulse(timeout: int = TIMEOUT) -> ApiResult:
    """
    مانده‌ی اعتبار حساب بر حسب پالس

    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۳۰ ثانیه، چون سرویس سبک است
    :return: مانده‌ی اعتبار در result["data"]["Pulse"]
    """
    return request(URL, {}, timeout=timeout)
