"""
ZarinCall Python SDK — ثبت‌نام کاربر

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/User/SignUp"


def user_sign_up(
    mobile: str,
    domain: Optional[str] = None,
    owner_code: Optional[str] = None,
    first_name: Optional[str] = None,
    last_name: Optional[str] = None,
    company: Optional[str] = None,
    email: Optional[str] = None,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    ثبت‌نام کاربر زیرمجموعه‌ی کسب‌وکار

    :param mobile: شماره‌ی موبایل کاربر با صفر ابتدایی
    :param domain: دامنه‌ی کسب‌وکار — از پشتیبانی زرین کال دریافت می‌شود (اختیاری)
    :param owner_code: کد کاربر معرف، برای کارمزد معرفی (اختیاری)
    :param first_name: نام (اختیاری)
    :param last_name: نام خانوادگی (اختیاری)
    :param company: نام شرکت یا کسب‌وکار (اختیاری)
    :param email: آدرس ایمیل (اختیاری)
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: شناسه‌ی کاربر در result["data"]["ID"]
    """
    return request(URL, {
        "Mobile": mobile,
        "Domain": domain,
        "OwnerCode": owner_code,
        "FirstName": first_name,
        "LastName": last_name,
        "Company": company,
        "Email": email,
    }, timeout=timeout)
