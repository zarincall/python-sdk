"""
ZarinCall Python SDK — انتقال اعتبار به کاربر

https://www.zarincall.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/User/TransferPulse"

# مهلت پیش‌فرض این سرویس به ثانیه — سرویس سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def user_transfer_pulse(
    user_id: str,
    pulse_amount: int,
    description: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    انتقال پالس از حساب کسب‌وکار به کاربر زیرمجموعه

    این سرویس اعتبار را از حساب شما منتقل می‌کند.

    :param user_id: شناسه‌ی کاربر گیرنده‌ی اعتبار (UUID)
    :param pulse_amount: مقدار پالس برای انتقال
    :param description: شرح انتقال
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۳۰ ثانیه، چون سرویس سبک است
    :return: نتیجه در result["success"]؛ این سرویس data ندارد
    """
    return request(URL, {
        "UserID": user_id,
        "PulseAmount": pulse_amount,
        "Description": description,
    }, timeout=timeout)
