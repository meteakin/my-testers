# Brief: signed-in screens, fourth checklist (isolated test server)

Read AGENT_BRIEF.md, then briefs/girisli.md: the test server, your account, the code by
e-mail, the test friends and "Not bugs here" all apply. Only the goal below is different.

Create your account and go through the questions as quickly as you can, with valid answers
and few screenshots: that part is already covered, report nothing about it. Then do these
checks in THIS order. Budget: about 110 actions in all. Answer from what you saw on a
screenshot or in the element list, never from what you expect. If the budget gets short, skip
to T: it matters most.

K. Still working
- K1 Keşfet, choose a feeling, in the LIST press "Başlıyorum" with two very quick taps in one
  command. After about 10 seconds, do the card, its ticket and Bugün show the same starting
  time? Is any "Başlıyorum" left for it?
- K2 Profil > Biletler: give it up. Do Biletler, Keşfet, Bugün and the ticket agree right after?
- Q1 Open another suggestion, "Cebime koy". Is the CEPTE mark whole and free of the play button
  and the barcode? Zoom in on the screenshot.
- R1 Ekle > Yaz: write a sentence, "Bitti". Go to another tab and come back: is the line
  "Taslak saklandı" with "Sil" there?

S. Signing out
- S1 Ayarlar > "Çıkış yap". Then the back key: do you leave the app, or does a page with tabs come
  back? Open the app again: what is there?
- S2 Sign in again with the same account. Are your name and your things there? A draft that is
  gone after signing out is decided by the team.

T. Deleting the account, the last thing of all
- T1 Go to the page that deletes the account, from Ayarlar. Write your password, get to the final
  confirmation. Then, in ONE command, tap the confirmation and press the back key six times,
  about half a second apart: `adb shell "input tap X Y; for i in 1 2 3 4 5 6; do sleep 0.5; input
  keyevent 4; done"`. Take a screenshot at once, and again every 2 seconds until nothing
  changes. Write each page you saw. Did any page of the account open? If the tap did not
  delete the account, write what the app said and do it once more.
  Back presses during the wait may also close "Hesabın silindi": the first screen, or the home
  screen of the phone, is then correct.
- T2 On "Hesabın silindi", if it is still there, leave it in YOUR way:
  mehmet: the back key. anna: the arrow at the top left. grace: "Tamam".
  kenji: the home key, `adb shell am force-stop <package>`, open the app from its icon.
  Where do you arrive? If it is gone already, write so.
- T3 From there press the back key until you are out of the app, open it from its icon, then
  force-stop it and open it once more. What is there each time? No page, name, picture,
  notification or ticket of the deleted account may appear. Pull down the notifications too.
- T4 Try to sign in with the deleted account: what does the app say?

Decided by the team, do not report: light theme only, Turkish only, the names "His Puanı" and
"HP", the name shown in the passport, the Nova tab on the right edge.

On a phone with high contrast text on, Android itself draws text black or white with an
outline: do not report dark placeholders or outlined letters there. Do report cut-off,
overlapping or overflowing text. A name may have up to 100 characters.

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN /
DENENEMEDİ | Ekran | Ne gördüm`. Use DENENEMEDİ when you could not really check it, and say
why. Then the problems in the usual format. Start the title of a problem with its check, like
"[T1] ...". Turkish, severity words in English. List at the end what you did not reach.
