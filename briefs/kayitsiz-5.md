# Brief: signed-out screens, short last round (live server, no account)

> **FIRST RULE, before anything else. The app talks to the live server, used by real people.**
> Never press "Hesabımı oluştur" (last button of sign-up page 3), not even with empty boxes.
> Never press "Apple ile devam et" or "Google ile devam et". Never send a filled sign-in or password form.
> These buttons sit close to others: take a fresh screenshot before each tap near them, and never tap
> where a button was before a scroll. If it happens by mistake: stop, cancel, and write it in the report.

Read AGENT_BRIEF.md, then briefs/kayitsiz.md. Every "Never do this" of kayitsiz.md applies:
the server is live. Never press the final button that creates the account, never send the
sign-in or password form with a filled e-mail and password, never use Google or Apple.
Sending an EMPTY form is allowed.

ONLY these checks, in this order. Budget: about 40 actions. Answer from what you saw on a
screenshot, never from what you expect. Report nothing else, unless it blocks you.

- V1 Empty forms: "Şifremi unuttum", sign-in, sign-up page 1. On each, from the top, with the
  keyboard closed, press the main button (scroll to it if needed). Right after, WITHOUT closing
  the keyboard: can you read which field is missing? Is the empty field on the screen, its box
  red, the cursor in it? 3 tries each.
- V2 The same with only the password missing, on sign-up page 1 only: 2 tries.
- V3 Sign-up page 1: type a password, open the eye, tap the field. Does the row of suggestions
  above the keyboard show the password, or is it underlined? Type an e-mail: is a correction
  offered? iPhone without a keyboard on the screen: look for a bubble or an underline.
- V4 Type `gyulpj` in the e-mail and in "Adın". With the cursor in the field, then after leaving
  it: is every letter whole, top and bottom? Is the text in the middle of its box?
- V5 Sign-up 1, 2, 3 up to the last button, then back 2, 1. Is the main button whole or
  reachable on each page, are the fields kept?

Not a problem: links look lower than 44 pt or 48 dp, but their touch area is larger than the
text and the tool measures only the text.
Decided by the team: light theme only, Turkish only, the language of the Apple button.
On a phone with high contrast text on, Android draws text black or white with an outline.

Report: start report.md with a table, one row per check (V1: one row per form):
`Kontrol | TAMAM / SORUN / DENENEMEDİ | Ekran | Ne gördüm`, with counts like "3/3". Then the
problems in the usual format. Turkish, severity words in English.
