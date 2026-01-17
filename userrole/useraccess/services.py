class PermissionService:

    @staticmethod
    def normalize(code: str):
        return code.lower().strip()

    @staticmethod
    def match(user_perm: str, required_perm: str) -> bool:
        user_perm = PermissionService.normalize(user_perm)
        required_perm = PermissionService.normalize(required_perm)

        if user_perm == "*":
            return True

        if user_perm == required_perm:
            return True

        # product.* → product.create
        if user_perm.endswith(".*"):
            prefix = user_perm[:-2]
            return required_perm.startswith(prefix + ".")

        return False

    @staticmethod
    def has_permission(user_permissions: list[str], required_permission: str) -> bool:
        for perm in user_permissions:
            if PermissionService.match(perm, required_permission):
                return True
        return False
