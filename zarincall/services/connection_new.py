"""
ZarinCall Python SDK — ایجاد نشست

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Connection/New"


def connection_new(
    business_id: str,
    user_id: str,
    mobile: str,
    description: str,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    ایجاد توکن موقت برای اتصال سامانه‌ی شما به زرین کال

    :param business_id: شناسه‌ی کسب‌وکار (UUID) — از پشتیبانی زرین کال دریافت می‌شود
    :param user_id: شناسه‌ی کاربر (UUID)
    :param mobile: شماره‌ی موبایل کاربر با صفر ابتدایی
    :param description: شرح نشست
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: توکن موقت در result["data"]["Token"]
    """
    return request(URL, {
        "BusinessID": business_id,
        "UserID": user_id,
        "Mobile": mobile,
        "Description": description,
    }, timeout=timeout)
