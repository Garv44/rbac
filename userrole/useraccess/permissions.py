from rest_framework.permissions import BasePermission
from .services import PermissionService
from .selectors import get_user_org_permissions
from .utils import get_org_id_from_request


class RBACPermission(BasePermission):

    def has_permission(self, request, view):
        print("---- RBAC CHECK ----")

        user = request.user
        print("USER:", user)
        print("AUTH:", user.is_authenticated)

        if not user or not user.is_authenticated:
            return False

        org_id = get_org_id_from_request(request)
        print("ORG:", org_id)

        if not org_id:
            return False

        # 🔥 Load permissions dynamically AFTER auth
        user_permissions = get_user_org_permissions(user, org_id)

        print("PERMISSIONS:", user_permissions)

        required_permission = getattr(view, "required_permission", None)
        print("REQUIRED:", required_permission)

        if not required_permission:
            return False

        return PermissionService.has_permission(
            user_permissions,
            required_permission
        )
