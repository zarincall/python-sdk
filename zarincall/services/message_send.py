"""
ZarinCall Python SDK — ارسال پیام صوتی

https://www.zarincall.ir
"""

from typing import List

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Message/Send"

# مهلت پیش‌فرض این سرویس به ثانیه — ارسال به یک یا چند گیرنده زمان‌بر است
TIMEOUT = 120


def message_send(
    voice_id: str,
    numbers: List[str],
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    ارسال پیام صوتی به یک یا چند گیرنده

    این سرویس تماس واقعی برقرار می‌کند و اعتبار حساب را مصرف می‌کند.

    :param voice_id: شناسه‌ی فایل صوتی
    :param numbers: شماره‌ی گیرندگان، موبایل یا تلفن ثابت با صفر ابتدایی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۱۲۰ ثانیه، چون ارسال به یک یا چند
        گیرنده زمان‌بر است
    :return: شناسه‌ی پیام در result["data"]["MsgID"]
    """
    return request(URL, {
        "VoiceId": voice_id,
        "Numbers": numbers,
    }, timeout=timeout)
