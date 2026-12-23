# Brief: signed-out screens, second look at the larger round (live server, no account)

> **FIRST RULE, before anything else. The app talks to the live server, used by real people.**
> Never press "Hesabımı oluştur" (last button of sign-up page 3), not even with empty boxes.
> Never press "Apple ile devam et" or "Google ile devam et". Never send a filled sign-in or password form.
> These buttons sit close to others: take a fresh screenshot before each tap near them, and never tap
> where a button was before a scroll. If it happens by mistake: stop, cancel, and write it in the report.

Read AGENT_BRIEF.md, then briefs/kayitsiz.md. Every "Never do this" of kayitsiz.md applies:
the server is live. Never press the final button that creates the account, never send a sign-in or
password form with a filled e-mail and password, never use Google or Apple. ONLY these checks.
The last button of sign-up page 3 ("Hesabımı oluştur") is never pressed, not even with empty boxes.
Budget: about 90 actions. Answer from what you saw on a screenshot, never from what you expect.

- X0 Do check X0 of briefs/kayitsiz-6.md first, exactly as written there (20 starts without network,
  all crash records whole; if a loop is refused, write the starts one by one without variables).
- Y1 The buttons that come late: network off, force-stop, open, wait 5 seconds, take a screenshot, network
  on, then a screenshot every 5 seconds until Apple and Google are there. Do "E-postayla hesap
  oluştur" and "Giriş yap" stay in their place (bounds before and after)?  Twice.
- Y2 The password on sign-up page 1, letters only, with the text `gyulpj`. Four ways, a screenshot of the
  keyboard for each: (a) write, then the eye; (b) then tap the box; (c) empty it, eye first, then
  write; (d) press the eye 4 times. Is the password in the row above the keyboard? Is it hidden
  again when the eye is closed? Are the cursor and the keyboard still there, and does the next
  letter go to the end? Also: does the keyboard start with small letters?
- Y3 Close the keyboard with the back key, then press the main button with the form empty: does the
  keyboard come back, with the cursor in the wrong field? On sign-in, "Şifremi unuttum", sign-up 1.
- Y4 Username, sign-up page 2, keyboard open: `!`, `a!`, `ab`. Is the text of the error visible WITHOUT
  scrolling? Then a valid name: is "Müsait" visible?
- Y6 Sign-up 1, 2, 3 and back: buttons and fields in place.

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN / DENENEMEDİ |
Ekran | Ne gördüm`, with counts like "4/5". Then the problems, title starting with the check.
Turkish, severity words in English. List at the end what you did not reach.
