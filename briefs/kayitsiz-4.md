# Brief: signed-out screens, third checklist (live server, no account)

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
upper half; if nothing moves, try once from the lower half.

A. The main button while going forward and back
- A1 Sign-up, valid made-up data: go 1, 2, 3, then back 2, 1 with the arrow of the screen, then
  forward 2, 3 again. Take a screenshot on ARRIVAL at each of the seven pages, before scrolling.
  For each: is "Devam et" (or the last button) whole and free of the phone's own bars? If it
  moves with the page, can you scroll to all of it? Is the arrival the same going and coming?
- A2 Are the fields kept, the password as dots? Is each title whole, the step number visible?

B. The field in question
- B1 Page 1, all empty, "Devam et". Are the empty field AND the message on the screen? Is the
  text cursor in that field? Type one letter without tapping anything: where does it go?
  Clear it. Leave to the first screen, come back, and repeat: 5 tries.
- B2 E-mail filled, password empty: the same, 3 tries.
- B3 E-mail `x@@yanlis`, a password of 8+ characters, "Devam et": message next to the e-mail,
  red box, cursor in the e-mail? Now tap the password and type one letter: does the message
  of the e-mail STAY? Then correct the e-mail: do the message and the red go away?
- B4 Page 2 with an invalid username (`!`), "Devam et": are the field and the message on the
  screen, the cursor in the field? Is the message written once?
- B5 "Şifremi unuttum", sent empty: field, message and cursor? 3 tries.
- B6 When a page jumps to a field, does it settle in one move, or jump twice? Is the message
  free of the keyboard, if your device shows one?

C. The password keyboard (Android, or an iPhone that shows a keyboard)
- C1 Tap the password on sign-in and on sign-up page 1, with the dots and with the eye open:
  does the keyboard start with small letters? Never send the forms.

D. Going back
- D1 Android: the back key on pages 3, 2, 1, on sign-in and on "Şifremi unuttum", until you are
  out of the app. One step each time?
- D2 iPhone: first a control. Open the phone's own Ayarlar/Settings app
  from the home screen (`gesture.sh home`), go one page deep, then `gesture.sh back`. Does Settings go back? Write yes or no.
  Return to the app and do the same on sign-in, "Şifremi unuttum" and sign-up pages 3, 2, 1.
  If the control did not work either, D2 is DENENEMEDİ, not a problem of the app.

E. Reading what you type
- E1 Type `gyulpj` in the e-mail and in a name field. With the cursor in the field, then after
  leaving it: are the letters whole, top and bottom?

Decided by the team, do not report: light theme only, Turkish only, portrait only on
tablets, the language of the Apple button, the title and wording of the legal web pages.

On a phone with high contrast text on, Android itself draws text black or white with an
outline: do not report dark placeholders or outlined letters there. Do report cut-off,
overlapping or overflowing text. A name may have up to 100 characters.

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN /
DENENEMEDİ | Ekran | Ne gördüm`. Use DENENEMEDİ when you could not really check it, and say
why. Where a check asks for several tries, write how many went well, like "4/5". Then the
problems in the usual format. Start the title of a problem with its check, like "[A1] ...".
Turkish, severity words in English. List at the end what you did not reach.
