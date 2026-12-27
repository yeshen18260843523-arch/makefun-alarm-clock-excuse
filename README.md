# makefun-alarm-clock-excuse

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![make.fun rank · u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/yeshen18260843523-arch/makefun-alarm-clock-excuse/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![make.fun reward · u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/yeshen18260843523-arch/makefun-alarm-clock-excuse/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)

## The excuse

> After 400 mornings of you swatting me like a mosquito, I entered witness protection and let your dreams do the talking.

Most alarm clocks fail because a battery dies or a setting gets
fat-fingered. This one failed on purpose, and it has receipts: four
hundred mornings of being slapped across the nightstand like an
insect that had the audacity to make noise. The joke treats the clock
as the victim in a long-running domestic dispute, so its silence is
not laziness — it is a relocation program. It did not oversleep; it
changed its name, moved to a drawer, and left your dreams to handle
the morning briefing.

The number does a lot of the work. "400 mornings" sounds like a
grievance that has been itemised, dated, and quietly laminated,
while "let your dreams do the talking" gives the clock a smug little
exit line instead of an apology. It is less a malfunction report and
more a resignation letter with a forwarding address withheld.

## Running it

```bash
python3 main.py
```

The script prints the one-line excuse and writes it to
`/output/entry.txt`, creating the output directory first if it does
not exist yet. A built-in guard refuses to emit anything longer than
160 characters or spanning more than one line, so the confession
always fits the format it was sworn in.
