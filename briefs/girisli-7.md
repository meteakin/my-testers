# Brief: deleting the account, short checklist (isolated test server)

Read AGENT_BRIEF.md, then briefs/girisli.md: the test server, your account and the code by
e-mail apply. Only the goal below is different.

Create your account and go through the questions as quickly as you can, with valid answers
and few screenshots; report nothing about that part. Then do ONLY this. Budget: about 80
actions in all. Answer from what you saw on a screenshot, never from what you expect.

- U1 Before deleting: start one experience, so that the account has a ticket and a
  notification. Then Ayarlar, the page that deletes the account, your password, up to the final
  confirmation. Do not confirm yet.
- U2 Confirm and film the wait, in ONE command. X Y is the confirming button:
  - kenji and mehmet, with three back presses in the first second:
    `adb shell "input tap X Y; for i in 1 2 3; do sleep 0.2; input keyevent 4; screencap -p
    /sdcard/w$i.png; done; for i in 4 5 6 7 8; do screencap -p /sdcard/w$i.png; sleep 0.5; done"`
    (write `\$i` for `$i`)
  - anna and grace, without back presses: the same command without `input keyevent 4;`
  Then `adb pull /sdcard/w1.png results/<persona>/w1.png` and so on, and look at each picture.
  Which page is on each? Is it waiting, is a page of the account open, is it "Hesabın silindi"?
- U3 If "Hesabın silindi" is on the screen, leave it in YOUR way, once:
  mehmet: the back key. anna: the arrow at the top left. grace: the button "Tamam".
  kenji: the home key, `adb shell am force-stop <package>`, open the app from its icon.
  Where do you arrive? Is it the first screen, without tabs?
- U4 From there the back key: do you leave the app? Open it from its icon: what is there?
  Pull down the notifications: is anything of the deleted account left?
- U5 Only if "Hesabın silindi" was already gone in U3: make a second account
  (`test<persona>2@example.com`, username `test<persona>2`), delete it with no back press at
  all, and do U3 with it.

Report: start report.md with a table, one row per check: `Kontrol | TAMAM / SORUN /
DENENEMEDİ | Ekran | Ne gördüm`; for U2 one line per picture. Use DENENEMEDİ when you could not
really check it, and say why. Then only problems of these checks, in the usual format. Turkish,
severity words in English.
