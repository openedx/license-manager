import os

from license_manager.settings.base import *
import tempfile

# API GATEWAY Settings
API_GATEWAY_URL = 'api.gateway.url'

# In-memory SQLite by default. The MySQL migration check in CI
# (.github/workflows/mysql8-migrations-check.yml) overrides these through the
# DB_* environment variables to point at a real MySQL 8 server.
DATABASES = {
    'default': {
        'ENGINE': os.environ.get('DB_ENGINE', 'django.db.backends.sqlite3'),
        'NAME': os.environ.get('DB_NAME', ':memory:'),
        'USER': os.environ.get('DB_USER', ''),
        'PASSWORD': os.environ.get('DB_PASSWORD', ''),
        'HOST': os.environ.get('DB_HOST', ''),
        'PORT': os.environ.get('DB_PORT', ''),
    },
}

# BEGIN CELERY
CELERY_TASK_ALWAYS_EAGER = True
results_dir = tempfile.TemporaryDirectory()
CELERY_RESULT_BACKEND = f'file://{results_dir.name}'
# END CELERY

# Increase throttle thresholds for tests
REST_FRAMEWORK['DEFAULT_THROTTLE_RATES'] = {
    'anon': '2400/minute',
    'user_burst': '120/second',
    'user_sustained': '2400/minute',
}

# Make some loggers less noisy (useful during test failure)
import logging

for logger_to_silence in ['faker', 'jwkest', 'edx_rest_framework_extensions']:
    logging.getLogger(logger_to_silence).setLevel(logging.WARNING)
# Specifically silence license manager event_utils warnings
logging.getLogger('event_utils').setLevel(logging.ERROR)

# Django Admin Settings
VALIDATE_FORM_EXTERNAL_FIELDS = False
DEBUG = False

# Disable toolbar callback
DEBUG_TOOLBAR_CONFIG = {
    "SHOW_TOOLBAR_CALLBACK": False,
}
