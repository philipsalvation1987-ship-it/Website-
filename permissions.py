"""
Shared permission classes.

Feature apps (accounts, transactions, cards, ...) compose these rather
than each re-implementing ownership checks — one audited implementation
of "does this belong to the requesting user" instead of N slightly
different ones.
"""
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsOwner(BasePermission):
    """
    Object-level permission: only the object's owner may access it.

    Assumes the model instance exposes a `user` field. Feature apps
    with a different owner field name should subclass and override
    `get_owner`.
    """

    message = "You do not have permission to access this resource."

    def has_object_permission(self, request, view, obj):
        return self.get_owner(obj) == request.user

    def get_owner(self, obj):
        return getattr(obj, "user", None)


class IsOwnerOrReadOnly(IsOwner):
    """Owner has full access; anyone authenticated gets read-only access."""

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return super().has_object_permission(request, view, obj)


class IsStaffUser(BasePermission):
    """Restricts access to staff/admin accounts — the base for Phase 9's admin panel."""

    message = "This action requires staff privileges."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_staff)
