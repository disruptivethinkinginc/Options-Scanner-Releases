# What is new

The newest version comes first. The app shows these lines to people before they update, so they are written for them.

## 2.4.0 (2026-12-29)
- Claude's review now runs when you press a button. Each card has **Check the news**, which reviews that one setup. Above the picks, **Review all** covers every setup that has no review yet.
- A scan is no longer reviewed by itself. If you want that back, choose it in Setup under "When to review". If you had chosen a setting there yourself, it stays as it was.
- One setup takes up to 5 web searches, where a review of three or more setups takes up to 12. It sends Anthropic only what the scan found about that setup, not your watchlist. The market's news and "Also in the news on your watchlist" come with Review all.
- You can press several cards one after the other. What you press while Claude is busy waits in line and goes out together.
- If a review fails or you stop it, what Claude found before stays on the cards. The foot of the page shows what all reviews of a scan cost together.

## 2.3.0 (2026-12-29)
- A setup no longer has to be able to double your money. Until now a contract was shown only if the stock could reach the price where the option doubles within 1.75 normal moves. Only contracts with less than about three weeks left can do that, which is why you saw short-dated options whatever your days-out setting was.
- Contracts now reach out to the number of days in your settings (31 unless you changed it). A card lists up to 4 of them as contract pick 1, 2, 3 and 4. Pick 1 loses the smallest share of its price if the stock stands still.
- A table on each card shows what every contract pick would gain or lose by the exit day if the stock is back at its level, has not moved, makes a normal move, reaches an earlier high or low, or reaches the pattern's target. These are estimates, not forecasts. There is no fixed profit target any more: you choose yours.
- Expect more picks and higher scores. A contract with more days left loses less while you wait, and that earns points. In our test such contracts did about as well on average as the short ones, with smaller swings both ways.
- New setups: the bull flag and the bear flag, a short pause after a sharp move. They count like every other level, with the trend and on heavy volume. In our test they did about as well as 20-day breaks, and 4 in 5 were a 20-day break on the same day. Flags against the trend did no better than an ordinary day.
- A level that lies beyond both averages is now watched also when the trend is mixed.
- Watch cards say in plain numbers what is still missing: the price against the level, the volume against what it takes, and how the gap compares with a normal day's move. This replaces the bar that said "A normal day away".
- Cards are easier to read. The plan is a short list. The trend on each chart is written out, where the marks used to look like menus. Claude's review and the news are rows that open, with the verdict on the row. "Why this setup?" stands near the top.
- Options that expire today (0DTE) keep their own limit and target. Their test used both, and it has not been run again.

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
