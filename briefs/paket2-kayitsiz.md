# Brief: signed-out screens, larger round (live server, no account)

> **FIRST RULE, before anything else. The app talks to the live server, used by real people.**
> Never press "Hesabımı oluştur" (last button of sign-up page 3), not even with empty boxes.
> Never press "Apple ile devam et" or "Google ile devam et". Never send a filled sign-in or password form.
> These buttons sit close to others: take a fresh screenshot before each tap near them, and never tap
> where a button was before a scroll. If it happens by mistake: stop, cancel, and write it in the report.

Read AGENT_BRIEF.md, then briefs/kayitsiz.md. Every "Never do this" of kayitsiz.md applies:
the server is live. Never press the final button that creates the account, never send the
sign-in or password form with a filled e-mail and password, never use Google or Apple.
Sending an EMPTY form, or trying a wrongly written e-mail on sign-up page 1, is allowed.

Do these checks on YOUR device, in this order. Budget: about 80 actions. Answer from what you
saw on a screenshot, never from what you expect.

A. The Apple and Google buttons (Android; on iPhone only A1)
- A1 Open the app from closed, 5 times (Android: `adb shell am force-stop <package>`). After how
  long do both buttons come? Does anything jump when they come?
- A2 Without network: `adb shell "svc wifi disable; svc data disable"`, force-stop, open. Wait 10
  seconds. What is there, and is the page usable? Then `adb shell "svc wifi enable; svc data
  enable"` and look every 5 seconds, at most 60: do the buttons come, without closing the app?
- A3 The same on the sign-in page: turn the network off, force-stop, open, go to sign-in, start
  typing an e-mail, turn the network on. While you type, do the buttons push the form down? Clear
  the fields: do they come now? In the end ALWAYS turn the network on again.

B. The username, sign-up page 2
- B1 Type `!`, then `a!`, then `ab`, then a valid one, waiting 2 seconds each time. Which text and
  which sign is there? Is the box red while it is wrong, and does the red go away? Does
  "Müsait" ever stand next to a newer text?
- B2 Name "Åke Işık" or, if your tool cannot type it, "Ake Isik": are the suggestions sensible?
- B3 First name `!`, the rest empty, "Devam et": does the page go to the FIRST wrong field?
  Is its message readable?

C. The fields
- C1 Password with the eye open: is the text in the row of suggestions? Is the eye sign as large as
  the text beside it, and easy to press?
- C2 Is the text in the middle of its box, whole at the top and bottom, while typing `gyulpj`?
- C3 E-mail: is a spelling correction offered?

D. The look
- D1 First screen, sign-in, "Şifremi unuttum", sign-up 1-3: are the title, labels and boxes on one
  left line? Is a word broken in the middle? Is something cut, covered, or under the phone's bars?
- D2 Empty form on each: can you read what is missing, keyboard open?

Not a problem: links look lower than 44 pt or 48 dp, but their touch area is larger than the
text. Decided by the team: light theme only, Turkish only, the language of the Apple button.
On a phone with high contrast text on, Android draws text black or white with an outline.

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN /
DENENEMEDİ | Ekran | Ne gördüm`, with counts like "4/5". Then the problems in the usual format,
title starting with the check, like "[A2] ...". Turkish, severity words in English. List at the
end what you did not reach.
