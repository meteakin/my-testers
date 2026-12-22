# Brief: signed-in screens (isolated test server)

Read AGENT_BRIEF.md first: its tools, rules and final report all apply, except where this
file says otherwise. This file wins.

The app talks to a private test server that exists only for this run and is erased at the
end. There are no real users on it. You may create, write, send and delete anything there.

## Your account
- E-mail `test<persona>@example.com`, username `test<persona>1`, a password you invent
  (8 characters or more). Do not write the password in the report.
- After sign-up the app asks for a 6-digit code. E-mails are not sent: read them, newest
  last, with the Read tool in `results/<persona>/mail/inbox.txt`. If the code is not there
  after 20 seconds, that is a finding.
- Do not use Google or Apple sign-in.
- Two test friends exist: `denizarkadas` and `elifarkadas`. One of them asks you to be
  friends a short time after your sign-up. Both accept requests and write to you, within
  about a minute.

## Your goal, as your persona
Budget: about 110 actions instead of 30. The signed-out screens are already tested: go
through sign-up quickly and spend the budget behind it.
1. Finish sign-up, the e-mail code (try one wrong code first) and the questions after it.
2. The main task: choose a feeling, get suggestions, open one, save it, start it, finish it
   and write about it. Is it clear what to do at each step? Is what you wrote kept?
3. Every tab: open each one, empty states included.
4. Friends: accept or send a request, read and answer a message.
5. Profile and settings: change a few things, leave, come back, check they were kept.
6. Leave the app in the middle of something, close it, open it again.
7. Sign out and sign in again with the same account. Last of all, look at how an account
   is deleted, and delete it if you have budget left.

## Not bugs here
These need live keys that the test server does not have: Nova's AI answers, photo upload,
push notifications, map and place search, Google and Apple sign-in, and web pages on
awenova.app. Do not report that they fail. DO report how the app says it: a spinner that
never stops, no message, a raw error or a lost text is a finding.

While an experience is running, the left part of the ticket is torn off and stays empty: that is
the design, do not report it.

On a phone with high contrast text on, Android itself draws text black or white with an
outline: do not report dark placeholders or outlined letters there. Do report cut-off,
overlapping or overflowing text. A name may have up to 100 characters.

The app is in Turkish. Report wording that is unclear, wrong or left in English, and quote
the exact text. Write the titles of the issues and the report in Turkish; keep the severity
words in English. List at the end what you did not reach.
