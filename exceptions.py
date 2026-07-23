"""
Custom DRF exception handler.

Wraps every error response — validation, auth, throttling, 404s,
uncaught 500s — in one consistent envelope so the frontend never has
to branch on response shape depending on which layer raised the error:

{
    "error": {
        "code": "validation_error",
        "message": "Human-readable summary.",
        "details": { ... field-level errors, if any ... }
    }
}
"""
import logging

from rest_framework.views import exception_handler as drf_exception_handler

logger = logging.getLogger("django")

_DEFAULT_MESSAGES = {
    400: "The request could not be processed.",
    401: "Authentication is required to access this resource.",
    403: "You do not have permission to perform this action.",
    404: "The requested resource was not found.",
    405: "This method is not allowed on this endpoint.",
    429: "Too many requests. Please try again shortly.",
    500: "An unexpected error occurred. Please try again.",
}


def _error_code_for_status(status_code: int) -> str:
    return {
        400: "validation_error",
        401: "authentication_failed",
        403: "permission_denied",
        404: "not_found",
        405: "method_not_allowed",
        429: "rate_limited",
        500: "server_error",
    }.get(status_code, "error")


def custom_exception_handler(exc, context):
    response = drf_exception_handler(exc, context)

    if response is None:
        # Unhandled exception (e.g. a bug) — log it, never leak internals to the client.
        logger.exception("Unhandled exception in %s", context.get("view"))
        return None

    detail = response.data

    if isinstance(detail, dict) and "detail" in detail and len(detail) == 1:
        message = str(detail["detail"])
        details = None
    else:
        message = _DEFAULT_MESSAGES.get(response.status_code, "An error occurred.")
        details = detail

    response.data = {
        "error": {
            "code": _error_code_for_status(response.status_code),
            "message": message,
            "details": details,
        }
    }
    return response
