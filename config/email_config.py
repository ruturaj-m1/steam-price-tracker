from config.config import Config

class EmailConfig:

    SMTP_SERVER = Config.settings["email"]["smtp_server"]

    SMTP_PORT = Config.settings["email"]["smtp_port"]

    EMAIL = Config.EMAIL

    PASSWORD = Config.EMAIL_PASSWORD