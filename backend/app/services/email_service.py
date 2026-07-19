"""Email Service for sending notifications"""
import aiosmtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from ..config import settings


async def send_email(
    recipient: str,
    subject: str,
    body: str,
    html: bool = False
) -> bool:
    """Send email notification"""
    try:
        message = MIMEMultipart("alternative")
        message["Subject"] = subject
        message["From"] = settings.smtp_from_email
        message["To"] = recipient
        
        if html:
            part = MIMEText(body, "html")
        else:
            part = MIMEText(body, "plain")
        
        message.attach(part)
        
        async with aiosmtplib.SMTP(hostname=settings.smtp_server, port=settings.smtp_port) as smtp:
            await smtp.login(settings.smtp_username, settings.smtp_password)
            await smtp.send_message(message)
        
        return True
    except Exception as e:
        print(f"Error sending email: {str(e)}")
        return False


async def send_reminder_email(
    recipient: str,
    folio_number: str,
    company_name: str,
    case_description: str
) -> bool:
    """Send reminder email for a case"""
    
    subject = f"Reminder: Action required for {folio_number}"
    
    body = f"""
    Dear Team,
    
    This is a reminder for the following case:
    
    Folio Number: {folio_number}
    Company: {company_name}
    Description: {case_description}
    
    Please take necessary action.
    
    Regards,
    VSS CRM System
    """
    
    return await send_email(recipient, subject, body)
