# Brief: signed-in screens, larger round (isolated test server)

Read AGENT_BRIEF.md, then briefs/girisli.md: the test server, your account, the code by
e-mail, the test friends and "Not bugs here" all apply. Only the goal below is different.

Create your account and go through the questions with few screenshots, but answer F1 on the
way. Budget: about 130 actions in all. Answer from what you saw on a screenshot or in the
element list, never from what you expect. Do the parts in the order of YOUR list:
mehmet: E, G, H, J. anna: G, E, J, H. grace: G, J, E, H. kenji: H, E, J, G.

F1 In the questions: leave the date of birth empty where it is asked and go on: is the text
   clear? In the city search, are the suggestions visible above the keyboard?

E. Tickets
- E1 Keşfet, "Başlıyorum" in the list. In the element list, is the button that comes in its place
  still called busy after 10 seconds?
- E2 The running ticket: is the time left on ONE line, whole? Is the line with the starting time
  whole? Wait until it changes once.
- E3 A ticket that is not started: title, description, SÜRE, BÜTÇE, KİMİNLE, "BAŞLIYORUM": whole,
  nothing on top of each other, no word broken? The same in Profil > Biletler.
- E4 Finish one with a postcard. Are all buttons above the phone's own bar, "Postala" too? On the
  page that celebrates, does anything overlap?

G. Ekle
- G1 Ekle > Yaz, a sentence with a place and a time, "Bitti". What does the page say when Nova has no
  answer? Is it honest? Is the bar where you write free of the phone's own bar?
- G2 The sign with the points: what does it say? Note your points, post the card, note them again.
- G3 The card: "dokun, seç", "Yine gelir miyim?", "Bağlantı", the stamp values: whole, no overlap?
- G4 Delete a saved draft with "Sil": are you asked first, or can you take it back?

H. Leaving without network
- H1 `adb shell "svc wifi disable; svc data disable"`, then Ayarlar > "Çıkış yap". How long does it
  take, what does the app say, where are you? The back key: do you leave the app?
- H2 `adb shell "svc wifi enable; svc data enable"`, sign in again. Name and things there?
- H3 If a notification of the app is in the drawer: sign out, tap the notification, then sign in.
  Do you land on a normal first page? If there is none, write DENENEMEDİ.
- H4 A message from a test friend: open the conversation, go back, open it again. Do the block
  and the buttons say the right thing?

J. The look, at your text size
- J1 Bugün, Topluluk, Keşfet, Ekle, Profil: is every tab name whole? Is the top bar and the tab bar
  there on each visit? Any text cut, broken inside a word, or on top of another?
- J2 Profil: the passport card, "ŞU AN SEÇ", the album. The same question.
- J3 Ayarlar > Gizlilik Merkezi: is every label of the map readable, no dot on a word? The page to
  delete the account: is the hint in the password box whole? Do not delete the account.

Decided by the team, do not report: light theme only, Turkish only, the names "His Puanı" and
"HP", the name shown in the passport, the Nova tab on the right edge, a draft that is gone
after signing out, the torn empty left part of a running ticket. Links look lower than 48 dp,
but their touch area is larger than the text.
On a phone with high contrast text on, Android draws text black or white with an outline.

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN /
DENENEMEDİ | Ekran | Ne gördüm`. Then the problems in the usual format, title starting with the
check, like "[E2] ...". Turkish, severity words in English. List at the end what you did not
reach.
