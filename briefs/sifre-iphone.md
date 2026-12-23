# Brief: the password box of sign-up page 1 on iPhone (live server, no account)

> **FIRST RULE, before anything else. The app talks to the live server, used by real people.**
> Never press "Hesabımı oluştur" (last button of sign-up page 3), not even with empty boxes.
> Never press "Apple ile devam et" or "Google ile devam et". Never send a filled sign-in or password form.
> These buttons sit close to others: take a fresh screenshot before each tap near them, and never tap
> where a button was before a scroll. If it happens by mistake: stop, cancel, and write it in the report.
> In this brief "Devam et" is not pressed either: you never leave page 1.

> Closed on 2026-12-23: the yellow box is the simulator's own, a real iPhone does not show it. Use this checklist only
> to compare versions; here the box IS written down, and the eye is opened only where a row says so.

Read AGENT_BRIEF.md, then briefs/kayitsiz.md. ONLY the check below. Budget: about 110 actions.
The same check is done on two versions of the app: do every step in the same way, and write what you
saw, not what you expect.

NEVER use the tool that types or pastes text, not even for the e-mail: after it the screen keyboard
does not come back on the simulator. Write only by tapping the keys of the screen keyboard, one tap at a
time. If the keyboard does not appear, the try does not count: write DENENEMEDİ.

One try = open the app from closed (`gesture.sh relaunch`), "E-postayla hesap oluştur", prepare the page as below,
tap the password box, tap `g` `y` `u` `l` `p` `j`, screenshot after the FIRST letter and after the last, tap
the delete key once, screenshot. If iOS offers a password of its own, refuse it, and say so.

- S1 E-mail empty, eye closed. 3 tries.
- S2 E-mail written with the keys (`a@b.co`), eye closed. 3 tries.
- S3 E-mail empty, eye opened BEFORE the first letter. 2 tries.
- S4 E-mail written with the keys, eye opened before the first letter. 2 tries.
Order: S1, S2, S3, S4 once each, then the rest, so that every row has at least one try.

For each try: does the box turn yellow, after which letter? Which text is on it (copy it)? How many of the six
letters went in (count the dots, or read them with the eye open; also the value in the element list)? Does the delete key take one away?

Report: start report.md with a table, one row per try: `Deneme | E-posta | Göz | Sarı kutu | Kutudaki yazı |
Giren harf (x/6) | Silme çalıştı mı | Ekran`. Then one line per row of S1-S4 with the count ("3/3 sarı").
Nothing else, except a crash. Turkish.
