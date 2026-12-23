---
v9_status: reviewed
help_id: admin.ldap
---

# LDAP and other directories

infoRouter can let users sign in with the password they already have in another directory, such as LDAP or Active Directory, instead of a password kept in infoRouter. The directory is reached through an **authentication authority**: a named service that infoRouter asks to check the password.

Each user has a **sign-in source**. It is either **infoRouter** (the password is kept in infoRouter) or the name of an authentication authority (the password is kept in that directory).

To see the authorities you need the System administrator or Administrator role. To set a user's sign-in source you need one of those roles or the User Manager role.

## See the authentication authorities

1. In the Control Panel sidebar, open **Sign-In Methods**.
2. Look at the **Authentication authorities** card.

<!-- screenshot: admin-ldap-sign-in-methods | Control Panel, Sign-In Methods page with the Authentication authorities and Accounts cards, one authority listed -->

Each authority shows:

| Column | What it means |
|---|---|
| **Name** | The authority's name. A user whose sign-in source is this name signs in through it. |
| **Address** | The address of the service that checks the password. |

**No external authorities.** means only infoRouter passwords are in use.

The **Accounts** card also shows:

| Row | What it shows |
|---|---|
| **Trusted LDAP account** | An account that can get a session for a named user without that user's password, from an accepted address. **—** when none is set. |
| **Trusted LDAP account accepted from** | The addresses that account is accepted from. **Only from the server itself** when no address is listed. |

### Add or change an authority

The page is read-only. Authorities are set on the server:

1. Edit `config\signon-setting.json` in infoRouter's application folder on the server.
2. In the Control Panel, open **Cache** and click **Flush cache and reload settings**.

!!! warning
    A wrong value in this file can stop everyone from signing in. If the file can't be read, the **Sign-In Methods** page says so, and only infoRouter's own passwords are accepted until it is corrected.

Entries in the file that are not in use are listed at the top of the page.

## Set a user's sign-in source

**When you create a user:**

1. Open **Users** and click **Create user**.
2. Fill in the user's details.
3. In **Sign-in source**, choose **infoRouter** or an authority.
4. Save the user.

A password or an email address is required. A user who signs in through an authority uses the directory's password, so you can leave **Password** empty and give an email address.

**For an existing user:**

1. Open **Users** and open the user's properties.
2. In **Profile**, click **Edit**.
3. Change **Sign-in source** and save.

The choices are **infoRouter** followed by the server's authorities. If the user's current source is no longer listed on the server, it stays in the list, so opening the form never changes it unasked.

### Passwords for directory users

A user who signs in through an authority has no infoRouter password. Their directory keeps it. In the user's properties, **Change Password** is unavailable and says, for example, "Signs in through LDAP1, which keeps the password".

## Find users by sign-in source

On the **Users** page:

- The **Sign-in source** column shows each user's source. Click its heading to sort by it.
- Type in the **Sign-in source** filter box to show only users of one source.

## Import directory users

You can create many users at once from an Excel (.xlsx) or CSV file. On the **Users** page, click **Import**. The import guide lists every column.

For directory users, fill in the **AuthenticationAuthority** column with the authority's name. Blank means **infoRouter**. Leave **Password** blank: no password is set, and the user signs in with the directory's password.

A user name that already exists is skipped, unless you choose to update existing users. See [Users](users.md) for the full import.

## Windows Authentication

The **Server Status** page has a **Windows Authentication** card (Active Directory integration). It shows **Enabled** or **Disabled**, as the server reports it. It cannot be changed from the Control Panel.

## See also

- [Users](users.md)
- [Authentication](authentication.md)
- [Settings](settings.md)
