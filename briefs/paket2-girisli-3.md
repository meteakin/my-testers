# Brief: signed-in screens, third look at the larger round (isolated test server)

Read AGENT_BRIEF.md, then briefs/girisli.md: the test server, your account, the code by e-mail, the
test friends and "Not bugs here" all apply. Only the goal below is different. Budget: about 130 actions.
Create the account and answer the questions with few screenshots.

Everyone
- Q1 Requests. `elifarkadas` asks to be friends soon after the sign-up: accept. About a minute later she sends two
  experience invitations ("Sahilde yürüyüş", "Müze gezisi") and a partner (Duo) request. `denizarkadas`
  asks to be friends after about 4 minutes. Accept "Sahilde yürüyüş", refuse "Müze gezisi", refuse
  Deniz. The partner request: mehmet and anna accept, kenji and grace refuse. For EACH answer: the number on the envelope
  before and after, close and open the inbox: is the news still there as unread? Leave time between: do Q2-Q5 while you wait.
  What does not arrive in 6 minutes: DENENEMEDİ.
- Q2 The top bar: 5 changes of tab after a scroll. Is it there at once?
- Q3 Ekle: write a sentence, choose `elifarkadas` in "Kiminle" (not Deniz), "Sil", then "Geri al" within 3 seconds: is all back?
- Q4 End to end, LAST: "Çıkış yap", "Şifremi unuttum" to the end ("Şifren güncellendi" readable?), sign in with the
  network off (`adb shell "svc wifi disable; svc data disable"`): which text, does it hold an address (http, 10.0.2.2)
  or technical words? Network on, sign in: name and things there, and the number on the envelope as you left it? Then delete the account.

mehmet and kenji
- Q5 "Kartı düzenle" on a posted card, network off, "Kaydet": which sign is beside "Kaydedilemedi" (a tick or a
  warning)? Screenshots at about 2, 6 and 10 seconds after it appears: until when is it there? Is the text kept?
- Q6 The same with the network cut WHILE you edit, "Kaydet" at once: how many seconds does "Kaydediliyor" stay
  (screenshots at 10, 20 and 25 seconds)? Twice.
- Q7 Choose a fourth feeling where three is the most ("En fazla üç his"): is the notice readable, how long?
- Q8 "Bize yaz" in Ayarlar with the network off: which text, any address in it, is your message kept?

anna and grace, at your own large text
- Q9 Post a card with a title of two lines. The page after it: "POSTALANDI" in one line? Does the stamp touch the
  title? Is "Pasaportuna ilk damga vuruldu. Profil'de görürsün." readable to its end? (mehmet and kenji look at this
  last sentence too.)
- Q10 The back of the card in Ekle: do "Evet / Belki / Hayır" and "Ücret" overlap? Is "Bağlantı" in one piece? Does
  the day in the round postmark stay inside the ring? anna: once more at text size 2.0
  (`adb shell settings put system font_scale 2.0`, back to 1.3 after).
- Q11 In Keşfet, on a suggestion, "...", "Bana göre değil": is "Gönder" whole and above the navigation keys? Does the
  sheet fit on the screen, can you scroll to all of it? anna: at 1.3 and at 2.0.

- Any crash: save `adb logcat -b crash -d`, `adb logcat -b all -d` and `adb shell dumpsys dropbox --print
  SYSTEM_TOMBSTONE` whole into files in results/<persona>/ BEFORE the next screenshot.

Decided by the team, do not report: as in briefs/paket2-girisli.md. White navigation keys on Android 11 are
known. There is no button that opens an "Öneriler" page.

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN / DENENEMEDİ | Ekran |
Ne gördüm`; Q1 with one line per request. Then the problems, title starting with the check. Turkish, severity
words in English. List at the end what you did not reach.
