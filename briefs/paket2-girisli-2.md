# Brief: signed-in screens, second look at the larger round (isolated test server)

Read AGENT_BRIEF.md, then briefs/girisli.md: the test server, your account, the code by e-mail, the
test friends and "Not bugs here" all apply. Only the goal below is different. Create the account
and answer the questions with few screenshots. Budget: about 120 actions in all.

- Z1 The top bar (points, emergency help, inbox): scroll down on a tab, change to another tab. Is the bar
  there at once? From each of Bugün, Topluluk, Keşfet, Ekle, Profil to the next. 5 changes.
- Z2 The draft: Ekle, write a sentence, add a photo if you can, choose someone in "Kiminle", go to
  another tab and come back. "Sil": take the screenshot within 3 seconds. Is there "Taslak
  silindi" with "Geri al"? Press it: is all back (text, photo, Kiminle)?
- Z3 Again: "Sil", then at once write a new text and only then press "Geri al", if it is still there. The
  old draft must not replace the new text. What happens?
- Z4 "Kartı düzenle" on a posted card: change the text and save. Is there a notice? Then network off
  (`adb shell "svc wifi disable; svc data disable"`), change, save: is there a readable error,
  and is your text still there? Network on again.
- Z5 Out of scope: there is no button that opens an "Öneriler" page. Do not look for it; write "kapsam dışı".
- Z6 Accept the friend request of the test friend in the inbox, close, open again: is the request still
  there as unread?
- Z7 Sign out. "Şifremi unuttum" to the end: is there a text that says the password was changed (a
  screenshot 1 second after the button and one after 5)? Sign in without network: which text?
  Any technical words? With network: name and things there.
- Z8 A ticket that is not started: is the whole title readable? The page after posting a card: does the
  stamp cover the title, is every sentence whole?
- Z9 At text size 2.0 (`adb shell settings put system font_scale 2.0`, put it back after): in Keşfet, on a
  suggestion, open "Bana göre değil": does the sheet fit, is its last button whole and above the navigation keys,
  does it scroll?  Post a card with a title of two lines: does the POSTALANDI stamp touch the title, is
  its word in one piece? On the back of the card: does the day in the round postmark stay inside the ring?
- Any crash: save `adb logcat -b crash -d`, `adb logcat -b all -d` and `adb shell dumpsys dropbox --print
  SYSTEM_TOMBSTONE` whole into files in results/<persona>/ BEFORE the next screenshot.

Decided by the team, do not report: as in briefs/paket2-girisli.md. White navigation keys on Android 11
are known.

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN / DENENEMEDİ |
Ekran | Ne gördüm`. Then the problems, title starting with the check. Turkish, severity words in
English. List at the end what you did not reach.
