import smtplib
from email.mime.text import MIMEText

from config.email_config import EmailConfig
from utils.logger import Logger

logger = Logger.get_logger()

class EmailService:

    def __init__(self):
        self.smtp_server = EmailConfig.SMTP_SERVER
        self.smtp_port = EmailConfig.SMTP_PORT
        self.sender_email = EmailConfig.EMAIL
        self.password = EmailConfig.PASSWORD

    def send_price_alert(self, recipient_email: str, game_details: dict):

        body = (
            f"Steam Price Alert\n\n"
            f"Game: {game_details['game_name']}\n"
            f"Current Price: {game_details['current_price']}\n"
            f"Original Price: {game_details['original_price']}\n"
            f"Discount: {game_details['discount']}%\n\n"
            f"Buy it here: {game_details['url']}\n"
        )

        message = MIMEText(body, "plain")

        message["Subject"] = (
            f"🔥Steam Price Drop: "
            f"{game_details['game_name']}"
        )

        message["From"] = self.sender_email
        message["To"] = recipient_email

        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.password)
                server.sendmail(self.sender_email, recipient_email, message.as_string())
            logger.info(f"Email sent to {recipient_email}")

        except Exception as e:
            logger.error(e)
            raise