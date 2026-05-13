
from django.core.mail import send_mail


def send_email(to, subject, content):
    send_mail(
        subject,
        message=content,
        from_email="dostonbek04@gmail.com",
        recipient_list=[to],
        fail_silently=False,
    )