# Brief: the main button of sign-up, one more look (live server, no account)

> **FIRST RULE, before anything else. The app talks to the live server, used by real people.**
> Never press "Hesabımı oluştur" (last button of sign-up page 3), not even with empty boxes.
> Never press "Apple ile devam et" or "Google ile devam et". Never send a filled sign-in or password form.
> These buttons sit close to others: take a fresh screenshot before each tap near them, and never tap
> where a button was before a scroll. If it happens by mistake: stop, cancel, and write it in the report.

Read AGENT_BRIEF.md, then briefs/kayitsiz.md. Every "Never do this" of kayitsiz.md applies:
the server is live. Never press the final button that creates the account, never send a
sign-in or password form, never use Google or Apple. ONLY these checks, nothing else.
Budget: about 90 actions. Several steps may go in one command.

- X1 Cold starts, Android. anna and ravi: 10 rounds. mehmet and grace: 2 rounds.
  Odd rounds start with `adb shell pm clear <package>`, even rounds with
  `adb shell am force-stop <package>`. Then open the app, "E-postayla hesap oluştur", and wait 2
  seconds. On page 1, BEFORE any scrolling, take the screenshot and the element list. Write for
  each round: is "Devam et" whole and above the phone's own bar? The bounds of "Devam et", and
  the bottom end of the inner scrolling area (the number changes when the button moves with the
  page). Also the line of `adb shell dumpsys window displays` that has `cur=` and `app=`.
  After each round, before the next: is the app still in front? If it closed by itself, save the
  crash at once: `adb logcat -b crash -d > results/<persona>/crash-<round>.txt` and
  `adb logcat -d -t 400 > results/<persona>/log-<round>.txt`. At the end run the first command once
  more, even if you saw nothing, and write how many starts there were and how many closed.
- X0 Android, do this FIRST: starts without network, 20 times (mehmet, grace, anna and ravi). Turn it
  off with `adb shell "svc wifi disable; svc data disable"`, clear the old log with
  `adb logcat -b all -c`, then run this 4 times, with N=1, 6, 11, 16 (5 starts each):
  `for i in $(seq $N $((N+4))); do adb shell am force-stop <package>; adb shell monkey -p <package> -c android.intent.category.LAUNCHER 1 >/dev/null; sleep 8; echo "$i pid=$(adb shell pidof <package>)" >> results/<persona>/starts.txt; done`
  An empty pid is a start that closed by itself. After each 5, whatever happened, save
  `adb logcat -b crash -d > results/<persona>/crash-$N.txt` and
  `adb logcat -d | grep -iE "GWP-ASan|libhermes|Fatal signal|FATAL EXCEPTION|has died" > results/<persona>/native-$N.txt`.
  If a pid is empty, or a crash file is more than a header, ALSO save, whole and uncut, before any
  screenshot (the screenshot tool clears the log): `adb logcat -b all -d > results/<persona>/full-$N.txt`
  and `adb shell dumpsys dropbox --print SYSTEM_TOMBSTONE > results/<persona>/tombstone-$N.txt`. Do
  the same for a crash in any other check. GWP-ASan in a list of memory regions says nothing by
  itself: copy the "signal", "Abort message", "Cause" and first 10 "backtrace" lines to the report.
  Write: starts that closed / starts, and whether a GWP-ASan line is there even without a
  crash. In the end turn the network on: `adb shell "svc wifi enable; svc data enable"`.
- X2 In rounds 1, 2, 5 and 6 (all rounds, if you have only 2): fill page 1 with made-up valid
  data, go to page 2, write the same things on arrival, then back to page 1, the same again.
- X3 One time: up to page 3 and its last button, without pressing it. Is it reachable, whole?
- X5 anna and ravi, AFTER the other checks: the largest text on a phone with the three navigation keys.
  `adb shell settings put system font_scale 2.0`, force-stop, open. On sign-up 1, 2, 3, on sign-in and on
  "Şifremi unuttum": scroll to the end. Does the main button end ABOVE the navigation keys, whole? With
  the keyboard open and closed: is there an odd empty strip? grace: the same pages, no setting to change.
- X6 mehmet: sign-in, "Şifremi unuttum", sign-up 1 to 3 at normal text size: the button stays in its place
  below, nothing covered, going back keeps the fields. Empty form on each of the first three: can you
  read what is missing with the keyboard open?
- X4 iPhone: open the app from closed 3 times (`gesture.sh relaunch`). Each time page 1: is the main
  button fixed, or does it move with the page? Can you reach all of it? Once, go through pages 1,
  2, 3 to the last button and back to 1. With everything empty, press "Devam et" on page 1: can
  you read what is missing? Type `gyulpj` in the e-mail: is it whole while the cursor is there?

Report: start report.md with a table for the rounds: `Tur | Açılış (temiz / zorla kapatma) | Sayfa |
Devam et tam mı | Devam et sınırları | Kaydırma alanının alt ucu | cur / app | Ekran`. Then one row
per other check with TAMAM / SORUN / DENENEMEDİ. Turkish, severity words in English.
