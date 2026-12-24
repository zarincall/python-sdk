"""
ZarinCall Python SDK — فهرست فایل‌های صوتی

https://www.zarincall.ir
"""

from typing import Optional

from .. import config
from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Voice/List"

# مهلت پیش‌فرض این سرویس به ثانیه — سرویس سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def voice_list(
    add_date_from: Optional[str] = None,
    add_date_to: Optional[str] = None,
    voice_status: Optional[int] = None,
    page: int = 1,
    page_size: int = 100,
    search: Optional[str] = None,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    فهرست صفحه‌بندی‌شده‌ی فایل‌های صوتی حساب

    فیلدهای DataList:
    - VoiceID: شناسه‌ی فایل صوتی
    - AddDate / AddDateFarsi: تاریخ درج به میلادی و شمسی
    - Title: عنوان فایل صوتی
    - Duration: مدت به ثانیه
    - VoiceStatus: عدد صحیح (0، 2، 3)
    - MediaTypeName: نوع محتوا
    - DataSize: حجم به بایت
    - StoreForEver: وضعیت ذخیره‌ی بلندمدت

    :param add_date_from: فیلتر از تاریخ (date-time میلادی) (اختیاری)
    :param add_date_to: فیلتر تا تاریخ (date-time میلادی) (اختیاری)
    :param voice_status: فیلتر وضعیت؛ یکی از 0، 2 و 3 (اختیاری)
    :param page: شماره‌ی صفحه؛ پیش‌فرض 1
    :param page_size: تعداد در هر صفحه؛ پیش‌فرض 100
    :param search: کلیدواژه برای جستجو (اختیاری)
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۳۰ ثانیه، چون سرویس سبک است
    :return: فهرست فایل‌ها در result["data"]["DataList"]
    """
    return request(URL, {
        "AddDateFrom": add_date_from,
        "AddDateTo": add_date_to,
        "VoiceStatus": voice_status,
        "Page": page,
        "PageSize": page_size,
        "Search": search,
    }, timeout=timeout)
