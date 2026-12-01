---
v9_status: reviewed
help_id: admin.authentication
---

# Authentication and password rules

Every person who uses infoRouter signs in with a user account. This page explains where those sign-ins are checked and how to set the rules for infoRouter passwords.

Two pages in the Control Panel cover this, both under **Settings** in the sidebar:

- **Password Rules**: what an infoRouter password must contain, when it expires, and which actions ask for it again. Open to administrators and Policy Managers.
- **Sign-In Methods**: the ways people can sign in and how long a sign-in lasts. Open to administrators only.

## Where users sign in

Each user has a **Sign-in source**. You choose it when you create the user (see [Users](users.md)):

- **infoRouter**: infoRouter checks the user's password itself. The password rules on this page apply to these users.
- **An authentication authority**: any other name in the list is an authentication authority set up on the server, such as your organization's directory. The user signs in through that service, and its own password rules apply.

The authorities offered in the list are the ones shown on the **Sign-In Methods** page. Users can also sign in with Google or Microsoft when the server has an OpenID Connect provider set up for them.

!!! note
    The password rules apply only to users who sign in with an infoRouter password. Users who sign in with Google, Microsoft or another authentication source follow that source's rules.

## Set the password rules

You need to be an administrator or a Policy Manager.

1. In the Control Panel, open **Settings** > **Password Rules**.
2. Change the settings you need (described below).
3. A bar at the foot of the page counts your unsaved changes. Click **Save**, or **Discard** to go back to the saved rules.

Save stays unavailable while a number field holds an invalid value. If you try to leave the page with unsaved changes, infoRouter asks first.

<!-- screenshot: admin-password-rules | Control Panel, Settings > Password Rules, all three cards visible, demo data -->

### Password settings

| Setting | What it does |
|---|---|
| **Minimum password length** | The fewest characters a password may have, from 0 to 50. |
| **Passwords expire** | How long a password lasts before the user must change it: **Never**, after 30, 60, 90 or 180 days, or **After 1 year**. A different number of days set earlier is kept and shown as its own choice, marked **(current)**. |

When **Passwords expire** is **Never**, the page warns that a password that was shared or leaked keeps working, and recommends 90 days.

### Password complexity requirements

Turn on each rule a new password must meet:

| Rule | What it requires |
|---|---|
| **Letters and numbers** | Both letters and numbers. |
| **Numeric characters** | At least one number, 0 to 9. |
| **Special characters** | At least one symbol, such as ! @ or #. |
| **Block common passwords** | The password is checked against a list of weak passwords. |
| **Cannot be the username** | The password can't be the same as the user name. |
| **Cannot be the email address** | The password can't be the same as the user's email address. |

The last two block only a password that is exactly the same. A password that merely contains the user name is allowed.

### Password re-prompt actions

For extra security, infoRouter can ask users to enter their password again before certain actions. Turn on each action that should ask, and set **Ask again after**: how many seconds a password the user entered still counts, from 15 to 900. Once that time has passed since the user last entered their password, the action asks for it again.

infoRouter enforces these switches for every client, integrations and WebDAV included: a program that signs in once is refused these actions after the seconds have passed. Under Windows authentication users are never asked. What users see is described in [When infoRouter asks for your password again](../get-started/signing-in.md#when-inforouter-asks-for-your-password-again).

| Action | When the password is asked for |
|---|---|
| **Library delete** | When deleting a library. |
| **Document/folder delete** | When deleting documents or folders. |
| **User delete** | When deleting users. |
| **Security apply** | When applying security. |
| **Ownership change** | When changing ownership. |
| **Classify documents** | When classifying documents. |
| **Review tasks** | When reviewing tasks. |

## Review the sign-in methods

You need to be an administrator. Open **Settings** > **Sign-In Methods**.

This page shows the settings in effect now. They can't be changed here, because a wrong value can stop everyone from signing in. To change them, edit `config\signon-setting.json` in infoRouter's application folder on the server, then click **Flush cache and reload settings** on the **Cache** page (**Settings** > **Cache**).

<!-- screenshot: admin-sign-in-methods | Control Panel, Settings > Sign-In Methods, authorities, accounts, OpenID Connect providers and sessions cards, demo data -->

The page has four parts:

**Authentication authorities.** Each authority has a **Name** and an **Address**. A user whose sign-in source is an authority's name signs in through the service at its address.

**Accounts.**

| Item | What it shows |
|---|---|
| **Sysadmin's password also checked against** | Another account the sysadmin's password is also checked against, or **—**. |
| **Trusted LDAP account** | The trusted LDAP account, or **—**. |
| **Trusted LDAP account accepted from** | The addresses the trusted LDAP account is accepted from, or **Only from the server itself**. |
| **Temporary sysadmin password** | **Set** or **Not set**. |

**OpenID Connect providers.** The providers offered on the sign-in page, such as Google or Microsoft. For each one the page shows its **Authority**, **Client ID**, **Client secret** (masked, or **Not set**), **Scopes**, **User name claim**, **Claims from the user info endpoint**, and the **Callback address to register**. Register that callback address with the provider.

**Sessions.** How long a sign-in lasts, for example:

- **Session expires after inactivity**, in minutes.
- **Extra time for editing in Microsoft Office**, in hours.
- **WebDAV session lasts**, in days.
- **Ticket cookie hidden from page scripts**, **Session ticket written into custom pages and forms** and **Browsers told to use HTTPS only (HSTS header)**, each **On** or **Off**.

The page also warns you when:

- The settings file couldn't be read. Until it is corrected, only infoRouter's own passwords are accepted.
- A temporary sysadmin password is active. Remove `SysadminTempPassword` from the file once it is no longer needed.
- Entries in the file aren't in use. Each one is listed.

## Sign-in logging and delays

Logging of successful and failed sign-ins, and the delay before infoRouter answers a failed sign-in, are set on the **Application Parameters** page. See [Application settings](settings.md). The logged sign-ins are in the [audit logs](audit-logs.md).

## See also

- [Signing in](../get-started/signing-in.md)
- [Users](users.md)
- [LDAP](ldap.md)
- [Application settings](settings.md)
- [Audit logs](audit-logs.md)
