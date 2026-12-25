"""
ZarinCall Python SDK
هسته؛ تنها فایلی که درخواست HTTP ارسال می‌کند

https://www.zarincall.ir
"""

import re
from typing import Any, Dict, Optional

import requests
import urllib3

from . import config

# اگر اعتبارسنجی SSL خاموش باشد، هشدار InsecureRequestWarning در هر درخواست چاپ می‌شود.
# فقط همین‌جا و فقط در همین حالت ساکت می‌شود؛ خاموش کردن SSL_VERIFY امنیت ارتباط را از بین می‌برد.
if not config.SSL_VERIFY:
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

ApiResult = Dict[str, Any]

# پیام پیش‌فرض خطا پیش از دریافت پاسخ سرور
DEFAULT_MESSAGE = "درخواست ناموفق بود."

# پیام کلیدی که قابل قرار گرفتن در هدر نیست؛ مقدار کلید در پیام نمی‌آید
INVALID_TOKEN_MESSAGE = "کلید قالب درستی ندارد؛ آن را دوباره از پنل https://my.zarincall.ir کپی کنید."

def error(message: str, code: int = 0) -> ApiResult:
    """ساخت خروجی خطا با همان فیلدهای وضعیت OpenAPI"""
    return {
        "R_Success": False,
        "R_Code": code,
        "R_Error": None,
        "R_Message": message,
    }


def request(
    url: str,
    payload: Dict[str, Any],
    timeout: Optional[int] = None,
    method: str = "POST",
) -> ApiResult:
    """
    ارسال درخواست به وب‌سرویس‌های زرین کال

    :param url: آدرس کامل و ثابت سرویس
    :param payload: ورودی سرویس؛ در POST بدنه‌ی JSON و در GET پارامترهای آدرس
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :param method: متد HTTP
    :return: dict با کلیدهای R_Success / R_Code / R_Error / R_Message و فیلدهای نتیجه، با همان نام OpenAPI
    """
    # ۱) نمونه‌ی خروجی — قبل از try ساخته می‌شود و در هر شرایطی همین برگردانده می‌شود
    result = error(DEFAULT_MESSAGE)

    try:
        # ۲) ارتباط با سرور
        # کلید با نویسه‌ی غیرمجاز پیش از ارسال رد می‌شود، چون متن خطای requests مقدار هدر را دارد
        token = str(config.TOKEN or "").strip()
        if not re.fullmatch("[ -~]*", token):
            raise ValueError(INVALID_TOKEN_MESSAGE)

        # پارامترهای بدون مقدار ارسال نمی‌شوند؛ درخواست GET بدنه و هدر Content-Type ندارد
        fields = {key: value for key, value in payload.items() if value is not None}
        is_get = method == "GET"

        response = requests.request(
            method,
            url,
            params=fields if is_get else None,
            json=None if is_get else fields,
            headers={"Accept": "application/json", "Authorization": f"Bearer {token}"},
            timeout=config.TIMEOUT if timeout is None else timeout,
            verify=config.SSL_VERIFY,
        )

        # پاسخ سرور، با هر کد HTTP، همان‌طور که رسیده برگردانده می‌شود
        # JSON نامعتبر یا بدون R_Success → استثنا → except
        # تنها پاسخ متنی، Connection/Check است که با ok شروع می‌شود؛ متن آن در R_Message می‌آید
        text = response.text.strip().strip('"')
        is_text = url.endswith("/Connection/Check") and text.startswith("ok")
        answer = (
            {"R_Success": True, "R_Code": 0, "R_Error": None, "R_Message": text}
            if is_text
            else response.json()
        )

        if not isinstance(answer, dict) or not isinstance(answer.get("R_Success"), bool):
            raise ValueError("پاسخ سرور قالب استاندارد ندارد.")

        # پر کردن result — آخرین دستور داخل try
        result = answer

    except Exception as exc:
        # ۳) هر خطایی (اتصال، Timeout، SSL، JSON نامعتبر) — فقط R_Message پر می‌شود
        # متن خطای requests آدرس کامل را دارد؛ پارامترهای آن، از جمله کلید، حذف می‌شود
        result["R_Message"] = re.sub(r"\?\S*", "", str(exc)) or type(exc).__name__

    # ۴) تنها نقطه‌ی بازگشت
    return result
