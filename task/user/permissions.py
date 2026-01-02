from rest_framework.permissions import BasePermission


class IsCreatorOrAssignee(BasePermission):
    """
    Allow access only to:
    - the task creator
    - users assigned to the task
    """

    def has_object_permission(self, request, view, obj):
        # Creator has full access
        if obj.created_by == request.user:
            return True

        # Assignees have limited access
        if request.user in obj.assigned_to.all():
            return True

        # Everyone else is denied
        return False
