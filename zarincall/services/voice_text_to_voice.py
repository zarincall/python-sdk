"""
ZarinCall Python SDK — تبدیل متن به فایل صوتی

https://www.zarincall.ir
"""

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Voice/TextToVoice"

# مهلت پیش‌فرض این سرویس به ثانیه — تبدیل متن به صوت زمان‌بر است
TIMEOUT = 120


def voice_text_to_voice(
    title: str,
    gender: int,
    text: str,
    save_days: int,
    speech_type: int,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    ساخت فایل صوتی از متن با گوینده‌ی آقا یا خانم

    :param title: عنوان فایل صوتی
    :param gender: گوینده: آقا = 1، خانم = 2
    :param text: متنی که به صوت تبدیل می‌شود
    :param save_days: مدت نگه‌داری فایل به روز؛ 0 یعنی فقط تبدیل
    :param speech_type: موتور تبدیل: هوش مصنوعی = 1، نسل قبل = 2
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۱۲۰ ثانیه، چون تبدیل متن به صوت
        زمان‌بر است
    :return: با save_days بزرگ‌تر از صفر، شناسه در result["data"]["VoiceID"] و با save_days=0،
        محتوای Base64 در result["data"]["VoiceBase64"]
    """
    return request(URL, {
        "Title": title,
        "Gender": gender,
        "Text": text,
        "SaveDays": save_days,
        "SpeechType": speech_type,
    }, timeout=timeout)
