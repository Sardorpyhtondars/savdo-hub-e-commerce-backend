import os
from pathlib import Path

import environ

BASE_DIR = Path(__file__).resolve().parent.parent

env = environ.Env()

env_path = os.path.join(BASE_DIR, 'core', '.env')
if not os.path.exists(env_path):
    env_path = os.path.join(BASE_DIR, '.env')

if os.path.exists(env_path):
    environ.Env.read_env(env_path)
else:
    print("⚠️  Warning: .env file not found!")

SECRET_KEY = env.str('SECRET_KEY', default='unsafe-secret-key')
DEBUG = env.bool('DEBUG', default=False)
ALLOWED_HOSTS = env.list('ALLOWED_HOSTS', default=['localhost', '127.0.0.1'])

DB_NAME = env.str('DB_NAME', default='savdo_db')
DB_USER = env.str('DB_USER', default='postgres')
DB_PASSWORD = env.str('DB_PASSWORD', default='')
DB_HOST = env.str('DB_HOST', default='127.0.0.1')
DB_PORT = env.str('DB_PORT', default='5432')
DB_SSLMODE = env.str('DB_SSLMODE', default='prefer')

TELEGRAM_BOT_TOKEN = env.str('TELEGRAM_BOT_TOKEN', default='')
TELEGRAM_CHANNEL_ID = env.str('TELEGRAM_CHANNEL_ID', default='')