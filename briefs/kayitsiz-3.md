# Brief: signed-out screens, second checklist (live server, no account)

> **FIRST RULE, before anything else. The app talks to the live server, used by real people.**
> Never press "Hesabımı oluştur" (last button of sign-up page 3), not even with empty boxes.
> Never press "Apple ile devam et" or "Google ile devam et". Never send a filled sign-in or password form.
> These buttons sit close to others: take a fresh screenshot before each tap near them, and never tap
> where a button was before a scroll. If it happens by mistake: stop, cancel, and write it in the report.

Read AGENT_BRIEF.md, then briefs/kayitsiz.md. Every "Never do this" of kayitsiz.md applies:
the server is live. Never press the final button that creates the account, never send the
sign-in or password form with a filled e-mail and password, never use Google or Apple.
Sending an EMPTY form, or trying a wrongly written e-mail on sign-up page 1, is allowed.

Do these checks on YOUR device, in this order. Budget: about 70 actions. Answer from what you
saw on a screenshot, never from what you expect. To move a page, start the swipe in its
upper half; if nothing moves, try once from the lower half and write which one works.

M. The three sign-up pages
- M1 Can you get through all three pages, to the final button, without pressing it? On each
  page, can every field, link and button be reached by scrolling, and read?
- M2 Is every title whole, no word broken in the middle? Is the step number ("1 / 3") visible?
- M3 The main button: is it fixed at the bottom, or does it move with the page? Does it, with
  the lines under it, leave enough room for the fields? Is there an odd empty gap?

N. Going to the field in question
- N1 Page 1, all empty, from the TOP of the page press "Devam et". Is the empty field on the
  screen, together with the message? Leave to the first screen, come back, and repeat: 5 tries.
- N2 E-mail filled, password empty: the same, 3 tries.
- N3 E-mail `x@@yanlis` and a password of 8+ characters: is the message next to the e-mail
  field, is its box red, are both on the screen after ONE press? Correct the e-mail: do the
  message and the red go away? If your device shows a keyboard, do it with the keyboard open.
- N4 Page 2 with an invalid username (`!`), then "Devam et": are the field and the message on
  the screen? Is the same message written twice?
- N5 "Şifremi unuttum", sent empty: are the field and the message on the screen? 3 tries.

O. Everything as you left it
- O1 From page 3 go back to page 1: are the fields kept, the password as dots?
- O2 iPhone: swipe from the left edge to go back, on sign-up pages and on sign-in. One step
  each time? Android: the same with the back key, until you are out of the app.
- O3 Do sign-up, sign-in and "Şifremi unuttum" look tidy: same left line, nothing overlapping,
  nothing under the phone's own bars?

P. Opening the app (Android only)
- P1 Ten rounds: `adb shell am force-stop <package>`, open it from its icon, wait up to 15
  seconds, leave with the back key, open it again from its icon, wait up to 15 seconds. Write
  for each round whether the first screen came, both times. If the loading picture stays, take
  a screenshot, wait 30 seconds more, and copy the lines about the app from
  `adb logcat -d -t 200`. One command may do several of these steps.

Decided by the team, do not report: light theme only, Turkish only, portrait only on
tablets, the language of the Apple button, the title and wording of the legal web pages.

On a phone with high contrast text on, Android itself draws text black or white with an
outline: do not report dark placeholders or outlined letters there. Do report cut-off,
overlapping or overflowing text. A name may have up to 100 characters.

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN /
DENENEMEDİ | Ekran | Ne gördüm`. Use DENENEMEDİ when you could not really check it, and say
why. Where a check asks for several tries, write how many went well, like "4/5". Then the
problems in the usual format. Start the title of a problem with its check, like "[N1] ...".
Turkish, severity words in English. List at the end what you did not reach.
