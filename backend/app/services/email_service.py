from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from enum import Enum


class EmailType(str, Enum):
    WELCOME = "welcome"
    PASSWORD_RESET = "password_reset"
    NOTIFICATION = "notification"
    HOMEWORK_REMINDER = "homework_reminder"
    SYSTEM_ALERT = "system_alert"


class EmailContent(BaseModel):
    subject: str
    body: str
    html_body: Optional[str] = None


class EmailMessage(BaseModel):
    to: List[EmailStr]
    cc: Optional[List[EmailStr]] = None
    bcc: Optional[List[EmailStr]] = None
    subject: str
    body: str
    html_body: Optional[str] = None


class EmailService:
    def __init__(self):
        self.smtp_host = None
        self.smtp_port = None
        self.smtp_user = None
        self.smtp_password = None
        self.from_email = None
        self.enabled = False

    def configure(self, smtp_host: str, smtp_port: int, smtp_user: str, 
                  smtp_password: str, from_email: str):
        self.smtp_host = smtp_host
        self.smtp_port = smtp_port
        self.smtp_user = smtp_user
        self.smtp_password = smtp_password
        self.from_email = from_email
        self.enabled = True

    async def send_email(self, message: EmailMessage) -> bool:
        if not self.enabled:
            print(f"Email disabled. Would send to {message.to}: {message.subject}")
            return True

        try:
            import aiosmtplib
            from email.mime.text import MIMEText
            from email.mime.multipart import MIMEMultipart

            msg = MIMEMultipart('alternative')
            msg['Subject'] = message.subject
            msg['From'] = self.from_email
            msg['To'] = ', '.join(message.to)

            if message.cc:
                msg['Cc'] = ', '.join(message.cc)

            part1 = MIMEText(message.body, 'plain', 'utf-8')
            msg.attach(part1)

            if message.html_body:
                part2 = MIMEText(message.html_body, 'html', 'utf-8')
                msg.attach(part2)

            recipients = message.to
            if message.cc:
                recipients.extend(message.cc)
            if message.bcc:
                recipients.extend(message.bcc)

            await aiosmtplib.send(
                message=msg,
                hostname=self.smtp_host,
                port=self.smtp_port,
                username=self.smtp_user,
                password=self.smtp_password
            )

            return True
        except Exception as e:
            print(f"Failed to send email: {str(e)}")
            return False

    def render_welcome_email(self, username: str) -> EmailContent:
        subject = "欢迎使用乡村教师教学助手"
        body = f"""
        尊敬的 {username}：

        您好！感谢您注册乡村教师教学助手。

        我们致力于为乡村教师提供优质的AI教学辅助工具，帮助您更高效地完成备课和教学工作。

        主要功能包括：
        • AI教案生成 - 快速生成完整的教学方案
        • 智能习题推荐 - 根据知识点生成练习题
        • 作业智能批改 - AI辅助快速批改作业
        • 学情数据分析 - 可视化学生学习数据

        如果您在使用过程中有任何问题，欢迎随时联系我们。

        祝您工作顺利！

        乡村教师教学助手团队
        {datetime.now().strftime('%Y年%m月%d日')}
        """

        html_body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <h2 style="color: #1E3A5F;">欢迎使用乡村教师教学助手</h2>
                <p>尊敬的 <strong>{username}</strong>：</p>
                <p>您好！感谢您注册乡村教师教学助手。</p>
                <p>我们致力于为乡村教师提供优质的AI教学辅助工具，帮助您更高效地完成备课和教学工作。</p>
                <h3>主要功能包括：</h3>
                <ul>
                    <li>AI教案生成 - 快速生成完整的教学方案</li>
                    <li>智能习题推荐 - 根据知识点生成练习题</li>
                    <li>作业智能批改 - AI辅助快速批改作业</li>
                    <li>学情数据分析 - 可视化学生学习数据</li>
                </ul>
                <p>如果您在使用过程中有任何问题，欢迎随时联系我们。</p>
                <p style="margin-top: 30px;">祝您工作顺利！</p>
                <p>乡村教师教学助手团队<br>
                {datetime.now().strftime('%Y年%m月%d日')}</p>
            </div>
        </body>
        </html>
        """

        return EmailContent(subject=subject, body=body, html_body=html_body)

    def render_password_reset_email(self, username: str, reset_token: str) -> EmailContent:
        subject = "密码重置 - 乡村教师教学助手"
        reset_link = f"https://yourdomain.com/reset-password?token={reset_token}"
        
        body = f"""
        尊敬的 {username}：

        您正在请求重置密码。请在24小时内点击以下链接重置密码：

        {reset_link}

        如果您没有请求重置密码，请忽略此邮件。

        祝您工作顺利！

        乡村教师教学助手团队
        """

        html_body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <h2 style="color: #1E3A5F;">密码重置</h2>
                <p>尊敬的 <strong>{username}</strong>：</p>
                <p>您正在请求重置密码。请在24小时内点击以下按钮重置密码：</p>
                <p style="text-align: center; margin: 30px 0;">
                    <a href="{reset_link}" style="background: #1E3A5F; color: white; padding: 12px 30px; text-decoration: none; border-radius: 6px;">重置密码</a>
                </p>
                <p>如果按钮无法点击，请复制以下链接到浏览器打开：</p>
                <p style="word-break: break-all; color: #666;">{reset_link}</p>
                <p style="margin-top: 20px; color: #999;">如果您没有请求重置密码，请忽略此邮件。</p>
                <p style="margin-top: 30px;">祝您工作顺利！</p>
                <p>乡村教师教学助手团队</p>
            </div>
        </body>
        </html>
        """

        return EmailContent(subject=subject, body=body, html_body=html_body)

    def render_notification_email(self, username: str, title: str, content: str) -> EmailContent:
        subject = f"通知：{title} - 乡村教师教学助手"
        
        body = f"""
        尊敬的 {username}：

        您有一条新通知：

        {title}

        {content}

        请登录系统查看详情。

        祝您工作顺利！

        乡村教师教学助手团队
        """

        html_body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <h2 style="color: #1E3A5F;">您有一条新通知</h2>
                <p>尊敬的 <strong>{username}</strong>：</p>
                <div style="background: #f5f5f5; padding: 15px; border-radius: 8px; margin: 20px 0;">
                    <h3 style="margin-top: 0;">{title}</h3>
                    <p>{content}</p>
                </div>
                <p>请登录系统查看详情。</p>
                <p style="margin-top: 30px;">祝您工作顺利！</p>
                <p>乡村教师教学助手团队</p>
            </div>
        </body>
        </html>
        """

        return EmailContent(subject=subject, body=body, html_body=html_body)


email_service = EmailService()


async def send_welcome_email(to_email: str, username: str) -> bool:
    content = email_service.render_welcome_email(username)
    message = EmailMessage(
        to=[to_email],
        subject=content.subject,
        body=content.body,
        html_body=content.html_body
    )
    return await email_service.send_email(message)


async def send_password_reset_email(to_email: str, username: str, token: str) -> bool:
    content = email_service.render_password_reset_email(username, token)
    message = EmailMessage(
        to=[to_email],
        subject=content.subject,
        body=content.body,
        html_body=content.html_body
    )
    return await email_service.send_email(message)


async def send_notification_email(to_email: str, username: str, title: str, content: str) -> bool:
    email_content = email_service.render_notification_email(username, title, content)
    message = EmailMessage(
        to=[to_email],
        subject=email_content.subject,
        body=email_content.body,
        html_body=email_content.html_body
    )
    return await email_service.send_email(message)
