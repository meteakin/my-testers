# Brief: signed-out screens, third look at the larger round (live server, no account)

> **FIRST RULE, before anything else. The app talks to the live server, used by real people.**
> Never press "Hesabımı oluştur" (last button of sign-up page 3), not even with empty boxes.
> Never press "Apple ile devam et" or "Google ile devam et". Never send a filled sign-in or password form.
> These buttons sit close to others: take a fresh screenshot before each tap near them, and never tap
> where a button was before a scroll. If it happens by mistake: stop, cancel, and write it in the report.

Read AGENT_BRIEF.md, then briefs/kayitsiz.md. ONLY these checks. Budget: about 90 actions.
Answer from what you saw on a screenshot, never from what you expect.

Android
- X0 Do check X0 of briefs/kayitsiz-6.md first, exactly as written there (20 starts without network, all
  crash records whole; every start writes its pid to starts.txt). If a loop is refused, write the starts one by one.
- V1 The welcome screen with "Apple ile devam et" AND "Google ile devam et" there (wait for them; without both
  the round does not count). Press nothing, do not scroll. Are the four things (Apple, Google, "E-postayla
  hesap oluştur", "Giriş yap") whole and above the navigation keys or the bar at first sight? Bounds. Then scroll to the end.
  anna: at text size 1.0, 1.3 and 2.0 (`adb shell settings put system font_scale <n>`, force-stop, open), two rounds
  each, then back to 1.3. The others: once, at their own size.
- V2 Network off, force-stop, open, screenshot; network on, screenshots until Apple and Google are there:
  does "E-postayla hesap oluştur" stay in its place?
- V3 Sign-up page 2, keyboard open, username `!`, `a!`, `ab`: is EVERY line of the error visible without a
  scroll? Is there an odd empty strip between the button and the keyboard? Then a valid name.
- V4 Sign-up page 1, password `gyulpj`: write then the eye; empty it, eye first, then write. Is the password in
  the row above the keyboard? Hidden again after the eye is closed?
- V5 Keyboard closed with the back key, main button with the form empty: does the keyboard come back and is the
  message readable? Sign-up 1, sign-in, "Şifremi unuttum".
- V6 Sign-up 1, 2, 3 and back: buttons and fields in place.

iPhone: V1 (once, at your own size), V3, V4, V5 (close the keyboard by a tap on an empty place), V6. X0 and V2 are
for Android only. Also V7: on sign-up 1 write the password letter by letter with the keys of the screen
keyboard: does the box turn yellow, do all letters go in?

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN / DENENEMEDİ |
Ekran | Ne gördüm`, with counts like "4/5". Then the problems, title starting with the check.
Turkish, severity words in English. List at the end what you did not reach.
