---
v9_status: reviewed
help_id: library.usage-scenarios
---

# Library usage scenarios

A library is the top level of infoRouter's storage. How many libraries you have, and what goes in each, decides who can see what. This page explains what a library separates, so you can plan which libraries to ask your administrator for.

Libraries are created by administrators in the Control Panel (see [Managing libraries](../admin/libraries.md)).

## What each library has of its own

Every library is set up separately. Each one has:

| Setting | What it decides |
|---|---|
| **Members** | Who can see the library at all. Only members see it (see [Library members](members.md)). |
| **Managers** | Who administers it: its members, access list and policies. Only a member of the library can be made a manager. |
| **Access list** | What members can do in it (see [Access lists](../security/access-lists.md)). |
| **Policies** | The rules for the whole library, and who may perform each action whatever the folder permissions say (see [Library policies](../admin/library-policies.md)). |

Because these are kept per library, content that needs different people, different managers or different rules belongs in different libraries.

## One library per department

A common layout gives each department its own library, for example Accounting, Sales, Marketing and Human Resources. Then:

- Only the department's members see its library. A Human Resources library, for example, stays out of sight for everyone who is not a member.
- The department can have its own managers, who add and remove members without involving an administrator.
- Each library can have its own policies.

## One library per project or team

A project team can have a library of its own, with only the team as members. When the project ends, the library can be archived (see below).

## People in several libraries

A user can be a member of any number of libraries. A project manager might be a member of a Projects library, the Accounting library for budgets, and the Marketing library for campaigns. All of them are listed under **Libraries** in the left rail.

To see which libraries you belong to, open your user menu, choose **My profile**, and click **Library memberships**.

## Public libraries

If your installation has anonymous access turned on, an administrator can make a library public. Visitors can then browse it as guests, without signing in. Guests can open, read, download and search documents in public libraries, and do nothing else (see [Libraries](libraries.md)).

A public library suits content meant for everyone, for example announcements, blank forms or general company information.

Public libraries have a green folder icon in the rail. When anonymous access is not turned on, a library marked public behaves like any other library: its members reach it under its security settings.

## Archive libraries

An archive library holds archived content. It has a dark red folder icon in the rail.

## Hidden libraries

An administrator can hide a library. Hidden libraries do not appear in the list of libraries.

## Tips

- Plan who needs to see each library before you put content in it. Membership decides visibility, so content that must stay private needs a library whose members are only the people who may see it.
- Within a library, folders and access lists give finer control (see [Security overview](../security/overview.md)). You do not need a new library for every difference in rights.
- Use clear, consistent library names. They are what everyone sees in the rail.

## See also

- [Libraries](libraries.md)
- [Library members](members.md)
- [Managing libraries](../admin/libraries.md)
- [Library policies](../admin/library-policies.md)
- [Access lists](../security/access-lists.md)
