from services.email_service import EmailService

def test_email_service_creation():
    service = EmailService()
    assert service.smtp_server is not None
    assert service.smtp_port is not None