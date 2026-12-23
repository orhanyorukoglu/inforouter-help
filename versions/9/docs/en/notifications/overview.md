---
v9_status: inherited
help_id: notifications.overview
---

# Notifications

infoRouter tells people about changes by e-mail. The infoRouter server sends the e-mails to the address in each user's profile. You receive them when:

- something happens to a document or folder you are subscribed to, including a new comment,
- a task is assigned to you,
- a task you created is completed, if you asked to be told,
- a document is about to expire, if you were chosen to be told.

This page explains where each of these is switched on, and how you choose the way your e-mails arrive.

## Choose how your e-mails arrive

Your notification settings are part of your profile.

1. Click your initials in the top bar and choose **My profile**.
2. In the **User properties** window, click **Edit**.
3. Under **Preferences**, set:

    | Setting | Choices |
    |---|---|
    | **Notification type** | **Instant**, **Daily**, **Weekly** or **None**. How often notification e-mails are sent to you. **None** sends none. |
    | **Email format** | **HTML** or **Text**. |
    | **Attach documents to email** | When on, the document itself is attached to the notification, not only named in it. |

4. Click **Save**.

The e-mails go to the address in the **Email** field of the same window. To change it, edit that field. If you sign in with an infoRouter password, a new address also asks for your **Current password**, because a password reset is sent there.

<!-- screenshot: profile-notification-preferences | The User properties window in edit mode, scrolled to Preferences, showing Notification type, Email format and Attach documents to email -->

See [Profile and settings](../my-work/profile-and-settings.md) for the rest of the window.

## Subscriptions

Subscribing to a document or folder puts you on its list of subscribers. Each subscriber chooses which events send them an e-mail: **Read**, **Change**, **Update**, **Check out**, **Check in**, **Approve**, **Reject**, **Comment**, **Move** and **Delete**. A folder adds **New documents**. When you subscribe to a folder you can also cover the folders below it.

To be told about new comments on a document, keep **Comment** switched on in your subscription. See [Comments](../documents/comments.md) for adding them.

Groups can be subscribed too, with the same events. Everyone in the group receives the e-mails.

How to subscribe, unsubscribe and choose the events is in [Subscriptions](subscriptions.md).

### When you change a document

Some actions let you decide whether subscribers hear about it:

- **Checking in.** **Send mail to subscribers** is on by default. Turn it off to check in without telling the document's subscribers. See [Checking documents out and in](../documents/check-out-and-check-in.md).
- **Uploading a new version.** What you write in **Update instructions** is included in the e-mail subscribers receive. See [Uploading documents](../documents/uploading.md).
- **Importing a ZIP archive.** In the **Import ZIP archive** window, **Send email notifications to subscribers** tells the folder's subscribers about the new and updated items. It is off by default.

## Task notifications

When you create a task, two switches decide who is told:

- **Send task notice to assignee** (on by default): the people the task is assigned to receive an e-mail about it.
- **Notify me when completed** (off by default): you receive an e-mail when the task is done.

A task with a **Reminder (hrs)** also sends one reminder email, that many hours before it is due.

See [Creating tasks](../tasks/creating.md).

When you reassign a task, **Send email notification** (on by default) tells the new assignee. See [Reassigning tasks](../tasks/reassigning.md).

When a workflow is stopped on a document, its remaining tasks are dropped, and their assignees, the person who started the workflow and its supervisors are notified.

## Expiration notices

When you set the expiration date of a document, you can choose a person under **Notify** and a number of **Days before**. That person is told the given number of days before the document expires. Choose both or neither. See [Expiration](../documents/expiration.md).

## For administrators

Whether infoRouter can send e-mail at all depends on the server's e-mail settings, which an administrator sets in the Control Panel. See [E-mail settings](../admin/email-settings.md).

## See also

- [Subscriptions](subscriptions.md)
- [My subscriptions](../my-work/subscriptions.md)
- [Profile and settings](../my-work/profile-and-settings.md)
- [Tasks](../tasks/overview.md)
- [Comments](../documents/comments.md)
