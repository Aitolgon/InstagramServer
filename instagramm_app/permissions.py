from rest_framework.permissions import BasePermission


class IsUserPermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.is_authenticated:
            return True
        return False

class IsOwnerPermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user


class IsCommentOwnerPermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user