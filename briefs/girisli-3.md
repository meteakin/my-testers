# Brief: signed-in screens, checklist (isolated test server)

Read AGENT_BRIEF.md, then briefs/girisli.md: the test server, your account, the code by
e-mail, the test friends and "Not bugs here" all apply. Only the goal below is different.

Go through this checklist on YOUR device, in this order. Budget: about 120 actions. Answer
from what you saw on a screenshot or in the element list, never from what you expect.

F. Sign-up to the end
- F1 First name with a digit, username with `!`: what does each message say, is its advice
  valid? Then use valid ones and create the account.
- F2 On the code screen, before typing: read the element list. Is any element named
  "meşgul" while nothing is loading? Try one wrong code, then the right one.
- F3 Birth date `31.02.1993`: which message? Then an empty one, then a valid one.
- F4 On the screen that offers your first experience: "meşgul" in the element list?
- F5 As soon as you are on the main screen, press the Android back key: do you leave the
  app, or does a signed-out or sign-up screen come back?

G. The ticket
- G1 Choosing a feeling: after the FIRST one, is the button to go on visible without
  scrolling by hand? After the second one, does the page stay still?
- G2 Open a suggestion, "Cebime koy": is the CEPTE mark clear of the title? Is the line with
  the number and the date on one line?
- G3 On the same screen press "Başlıyorum": within 10 seconds, does the ticket show that you
  are on your way, with a way to finish? Compare with the Bugün tab.
- G4 Finish it and write the postcard. On the dark celebration screen, are the clock and
  battery at the top readable? And on the light screen after it? Is the title whole?
- G5 Take another suggestion, start it directly, give it up. What do the ticket and Profil >
  Biletler say?

H. Ekle
- H1 Ekle > Yaz: type a sentence, leave the app with the back key, open it from its icon, go
  to Ekle > Yaz: is the text there?
- H2 The same with the HOME key (`adb shell input keyevent KEYCODE_HOME`).
- H3 Finish and save that memory, then open Ekle again: is it empty? Delete a draft: does it
  stay deleted after you reopen the app?

I. Settings
- I1 Turn "Kozmik katman" off: is there any sky or horoscope card left in Bugün, Keşfet and
  Sen? Turn it on: do they come back?
- I2 Gizlilik Merkezi, the map "Kim neyi görür": is every label whole and on the screen?

J. Signing out and in
- J1 Sign out. Sign-up > "Giriş yap" > sign in by e-mail. Then the back key on the main
  screen: do you leave the app?
- J2 Sign out, first screen > "Giriş yap" > sign in. Back key again.
- J3 Sign in with a wrong password, keyboard open: is the message visible?

Decided by the team, do not report: light theme only, Turkish only, the names "His Puanı" and
"HP", the name shown in the passport, the Nova tab on the right edge.

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN /
DENENEMEDİ | Ekran | Ne gördüm`. Use DENENEMEDİ when you could not really check it, and say
why. Then the problems in the usual format. Start the title of a problem with its check, like
"[G3] ...". Turkish, severity words in English. List at the end what you did not reach.
