from django.db import models


class Role(models.TextChoices):
    HR = "hr", "HR"
    IT_ADMIN = "it-admin", "IT and platform administrator"
    SECURITY_AUDIT = "security-audit", "Security and audit"
    MANAGER = "manager", "Manager"
    EMPLOYEE = "employee", "Employee"
    PAYROLL_ADMIN = "payroll-admin", "Payroll administrator"


def assigned_role(user):
    if not user.is_authenticated:
        return None

    names = list(user.groups.filter(name__in=Role.values).values_list("name", flat=True))
    if len(names) == 1:
        return Role(names[0])
    return None
