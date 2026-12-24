# What is new

The newest version comes first. The app shows these lines to people before they update, so they are written for them.

## 2.2.0 (2026-12-24)
- A scan in the first hour of trading now finds today's breaks. Until now nothing from the same day could show before 10:30 AM ET, because a break had to wait for a finished 1-hour bar.
- From 9:35 a finished 5-minute bar can confirm a break, if the stock trades at least 3 times its normal volume. From 9:45 it is a 15-minute bar on 2 times. From 10:30 on the rules are the same as before.
- Such a pick is marked "Early break", which can lower its suggested size. In our test on 49 past days, options bought on early breaks did about as well as those bought at 10:30. That is too few days to prove anything.
- Before 10:30 an option needs 25 contracts traded that day, not 100, because little has traded by then.
- The watch list now says which bar can confirm a break, when it ends and how much volume it takes. Stocks already past their level come first.
- As before, a setup that an earlier scan of the same day already showed gets up to 5 extra points. Early scans now find more setups, so this happens more often.
- If a bar ends while a scan is still running, the result says so, and you know that it is worth scanning again.
- When you add a scheduled scan, 9:46 AM is a ready-made choice: right after the first 15 minutes.

## 2.1.1 (2026-12-24)
- The app looks for a new version soon after your computer wakes up. Hours asleep did not count before, so the notice could come late.
- If an update cannot be installed, the app keeps showing you the reason. Until now its next look for a new version could wipe the message away.

## 2.1.0 (2026-12-24)
- Options Scanner is now an app that you install, with a window of its own, on Mac and Windows.
- It tells you when there is a new version. One button installs it and opens the app again, with your settings, keys and scans in place.
- Your settings, keys and scans have a fixed place on your computer, so they stay when the app changes. If you used an older copy, you can bring them over on the first page or in Settings.
- The clock at the top knows market holidays and the days when the market closes early.
- If the prices of a stock or an index do not come, a scan asks for them once more, and says so if they are still missing.
