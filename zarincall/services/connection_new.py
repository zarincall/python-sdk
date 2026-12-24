"""
ZarinCall Python SDK — ایجاد نشست

https://www.zarincall.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Connection/New"

# مهلت پیش‌فرض این سرویس به ثانیه — سرویس سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def connection_new(
    business_id: str,
    user_id: str,
    mobile: str,
    description: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    ایجاد توکن موقت برای اتصال سامانه‌ی شما به زرین کال

    :param business_id: شناسه‌ی کسب‌وکار (UUID) — از پشتیبانی زرین کال دریافت می‌شود
    :param user_id: شناسه‌ی کاربر (UUID)
    :param mobile: شماره‌ی موبایل کاربر با صفر ابتدایی
    :param description: شرح نشست
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۳۰ ثانیه، چون سرویس سبک است
    :return: توکن موقت در result["data"]["Token"]
    """
    return request(URL, {
        "BusinessID": business_id,
        "UserID": user_id,
        "Mobile": mobile,
        "Description": description,
    }, timeout=timeout)
