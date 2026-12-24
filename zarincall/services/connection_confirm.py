"""
ZarinCall Python SDK — تایید نشست

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Connection/Confirm"


def connection_confirm(
    token: str,
    verify_code: str,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    تایید توکن موقت با کد پیامک‌شده و دریافت شناسه‌ی نشست

    :param token: توکن موقت دریافت‌شده از connection_new
    :param verify_code: کد پیامک‌شده
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: شناسه‌ی نشست در result["data"]["ID"]
    """
    return request(URL, {
        "Token": token,
        "VerifyCode": verify_code,
    }, timeout=timeout)
