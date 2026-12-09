---
v9_status: reviewed
help_id: get-started.signing-in
---

# Signing in

To work in the Document Library you sign in with your infoRouter account. Depending on how your organization has set up infoRouter, you can also sign in with a Google or Microsoft account, or look around as a guest.

One sign-in covers the Document Library, the Control Panel and Portals. See [One sign-in for all three apps](#one-sign-in-for-all-three-apps).

<!-- screenshot: signing-in-screen | The sign-in screen: logo, Username and Password fields, Forgot password?, Sign in, the "or" divider, Continue with Google and Continue with Microsoft, and the organization line below the card -->

## Sign in with your infoRouter account

1. Open the Document Library in your web browser, at the address your organization uses for infoRouter.
2. Enter your **Username** and **Password**.
3. Click **Sign in**.

You start on [Home](../my-work/home.md).

If the sign-in is refused, the reason is shown at the top of the card, in the words infoRouter gives.

Below the card, the screen names the organization the installation belongs to (**The document library of** …) and the infoRouter version.

## Sign in with Google or Microsoft

Under the password form, after **or**, are two more ways in:

- **Continue with Google** opens Google's sign-in. Choose your Google account.
- **Continue with Microsoft** opens a Microsoft sign-in window. Sign in with your work or school account.

infoRouter then signs you in as the infoRouter user that account belongs to. If it refuses, the reason is shown at the top of the card, for example when no infoRouter user has that account's email address.

Both buttons are always shown. A button that is greyed out is not set up for your installation: point at it to see why. Your administrator sets these up (see [Authentication](../admin/authentication.md)). If the sign-in screen could not load these settings, it says **Google and Microsoft sign-in could not be loaded.** Signing in with your username and password still works.

## Forgot your password

1. On the sign-in screen, click **Forgot password?**
   The **Username** you already typed is carried over.
2. Check your **Username** and click **Email me a reset code**.
   infoRouter sends a reset code to the email address registered on your account. The screen gives the same answer whether or not the account exists.
3. Enter the **Reset code** from the email, a **New password**, and the same password again in **Confirm new password**.
4. Click **Change password**.

The screen returns to sign-in with **Your password has been changed. Sign in with it below.** Your username is filled in.

If you already have a code, click **I already have a code** at step 2. **Back to sign in** returns to the sign-in form at any time.

If the code has expired or the new password does not meet your organization's password rules, the reason is shown and you can try again.

## Continue as a guest

If your organization lets visitors in without an account, the sign-in screen shows **Continue as guest** at the bottom of the card. Click it to open the libraries that are open to guests.

As a guest you start in the library, not on Home, and you have no profile. A guest visit is not shared with the Control Panel or Portals.

If guest access is switched off on the server while you are browsing, you are signed out, and the sign-in screen says **Guest access is not active on this server. Sign in to carry on.**

## One sign-in for all three apps

infoRouter version 9 is three apps: the Document Library, the Control Panel and Portals. They share one sign-in in your browser:

- **Sign in once.** After you sign in to any of the three, the other two open already signed in. Use the **Portals** and **Control Panel** icons in the top bar to switch. (They are not shown on a phone.)
- **Sign out once.** Signing out of one app signs you out of the others that are open in the same browser.
- **Another person signs in.** If someone signs in as a different user in one of the apps, the others switch to that user.

When you come back to the Document Library later and your session is still active, you go straight in without signing in again.

## Sign out

Click your name at the top right and choose **Sign out**.

Signing out also forgets the Microsoft sign-in the Document Library was holding for you. It does not sign you out of your Microsoft or Google account itself.

## When your session is about to end

infoRouter ends a session that has been idle for a while. While you click, type or scroll in the page, the Document Library keeps your session going, even when you are only reading or writing.

When nothing has happened for a while, the **Are you still there?** window appears, counting down (**Signing out in** …s). Anything you have not saved will be lost when the time runs out.

- Click **Stay signed in** to carry on. Closing the window or pressing ++esc++ also keeps you signed in.
- Click **Sign out** to end the session now.

If the countdown runs out, the sign-in screen opens with **You were signed out because your session timed out. Sign in to carry on.**

Signing out in the Control Panel, Portals or another tab signs you out here too, and the sign-in screen says **You signed out in another app or tab. Sign in to carry on.** Signing in again in any of them signs this tab back in when you return to it.

## When infoRouter asks for your password again

Your administrator can have infoRouter ask for your password again before some actions: deleting documents, folders or libraries, disposing of items, changing security or owners, classifying, and approving or rejecting a task. It asks when you last entered your password more than a set time ago: between one and five minutes by default, depending on the action.

When it does, the **Confirm your password** window opens:

1. Type your password in **Password**.
2. Click **Confirm**. The action then goes ahead.

Click **Cancel** to leave the action undone.

!!! warning "A wrong password signs you out"
    If the password is not accepted, infoRouter ends your session and the sign-in screen opens with **You were signed out because the password you confirmed was not accepted.** Sign in and repeat the action.

When you act on many items at once and the time runs out part-way, the window asks once, then the remaining items carry on.

If you signed in with Google or Microsoft, infoRouter has no password of yours to ask for. The **Sign in again** window opens instead: click **Sign in again**, sign in, then repeat the action.

## See also

- [The Document Library](the-document-library.md)
- [Home](../my-work/home.md)
- [Profile and settings](../my-work/profile-and-settings.md)
- [Keyboard shortcuts](keyboard-shortcuts.md)
