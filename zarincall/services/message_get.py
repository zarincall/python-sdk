"""
ZarinCall Python SDK — دریافت اطلاعات پیام صوتی

https://www.zarincall.ir
"""

from typing import Optional

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Message/Get"


def message_get(msg_id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    وضعیت ارسال و تعداد موفق و ناموفق یک پیام

    فیلدهای Data:
    - MsgID: شناسه‌ی پیام
    - VoiceID: شناسه‌ی فایل صوتی
    - Title: عنوان پیام
    - AddDate / AddDateFarsi: تاریخ ثبت به میلادی و شمسی
    - ScheduleDate / ScheduleDateFarsi: تاریخ تنظیم‌شده برای ارسال به میلادی و شمسی
    - RecCount: تعداد درخواست
    - SendStatus: عدد صحیح (0، 1، 2، 3، 4، 5، 6، 8)
    - SendDate / SendDateFarsi: تاریخ انجام ارسال به میلادی و شمسی
    - RecSuccess: تعداد ارسال موفق
    - RecFailed: تعداد ارسال ناموفق
    - SendDes: شرح ارسال

    :param msg_id: شناسه‌ی پیام
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: اطلاعات پیام در result["data"]["Data"]
    """
    return request(URL, {
        "MsgID": msg_id,
    }, timeout=timeout)
