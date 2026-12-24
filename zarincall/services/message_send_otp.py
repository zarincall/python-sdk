"""
ZarinCall Python SDK
ارسال کد تایید تلفنی (OTP)

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Message/SendOTP"


def message_send_otp(code: str, number: str, timeout: Optional[int] = None) -> ApiResult:
    """
    خواندن کد تایید برای گیرنده با تماس تلفنی

    :param code: کد تاییدی که برای گیرنده خوانده می‌شود
    :param number: شماره‌ی موبایل یا تلفن ثابت گیرنده با صفر ابتدایی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: شناسه‌ی پیام در result["data"]["MsgID"]
    """
    return request(URL, {
        "Code": code,
        "Number": number,
    }, timeout)
