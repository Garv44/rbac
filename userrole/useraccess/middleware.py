from .selectors import get_user_org_permissions


class OrganizationMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.organization_id = request.headers.get("X-ORG-ID")
        return self.get_response(request)


class OrgRBACMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated and request.organization_id:
            request.permissions = get_user_org_permissions(
                request.user,
                request.organization_id
            )
        else:
            request.permissions = []

        return self.get_response(request)
