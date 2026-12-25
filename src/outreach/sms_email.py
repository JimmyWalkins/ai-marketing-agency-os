# Compliant outreach stubs for SMS (Twilio) and Email (SendGrid)
# IMPORTANT: Only use with consented leads. No pure cold spam.

import os

def send_sms(to: str, body: str, from_number: str = None):
    """Send SMS via Twilio. Requires TWILIO_ACCOUNT_SID, AUTH_TOKEN, FROM_NUMBER."""
    # from twilio.rest import Client
    # client = Client(os.getenv('TWILIO_ACCOUNT_SID'), os.getenv('TWILIO_AUTH_TOKEN'))
    # message = client.messages.create(body=body, from_=from_number or os.getenv('TWILIO_FROM'), to=to)
    print(f"[STUB] SMS to {to}: {body}")
    return {"status": "queued", "channel": "sms"}

def send_email(to: str, subject: str, body: str):
    """Send email via SendGrid."""
    # import sendgrid
    # from sendgrid.helpers.mail import Mail
    # sg = sendgrid.SendGridAPIClient(os.getenv('SENDGRID_API_KEY'))
    # message = Mail(from_email='agency@yourdomain.com', to_emails=to, subject=subject, html_content=body)
    # response = sg.send(message)
    print(f"[STUB] Email to {to}: {subject}")
    return {"status": "queued", "channel": "email"}

def auto_responder(lead: dict):
    """Personalized first response based on lead data."""
    name = lead.get('name', 'there')
    business = lead.get('business', 'your business')
    sms_body = f"Hi {name}, thanks for your interest in growing {business}! Quick question — what's your biggest marketing challenge right now? Reply STOP to opt out."
    email_body = f"<p>Hi {name},</p><p>We reviewed {business} and have some ideas to boost local leads...</p>"
    # Check consent flag
    if lead.get('consent_sms'):
        send_sms(lead['phone'], sms_body)
    if lead.get('consent_email'):
        send_email(lead['email'], f"Growth ideas for {business}", email_body)
    return "responded"
