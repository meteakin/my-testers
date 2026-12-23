# Brief: signed-out screens only (live server, no account)

> **FIRST RULE, before anything else. The app talks to the live server, used by real people.**
> Never press "Hesabımı oluştur" (last button of sign-up page 3), not even with empty boxes.
> Never press "Apple ile devam et" or "Google ile devam et". Never send a filled sign-in or password form.
> These buttons sit close to others: take a fresh screenshot before each tap near them, and never tap
> where a button was before a scroll. If it happens by mistake: stop, cancel, and write it in the report.

Read AGENT_BRIEF.md first: its tools, rules and final report all apply, except where this
file says otherwise. This file wins, also over your persona's goal.

The app talks to its live server, used by real people. You must leave no data there.

## Never do this
- Never submit the last step of the sign-up form. Stop at the page with the consents and
  the final button: look at it, take a screenshot, do not press the button that creates the
  account.
- Never sign in, and never use Google or Apple sign-in. Look at those buttons only.
- Never send a password reset, a verification code, a contact message or any other form
  that would send an e-mail or store something.
- If you find yourself inside an account or in a signed-in area, stop, write it down as a
  blocker finding, and go to the report.
- Use only invented names. For the e-mail use `success+<persona>@simulator.amazonses.com`.
  For the username use `test` followed by your persona id and a number.

The rule of AGENT_BRIEF.md about trying until you get through does not apply to the actions
above. Not creating an account is the expected end of this test, not a finding.

## Known on the iOS simulator, not a finding
On the first sign-up page the password box can turn yellow with "Automatic Strong Password cover view text" and
take only the first letter. That is the simulator: on a real iPhone the password can be typed. Do not report it.
On iPhone, open the eye BEFORE the first letter of the password. If the box is already yellow, opening the
eye does not help: relaunch the app and open the eye first. Report any other fault of the box as usual.

## Your goal, as your persona
1. The first screen: is it clear what the app is for? Is every text readable and complete?
2. Sign-up: go through each page up to the last one, without submitting it. Try empty
   fields, a wrong e-mail, a weak password, Turkish characters, emoji and very long text.
   Go back with the button and with the Android back key: is what you typed kept?
3. Sign-in: open the page, check the fields and the layout with the keyboard open. Do not
   submit it.
4. Forgotten password: open the page and go back. Do not submit it.
5. Every link that opens without an account (terms, privacy, help).
6. Leave the app and come back in the middle of sign-up.

The app is in Turkish. Report wording that is unclear, wrong or left in English, and quote
the exact text. Write the titles of the issues and the report in Turkish; keep the severity
words in English.

Links look lower than 44 pt or 48 dp, but their touch area is larger than the text and the tool
measures only the text: do not report the size of links.
