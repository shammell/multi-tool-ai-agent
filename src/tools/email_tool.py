import smtplib
import asyncio
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from .base import BaseTool
from ..schemas.tool_schemas import EmailInput, EmailOutput


class EmailTool(BaseTool):
    def __init__(self, smtp_host: str, smtp_port: int, username: str, password: str, use_tls: bool = True):
        super().__init__("email")
        self.smtp_host = smtp_host
        self.smtp_port = smtp_port
        self.username = username
        self.password = password
        self.use_tls = use_tls

    async def execute(self, input_data: EmailInput) -> EmailOutput:
        try:
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(None, self._send_sync, input_data)
            return result
        except Exception as e:
            return EmailOutput(
                status="failed",
                recipient=input_data.recipient,
                subject=input_data.subject,
                message=str(e),
            )

    def _send_sync(self, input_data: EmailInput) -> EmailOutput:
        try:
            msg = MIMEMultipart("alternative")
            msg["Subject"] = input_data.subject
            msg["From"] = self.username
            msg["To"] = input_data.recipient

            part1 = MIMEText(input_data.body, "plain")
            msg.attach(part1)

            if input_data.html_body:
                part2 = MIMEText(input_data.html_body, "html")
                msg.attach(part2)

            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                if self.use_tls:
                    server.starttls()
                server.login(self.username, self.password)
                server.sendmail(self.username, input_data.recipient, msg.as_string())

            return EmailOutput(
                status="sent",
                recipient=input_data.recipient,
                subject=input_data.subject,
                message="Email sent successfully",
            )
        except Exception as e:
            raise ValueError(f"Email send failed: {str(e)}")

    async def validate_input(self, input_data: dict) -> EmailInput:
        return EmailInput(**input_data)
