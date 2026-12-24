"""
ZarinCall Python SDK — بررسی اعتبار نشست

https://www.zarincall.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Connection/IsValid"

# مهلت پیش‌فرض این سرویس به ثانیه — سرویس سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def connection_is_valid(id: str, timeout: int = TIMEOUT) -> ApiResult:
    """
    بررسی معتبر بودن یک نشست

    :param id: شناسه‌ی نشست (UUID)
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۳۰ ثانیه، چون سرویس سبک است
    :return: نتیجه در result["success"]؛ این سرویس data ندارد
    """
    return request(URL, {
        "ID": id,
    }, timeout=timeout)
