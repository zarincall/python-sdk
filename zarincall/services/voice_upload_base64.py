"""
ZarinCall Python SDK — بارگذاری فایل صوتی

https://www.zarincall.ir
"""

import base64
import os

from ..core import ApiResult, request

URL = "https://ws.zarincall.ir/apiv2/Voice/UploadBase64"

# مهلت پیش‌فرض این سرویس به ثانیه — محتوای فایل حجیم است
TIMEOUT = 120


def read_file_base64(file_path: str) -> str:
    """
    خواندن فایل و تبدیل محتوای آن به Base64

    :param file_path: مسیر فایل صوتی
    :return: محتوای Base64؛ اگر فایل پیدا نشود یا قابل خواندن نباشد، رشته‌ی خالی
    """
    if not os.path.isfile(file_path) or not os.access(file_path, os.R_OK):
        return ""

    with open(file_path, "rb") as file:
        return base64.b64encode(file.read()).decode("ascii")


def voice_upload_base64(
    file_name: str,
    file_byte_base64: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    بارگذاری فایل صوتی با محتوای Base64

    :param file_name: نام فایل همراه با پسوند
    :param file_byte_base64: محتوای فایل به‌صورت Base64؛ با read_file_base64 ساخته می‌شود
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس ۱۲۰ ثانیه، چون محتوای فایل حجیم است
    :return: شناسه‌ی فایل صوتی در result["data"]["VoiceID"]
    """
    return request(URL, {
        "FileName": file_name,
        "FileByteBase64": file_byte_base64,
    }, timeout=timeout)
