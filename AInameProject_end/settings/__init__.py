from datetime import timedelta

DB_URI = "mysql+aiomysql://root:213546@127.0.0.1:3306/ainame_project?charset=utf8mb4"

MAIL_USERNAME = "1044696157@qq.com"
MAIL_PASSWORD = "icesktantlopbdjf"
MAIL_FROM = "1044696157@qq.com"
MAIL_PORT = 587
MAIL_SERVER = "smtp.qq.com"
MAIL_FROM_NAME = "zhi liao ke tang"
MAIL_STARTTLS = True
MAIL_SSL_TLS = False

JWT_SECRET_KEY = "a-very-long-secret-key-for-jwt-authentication-that-is-at-least-32-characters-long"
JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=15)
JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30)
