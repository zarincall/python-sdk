"""
ZarinCall Python SDK — پایان نشست

https://www.zarincall.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Connection/Terminate"

# مهلت پیش‌فرض این سرویس به ثانیه — سرویس سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def connection_terminate(user_id: str, id: str, timeout: int = TIMEOUT) -> ApiResult:
    """
    خاتمه دادن به یک نشست

    :param user_id: شناسه‌ی کاربر (UUID)
    :param id: شناسه‌ی نشست (UUID)
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۳۰ ثانیه، چون سرویس سبک است
    :return: نتیجه در result["success"]؛ این سرویس data ندارد
    """
    return request(URL, {
        "UserID": user_id,
        "ID": id,
    }, timeout=timeout)
