# Brief: signed-in screens, short checklist (isolated test server)

Read AGENT_BRIEF.md, then briefs/girisli.md: the test server, your account, the code by
e-mail, the test friends and "Not bugs here" all apply. Only the goal below is different.

Create your account and go through the questions as quickly as you can, with valid answers
and few screenshots: that part is already covered, report nothing about it. Then do these
checks in THIS order. Budget: about 90 actions in all. Answer from what you saw on a
screenshot or in the element list, never from what you expect.

J. Signing out and in
- J1 Sign out. First screen > "E-postayla hesap oluştur" > "Giriş yap" > sign in with your
  e-mail and password. Then press the back key on the main screen: do you leave the app, or
  does a signed-out screen come back? If one does, is there anything typed in its fields?
- J2 Sign out, first screen > "Giriş yap" > sign in. Back key again: same questions.
- J3 Sign out, sign in with a wrong password, keyboard open: is the message visible?

I. Settings
- I1 Gizlilik Merkezi: turn "Kozmik katman" off. Is any sky or horoscope card left in Bugün,
  Keşfet and Profil > Sen? Turn it on: do they come back?
- I2 Gizlilik Merkezi, the map "Kim neyi görür": is every label whole and on the screen?

K. Starting and giving up
- K1 Keşfet, choose feelings, on a suggestion card in the LIST press "Başlıyorum". Take a
  screenshot after about 2, 10 and 30 seconds: what does the card say each time?
- K2 Open that same card's ticket: does it show that you are on your way? And Bugün?
- K3 On that ticket press "Bıraktım" and choose a reason. What do the ticket, Keşfet, Bugün
  and Profil > Biletler say right after, and after a minute?

L. Opening the app
- L1 Close the app fully (`adb shell am force-stop <package>`) and open it from its icon, five
  times. Each time wait up to 15 seconds: does it get past the loading picture? Note each
  result. If it stays, take a screenshot, wait 30 seconds more, and copy the last lines of
  `adb logcat -d -t 200` about the app into the report.

H. Ekle
- H3 Ekle > Yaz: write a short memory, finish and save it. Open Ekle again: is it empty?

Decided by the team, do not report: light theme only, Turkish only, the names "His Puanı" and
"HP", the name shown in the passport, the Nova tab on the right edge.

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN /
DENENEMEDİ | Ekran | Ne gördüm`. Use DENENEMEDİ when you could not really check it, and say
why. Then the problems in the usual format. Start the title of a problem with its check, like
"[K1] ...". Turkish, severity words in English. List at the end what you did not reach.
