"""
ZarinCall Python SDK — ارسال کد تایید با پیش‌اعلان (OTP2)

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Message/SendOTP2"


def message_send_otp2(
    voice_id: str,
    code: str,
    number: str,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    پخش پیام صوتی دلخواه پیش از خواندن کد تایید

    این سرویس تماس واقعی برقرار می‌کند و اعتبار حساب را مصرف می‌کند.

    :param voice_id: شناسه‌ی فایل صوتی پیش‌اعلان
    :param code: کد تاییدی که برای گیرنده خوانده می‌شود
    :param number: شماره‌ی موبایل یا تلفن ثابت گیرنده با صفر ابتدایی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: شناسه‌ی پیام در result["data"]["MsgID"]
    """
    return request(URL, {
        "VoiceId": voice_id,
        "Code": code,
        "Number": number,
    }, timeout=timeout)
