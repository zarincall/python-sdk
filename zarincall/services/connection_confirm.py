"""
ZarinCall Python SDK — تایید نشست

https://www.zarincall.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Connection/Confirm"

# مهلت پیش‌فرض این سرویس به ثانیه — سرویس سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def connection_confirm(
    token: str,
    verify_code: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    تایید توکن موقت با کد پیامک‌شده و دریافت شناسه‌ی نشست

    :param token: توکن موقت دریافت‌شده از connection_new
    :param verify_code: کد پیامک‌شده
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۳۰ ثانیه، چون سرویس سبک است
    :return: شناسه‌ی نشست در result["data"]["ID"]
    """
    return request(URL, {
        "Token": token,
        "VerifyCode": verify_code,
    }, timeout=timeout)
