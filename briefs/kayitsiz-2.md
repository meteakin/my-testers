# Brief: signed-out screens, checklist (live server, no account)

> **FIRST RULE, before anything else. The app talks to the live server, used by real people.**
> Never press "Hesabımı oluştur" (last button of sign-up page 3), not even with empty boxes.
> Never press "Apple ile devam et" or "Google ile devam et". Never send a filled sign-in or password form.
> These buttons sit close to others: take a fresh screenshot before each tap near them, and never tap
> where a button was before a scroll. If it happens by mistake: stop, cancel, and write it in the report.

Read AGENT_BRIEF.md, then briefs/kayitsiz.md. Every "Never do this" of kayitsiz.md applies:
the server is live. Never press the final button that creates the account, never send the
sign-in or password form with a filled e-mail and password, never use Google or Apple.
Sending an EMPTY form, or trying a wrongly written e-mail on sign-up page 1, is allowed.

Go through this checklist on YOUR device, in this order. Budget: about 60 actions. Answer
from what you saw on a screenshot, never from what you expect. Then look for other problems.

A. First screen
- A1 Is every text whole, with no overlap and no "..."? Can you reach every button, by
  scrolling if needed? If everything fits, does the screen stay still when you swipe?
- A2 Is the last line clear of the phone's own bottom bar?
- A3 Close the app and open it again: is the logo drawn with the same font both times?

B. Sign-up, page 1
- B1 "Devam et" with empty fields: does a text say what is missing? Fill the e-mail only and
  try again: does the text follow?
- B2 `x@@yanlis` and a password of 8+ characters: what happens?
- B3 A password of 30+ characters: do the dots stay clear of the eye icon?
- B4 With the keyboard open, cause an error: are the message and the field both visible
  without scrolling by hand? Does the page jump twice or leave a large empty gap?

C. Sign-up, page 2
- C1 First fail once on page 1, then go to page 2 correctly: is any field red already?
- C2 Does each page open at its top, title whole?
- C3 Username with a Turkish letter and an emoji or `!`: is the advice in the message valid?
- C4 First name with an emoji or a digit, then a very long one: what does the app say?
- C5 Invalid username + "Devam et", keyboard open, then closed: is the message visible?
- C6 Long username: is the mark at the right clear of the text?
- C7 Go back to page 1: are all fields as you left them, is the password shown as dots, and
  where is the cursor?
- C8 Do the title, labels, help texts and boxes share one left line on all 3 pages?

D. Sign-up, page 3 (do not submit)
- D1 Are the empty consent boxes easy to see?
- D2 Open "Ne anlama geliyor?": do its sentences match the links you can see there?

E. Moving between screens
- E1 From sign-up press "Giriş yap", then go back: what is kept? Leave to the first screen
  and enter sign-up again: what is kept?
- E2 Android back key from page 3: one step each time, no screen twice, then out of the app?
- E3 Sign-in and "Şifremi unuttum", sent empty with the keyboard open: is the message
  visible? Is each link clear of the button?
- E4 Tap at the edge of "Giriş yap", the eye icon and "Ne anlama geliyor?": do they answer?
  The house rule for touch targets is 44, not 48.

Decided by the team, do not report: light theme only, Turkish only, portrait only on
tablets, the language of the Apple button, the title and wording of the legal web pages.

On a phone with high contrast text on, Android itself draws text black or white with an
outline: do not report dark placeholders or outlined letters there. Do report cut-off,
overlapping or overflowing text. A name may have up to 100 characters.

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN /
DENENEMEDİ | Ekran | Ne gördüm`. Use DENENEMEDİ when you could not really check it (for
example: no keyboard on screen, or the typing tool removed the Turkish letters), and say why.
Then the problems in the usual format. Start the title of a problem with its check, like
"[C2] ...". Turkish, severity words in English.
