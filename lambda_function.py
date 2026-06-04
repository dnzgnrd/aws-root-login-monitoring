import json
from datetime import datetime, timezone, timedelta
import boto3

def lambda_handler(event, context):

    event_time = event.get("time")
    if event_time:
        dt = datetime.fromisoformat(event_time.replace("Z", "+00:00"))
    else:
        dt = datetime.now(timezone.utc)

    tr_time = dt + timedelta(hours=3)
    formatted_time = tr_time.strftime("%Y-%m-%d %H:%M:%S")

    detail = event.get("detail", {})
    user = detail.get("userIdentity", {})
    resp = detail.get("responseElements", {})
    extra = detail.get("additionalEventData", {})

    user_type    = user.get("type", "Bilinmiyor")
    user_name    = user.get("userName") or "Root hesabi"
    source_ip    = detail.get("sourceIPAddress", "Bilinmiyor")
    region       = event.get("region", "Bilinmiyor")
    account      = event.get("account", "Bilinmiyor")

    login_raw    = resp.get("ConsoleLogin", "Bilinmiyor")
    login_result = "Basarisiz" if login_raw == "Failure" else "Basarili"

    mfa_raw      = extra.get("MFAUsed", "Bilinmiyor")
    mfa_used     = "Evet" if mfa_raw == "Yes" else "Hayir"

    message = f"""
AWS Guvenlik Uyarisi

Giris sonucu : {login_result}
Kullanici    : {user_type} - {user_name}
IP adresi    : {source_ip}
MFA          : {mfa_used}
Zaman (TR)   : {formatted_time}
Region       : {region}
Hesap        : {account}
"""

    sns = boto3.client("sns")
    sns.publish(
        TopicArn="arn:aws:sns:us-east-1:501671505163:security-alerts",
        Subject="AWS Guvenlik Uyarisi - " + login_result,
        Message=message
    )

    return {
        "statusCode": 200,
        "body": json.dumps("Notification sent")
    }