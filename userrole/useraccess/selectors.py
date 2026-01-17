from .models import RolePermission


def get_user_org_permissions(user, organization_id):
    return list(
        RolePermission.objects.filter(
            role__organizationrole__member__user=user,
            role__organizationrole__member__organization_id=organization_id
        ).values_list("permission__code", flat=True).distinct()
    )
