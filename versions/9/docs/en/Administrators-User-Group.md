---
v9_status: inherited
---

# Administrators User Group

The built-in system user group with full administrative privileges.

---

## Overview

!!! warning "Built-in Group"
    The Administrators group is a built-in system group that cannot be deleted. The Sysadmin account is a permanent member.

---

## Capabilities

Members of the Administrators user group can:

| Function | Scope |
|----------|-------|
| :material-account-plus: **Create users** | Global and local users |
| :material-account-remove: **Delete users** | Global and local users |
| :material-account-edit: **Edit users** | Global and local users |
| :material-account-off: **Enable/Disable users** | Global and local users |
| :material-account-group: **Manage user groups** | Global and local groups |
| :material-account-multiple-plus: **Manage memberships** | All user groups |
| :material-library: **Grant library access** | All libraries |
| :material-cog: **Control Panel access** | All sections |

---

## Power Level

!!! info "Administrative Authority"
    Members of the Administrators group have the same administrative powers as the Sysadmin account.

---

## Library Access

| Default Access | Can Self-Grant |
|----------------|----------------|
| :material-close: No automatic library access | :material-check: Can add themselves as library members |
| — | :material-check: Can assign themselves as Library Managers |

!!! note "Self-Service Access"
    While Administrators don't automatically have library access, they can grant themselves membership and management rights to any library.

---

## See Also

- [Policy Managers](PolicyManagers.md)
- [Library Managers](LibraryManagers.md)
- [User Managers](UserManagers.md)
- [Users Overview](Users.md)