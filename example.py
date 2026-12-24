"""
ZarinCall Python SDK
نمونه‌ی استفاده؛ ارسال کد تایید تلفنی (OTP)

https://www.zarincall.ir
"""

from zarincall import message_send_otp

# شماره‌ی خودتان را وارد کنید؛ این فراخوانی تماس واقعی برقرار می‌کند
result = message_send_otp("482913", "09120000000")

if not result["success"]:
    print(f"ارسال انجام نشد: {result['message']} (code: {result['code']})")
else:
    print(f"کد تایید ارسال شد. شناسه‌ی پیام: {result['data']['MsgID']}")
