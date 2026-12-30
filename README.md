# Options Scanner

Checks your watchlist against a fixed set of chart and option rules and shows the few tickers that pass, each with one option contract, a score, charts and the reasons in plain words. It runs on your own computer, and it **never places, previews or changes an order**.

![The dashboard with two setups on watch, META and SPY](pictures/dashboard.png)

*After a real scan on December 24, 2026: no pick, two setups on watch.*

> These are trade setups, not recommendations or financial advice. No rule in this app has been shown to earn money reliably with short-dated options. Most picks do not make money, and an option can lose everything you paid.

## Download

| Your computer | File |
|---|---|
| **Mac with an Apple chip** (M1 or newer) | [Options-Scanner-Mac-Apple.dmg](https://github.com/disruptivethinkinginc/Options-Scanner-Releases/releases/latest/download/Options-Scanner-Mac-Apple.dmg) |
| **Mac with an Intel processor** | [Options-Scanner-Mac-Intel.dmg](https://github.com/disruptivethinkinginc/Options-Scanner-Releases/releases/latest/download/Options-Scanner-Mac-Intel.dmg) |
| **Windows 10 or 11** | [Options-Scanner-Windows.exe](https://github.com/disruptivethinkinginc/Options-Scanner-Releases/releases/latest/download/Options-Scanner-Windows.exe) |

Which Mac do you have? Open the Apple menu, then **About This Mac**. Beside **Chip** it says Apple; an older Mac says **Processor** and Intel instead. The app needs macOS 12 or newer, or Windows 10 version 1809 or newer.

## Install it

Your computer asks for your permission once, because the app does not come from a store and its maker is not registered with Apple or Microsoft. Only go on if you got the file from this page.

### On a Mac

1. Open the file you downloaded and drag **Options Scanner** onto **Applications**.
2. Open Options Scanner in your Applications folder. Your Mac says that it was not opened. Click **Done**, not Move to Trash.
3. Open the Apple menu, then **System Settings**, then **Privacy & Security**. Scroll down to **Security** and click **Open Anyway** beside Options Scanner. The button is there for about an hour after step 2.

   <img src="pictures/open-anyway.png" width="520" alt="Privacy &amp; Security in System Settings. Beside the line “Options Scanner” was blocked to protect your Mac is the button Open Anyway.">

4. Click **Open Anyway** once more and enter your Mac's password.

### On Windows

1. Open the file you downloaded. If Windows says that it protected your PC, click **More info**, then **Run anyway**.

   <img src="pictures/run-anyway.png" width="720" alt="Two pictures of the blue window with the title Windows protected your PC. In the first, the words More info are marked; in the second, the button Run anyway.">

2. Click **Install**, then **Finish**. The app opens, and it is on your desktop and in the Start menu.

The first page of the app then leads you to your first scan. That works without any account.

## Updates

The app looks here every few hours and tells you when there is a new version. **Update now** installs it and opens the app again, with your settings, keys and saved scans in place. Nothing is installed until you say so. You can switch the check off in **Settings**.

**Did you use an older copy that you started from a folder?** Install the app, then press **Bring your settings, keys and saved scans** on its first page. The same button is in **Settings**, under **Data from an older copy**. Your settings, keys and scans come along.

## Where prices come from

| | Cost | What you get |
|---|---|---|
| Nothing to set up | Free | **Delayed** prices from Yahoo Finance. Option quotes are about 15 minutes late. |
| [tastytrade](https://tastytrade.com) account with money in it | No charge for the data | **Live** prices. You create a key once and paste two values. |
| [Charles Schwab](https://www.schwab.com) brokerage account | No charge for the data | **Live** prices. Schwab approves your key first, which can take a few days. You sign in again every 7 days. |

Open **Setup** and choose a broker. The guide shows one small step at a time and tests the key at the end. The app asks for permission to read prices only, and never asks for your password.

## What it looks for

- **Picks:** a stock or fund that breaks out of its price range of the last 20 trading days, or out of a triangle, double top, double bottom or flag, in the direction of its daily trend, on at least 1.5 times its normal volume. In the first hour after the open, when breaks are less certain, it asks for 2 to 3 times the normal volume. The option contract also has to pass limits on price gap, delta and time left. Each pick lists up to 4 contracts, out to the number of days in your settings, and shows what each would gain or lose at different prices of the stock.
- **Watching:** breaks that still miss something, and short dips in a long up-trend.
- **Expiring today (0DTE):** options that expire the same day, only with live prices, between 10:00 AM and 1:30 PM Eastern. They are kept apart from the picks and carry a warning, because people who buy these options lose money on average. You can switch them off.

A scan shows up to 5 picks and watched setups together, and up to 5 same-day setups. Many scans have no pick. That is a normal result. The **Rules** page in the app lists every rule, who documents it and what testing found.

## Check a contract you have in mind

On the page **Check a contract** you name any option: ticker, call or put, expiration and strike. The ticker does not have to be on your watchlist. The app answers in a few seconds:

- every rule check it passes or misses, with what the app found and what the rules need
- what would have to change for the rules to pick it, and what only another contract or one of your settings can change
- what the stock has to do for the contract to make money, with a table of gains and losses at different prices and days
- what is good and bad about the contract and the strikes around it
- which contracts the rules would choose at today's prices

It gives no advice and recommends no trade. This works without Claude.

## Claude's review (optional)

With your own Anthropic API key, Claude does a second check when you ask for it: press **Check the news** on a setup, or **Review all** above the picks. It searches the web for recent news and dated events, explains in plain words why each symbol came up, and warns you if earnings fall inside the planned hold. On the page **Check a contract** it can also research the one contract you name, up to its expiration. It never changes a score, a pick or a contract, and everything else works without it.

The API is paid for separately from the Claude app. Expect roughly $0.50 to $1.50 for a review of all setups of a scan with the standard model, and less for a single setup, with the cheaper models, or when the same setups come up again. The app shows an estimate after every review.

## What is sent where

| To | What |
|---|---|
| Your broker | Requests for stock quotes and option chains, with your key. Anything else is refused before it is sent. |
| Yahoo Finance | The tickers on your watchlist. |
| SEC, Nasdaq Trader, Federal Reserve, Bureau of Economic Analysis, Census Bureau | Requests for official news, under a generic program name. The SEC is asked about the companies a scan shows. |
| GitHub | A request for this page's list of versions. Nothing about you or your computer. |
| Anthropic, only if you add a key and ask for a review | What the scan found about the setup, the official news, and what Claude itself found in the last 4 hours. A review of all setups also sends the tickers on your watchlist. |

Your settings, keys and scans stay on your computer: on a Mac in `Library/Application Support/Options Scanner` in your home folder, on Windows in `%LOCALAPPDATA%\Options Scanner`. The keys are encrypted on Windows but not on a Mac, so do not share that folder.

## If something does not work

| What you see | What to do |
|---|---|
| Mac: there is no **Open Anyway** button | Open Options Scanner in your Applications folder once more, then look again. |
| Mac: the app says it is still on the disk it came on | Quit it, drag it onto **Applications**, and open it from there. |
| Mac: a note says that Options Scanner was prevented from changing apps | Open **System Settings**, **Privacy & Security**, **App Management**, and allow Options Scanner. Then update again. |
| Windows: **Smart App Control** blocked it | Some new Windows 11 PCs block every app whose maker is not registered, and offer no way around it for a single app. The app does not run there while Smart App Control is on. |
| Windows: your virus scanner removed it | Some scanners distrust apps that few people have. Restore the file in the scanner's list and allow it, but only if it came from this page. |
| "tastytrade is not connected yet" or "Schwab is not connected yet" | Open **Setup** and connect the broker, or scan with delayed prices. |
| "tastytrade did not accept the key" | Copy both values again, each one whole. If you made a new Client Secret, make a new grant too. Do not keep trying the same values: tastytrade blocks a connection for some hours after too many failures. |
| "Your weekly Schwab sign-in has ended" | Schwab ends every sign-in after 7 days. Open **Setup** and sign in again. |
| "Your Anthropic account has no API credit left" | Add credit at platform.claude.com under **Billing**. A Claude app plan does not count. |
| Anything else | Open **Settings**, press **Create report**, and send the file to the person who gave you the app. It holds no keys, passwords or account numbers. |

**To remove the app:** on a Mac, drag it from Applications to the Trash. On Windows, use **Settings**, **Apps**. Your data stays unless you delete its folder too; Windows asks.
