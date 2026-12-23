# Brief: the welcome screen with Apple and Google visible (live server, no account)

> **FIRST RULE, before anything else. The app talks to the live server, used by real people.**
> Never press "Hesabımı oluştur" (last button of sign-up page 3), not even with empty boxes.
> Never press "Apple ile devam et" or "Google ile devam et". Never send a filled sign-in or password form.
> These buttons sit close to others: take a fresh screenshot before each tap near them, and never tap
> where a button was before a scroll. If it happens by mistake: stop, cancel, and write it in the report.

Read AGENT_BRIEF.md, then briefs/kayitsiz.md. ONLY the check below. On the welcome screen press NO button at all: only open, look and scroll. Budget: about 50 actions.
Answer from what you saw on a screenshot, never from what you expect.

- K0 Write down the screen in dp (`adb shell wm size`, `adb shell wm density`) and the kind of
  navigation (three keys or gesture bar).
- K1 For text size 1.0, then 1.3, then 2.0 (`adb shell settings put system font_scale <n>`): force-stop,
  open, wait until "Apple ile devam et" AND "Google ile devam et" are on the screen. A round without
  both does not count: write DENENEMEDİ for it. Do not scroll. Screenshot. For each of "E-postayla hesap oluştur" and "Giriş yap":
  whole, cut, under the navigation keys, or not on the screen? Copy the bounds from the element list.
  Then scroll to the end, screenshot: are both whole and above the navigation keys?
  Two rounds for each text size.
- K2 At each text size: is there a sign that the page goes on below (a part of a button, a cut line)?
- K3 If a button is not whole and above the navigation keys at first sight: how many dp are missing? (the end
  of the button after the scroll, plus the distance scrolled, minus the top of the navigation keys; dp = px * 160 / density)
- Order: 1.0 (two rounds), 1.3 (two rounds), then 2.0 if the budget allows.
- Put the text size back to what it was at the start.

Report: start report.md with a table, one row per text size and round: `Yazı | Tur | Apple ve Google var mı |
E-postayla hesap oluştur | Giriş yap | Kaydırınca | Sınırlar | Ekran`. Then the problems.
Turkish, severity words in English. List at the end what you did not reach.
