from .base import *  # noqa: F401,F403
from .base import INSTALLED_APPS

DEBUG = True

INSTALLED_APPS += ["django_extensions"]

# django-debug-toolbar style app timing isn't wired in to keep Phase 1 lean;
# django-extensions (shell_plus, runserver_plus) is enough for local dev.

INTERNAL_IPS = ["127.0.0.1"]

# Relaxed throttles locally so manual API testing isn't rate-limited.
REST_FRAMEWORK_DEV_OVERRIDES = {
    "auth": "1000/min",
    "otp": "1000/min",
}
from .base import REST_FRAMEWORK  # noqa: E402

REST_FRAMEWORK = {**REST_FRAMEWORK, "DEFAULT_THROTTLE_RATES": REST_FRAMEWORK_DEV_OVERRIDES}

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
