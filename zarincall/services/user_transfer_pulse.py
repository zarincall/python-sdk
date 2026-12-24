"""
ZarinCall Python SDK — انتقال اعتبار به کاربر

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/User/TransferPulse"


def user_transfer_pulse(
    user_id: str,
    pulse_amount: int,
    description: str,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    انتقال پالس از حساب کسب‌وکار به کاربر زیرمجموعه

    این سرویس اعتبار را از حساب شما منتقل می‌کند.

    :param user_id: شناسه‌ی کاربر گیرنده‌ی اعتبار (UUID)
    :param pulse_amount: مقدار پالس برای انتقال
    :param description: شرح انتقال
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["success"]؛ این سرویس data ندارد
    """
    return request(URL, {
        "UserID": user_id,
        "PulseAmount": pulse_amount,
        "Description": description,
    }, timeout=timeout)
