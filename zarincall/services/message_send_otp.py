"""
ZarinCall Python SDK — ارسال کد تایید تلفنی (OTP)

https://www.zarincall.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Message/SendOTP"

# مهلت پیش‌فرض این سرویس به ثانیه — سرویس سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def message_send_otp(code: str, number: str, timeout: int = TIMEOUT) -> ApiResult:
    """
    خواندن کد تایید برای گیرنده با تماس تلفنی

    این سرویس تماس واقعی برقرار می‌کند و اعتبار حساب را مصرف می‌کند.

    :param code: کد تاییدی که برای گیرنده خوانده می‌شود
    :param number: شماره‌ی موبایل یا تلفن ثابت گیرنده با صفر ابتدایی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۳۰ ثانیه، چون سرویس سبک است
    :return: شناسه‌ی پیام در result["data"]["MsgID"]
    """
    return request(URL, {
        "Code": code,
        "Number": number,
    }, timeout=timeout)
