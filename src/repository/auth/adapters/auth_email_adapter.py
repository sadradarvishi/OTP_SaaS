import asyncio
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from src.configs.config import settings
from src.models.dtos.auth.repository.auth_repository_interface_dto import (
    SendOTPByEmailCommandDTO,
)


class AuthEmailAdapter:
    async def send_otp_by_email(self, command_dto: SendOTPByEmailCommandDTO) -> None:
        subject = "Your one-time password"
        body = f"Your OTP is: {command_dto.otp}\n\nDo not share this code."
        await asyncio.to_thread(
            self._send_sync,
            to_email=command_dto.email,
            subject=subject,
            body=body,
            sender_email=settings.sender_email,
            smtp_host=settings.smtp_host,
            smtp_port=settings.smtp_port,
            smtp_username=settings.smtp_username,
            smtp_password=settings.smtp_password,
        )

    def _send_sync(
        self,
        to_email: str,
        subject: str,
        body: str,
        sender_email: str,
        smtp_host: str,
        smtp_port: int,
        smtp_username: str,
        smtp_password: str,
    ) -> None:
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_username, smtp_password)
            server.send_message(msg)