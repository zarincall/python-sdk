"""
ZarinCall Python SDK
نمونه‌ی استفاده؛ ارسال کد تایید تلفنی (OTP)

https://www.zarincall.ir
"""

from zarincall import message_send_otp

# شماره‌ی خودتان را وارد کنید؛ این فراخوانی تماس واقعی برقرار می‌کند
result = message_send_otp("482913", "09120000000")

if not result["R_Success"]:
    print(f"ارسال انجام نشد: {result['R_Message'] or result['R_Error']} (code: {result['R_Code']})")
else:
    print(f"کد تایید ارسال شد. شناسه‌ی پیام: {result['MsgID']}")
