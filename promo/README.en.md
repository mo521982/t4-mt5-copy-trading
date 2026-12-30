# XINHUI API Copy Trading — MT4 ⇄ MT5 (Free 2 + 2)

[中文说明](README.md) · **English guide**

> **Language note:** this page is the English guide. v0.4.26 includes a full English interface with a Chinese/English toggle (login window top-right, main window header "EN / 中文"); restart to apply. First launch follows the Windows display language.

## In 30 seconds

- **What it is:** a Windows copy-trading client that connects directly to broker servers through APIs. No EA and no MT4/MT5 terminal needs to stay open for each account.
- **MT4 ⇄ MT5:** an MT4 master can copy to MT5 followers, and an MT5 master can copy to MT4 followers.
- **Free forever:** register and use **2 custom master accounts + 2 follower accounts** free, with no time limit.
- **Speed:** trades normally sync in about 1 second, depending on network and broker-server conditions.
- **Scale:** one VPS can typically run 50–100 accounts, depending on VPS resources, network, and broker servers.
- **Important:** the computer or VPS running the client must stay **powered on and online 24/7**. If it sleeps, shuts down, or loses network access, copying stops and existing positions will not close in sync.

## Download

Current version: **v0.4.26**

- **GitHub Release (recommended outside mainland China):** https://github.com/mo521982/t4-mt5-copy-trading/releases/tag/v0.4.26
- **Direct ZIP:** https://github.com/mo521982/t4-mt5-copy-trading/releases/download/v0.4.26/xinhui-copy-client-v0.4.26-win-x64-standalone.zip
- **China mirror:** https://pan.2xinhui.com/d/Koofr/XINHUI%20API%E8%B7%9F%E5%8D%95/xinhui-copy-client-v0.4.26-win-x64-standalone.zip

ZIP size: **70,979,401 bytes**  
SHA256: `97f69de05ca29895d5b45ab083eb0437c1fc4b881138ce5925b1d6075c15a6e8`

Do not run the file if the checksum does not match. Windows SmartScreen may warn because the program is unsigned; verify the source and SHA256 first, then choose **More info → Run anyway** if you decide to proceed.

Extract the ZIP to a fixed folder (for example `D:\XinhuiAPI`) and run `XinhuiCopyClient.exe`. Do not run it from inside the ZIP. Keep `servers.ini` in the program folder. When upgrading by overwriting files, preserve `servers.ini` and `client.json`.

**System requirements:** 64-bit Windows 10 / Windows Server 2016 or later. macOS cannot run it directly; use a Windows VPS or a Windows virtual machine.

## Pricing

| Plan | Price | Included | Best for |
|---|---:|---|---|
| Free | 0, forever | 2 custom masters + 2 followers | Your own signal and one or two follower accounts |
| Basic | 30 X-coins/month | Unlimited custom master and follower accounts; built-in signals not included | Many accounts copying your own signal |
| With built-in signals | 350 X-coins/month | Both built-in signals, unlimited followers, plus unlimited custom masters/followers | Long-term use of the built-in signals |
| Built-in signals by day | 15 X-coins / follower / trading day | One built-in signal; copying both costs double; weekends/non-trading days are not charged | Trying a built-in signal first |

- **1 X-coin = 1 CNY**, and X-coins do not expire.
- The 350 plan already includes Basic; you do not pay another 30.
- Daily built-in-signal billing charges trading days only. A charge already made for the day is not refunded if you stop later that day.
- If the X-coin balance is insufficient, new copied trades pause while close synchronization continues. The account does not go into debt; copying resumes after top-up. The free custom 2 + 2 allowance is not affected by a paid plan expiring.
- X-coin cards: 100 for $15, 300 for $45, 350 for $52.50, and 500 for $75. Buy at https://shop.2xinhui.com/products/xinhui-api-xcoin-card . Delivery format is `card-number password` (separated by a space). Guest checkout and automatic delivery are supported; payment methods are shown at checkout.
- Strategy-market prices are set by each provider and charged in X-coins by day or month, as shown on the strategy page.

## Glossary

- **Master / signal account:** the account whose opens and closes are copied.
- **Follower account:** the account that copies the master.
- **Custom signal:** your own master account.
- **Built-in signals:** two included trend-hedging signals, one MT5 and one MT4. They are visible by default; you pay only if you copy them.
- **Investor / read-only password:** can view positions but cannot trade. Use it when adding a master.
- **Main / trading password:** can open and close trades. Use it only when adding a follower on your own computer/VPS.
- **Equity:** balance plus floating profit/loss.
- **X-coin:** the software wallet unit; 1 X-coin = 1 CNY, no expiry.
- **Client:** the downloaded Windows program (`XinhuiCopyClient.exe`) that performs copying.
- **VPS:** an always-on cloud Windows computer, recommended for live copying.
- **Equity scaling:** lot size is converted by follower equity ÷ master equity.
- **Floating-loss copying:** optional and off by default. The follower joins the whole basket only after the master's basket floating loss reaches your threshold.

## Main features

- MT4/MT5 cross-copying with free master/follower combinations.
- Copies trades opened after copying starts; closes are synchronized automatically.
- Lot modes per follower: equity scaling, equal lots with multiplier, or fixed lots.
- 444 built-in broker servers (including WeTrade and Bitget); you can also enter a server address and port manually.
- Manual catch-up for missed trades: one account or all accounts, with preview and confirmation first. It never auto-catches up.
- **Follow by layer** (martingale, off by default): tick "Follow by layer" in the strategy editor and set the starting layer (default layer 3); layers count per symbol and direction, earlier layers are not followed, and copying starts from the layer you set.
- Automatic updates without losing configuration.
- Symbol mapping for brokers that use different names, such as `GOLD` ⇄ `XAUUSD` or `XAUUSD` ⇄ `XAUUSD.m`.
- Strategy market for subscribing to third-party strategies or publishing your own after review. Providers set daily/monthly/free pricing and receive 70% of subscription income; the platform receives 30%.

## Mobile management

Open https://ea.2xinhui.com/copy-h5/ and sign in with your **software account** (not a trading account).

You can view balance, equity, and positions; turn copying on/off; and add a custom signal with its read-only password. The Windows client reports status to the server every 10 seconds, and the phone works through that server relay. It does not connect directly to your VPS, so no public IP or open port is required. If the client is offline, the phone shows the last reported data with its time. Commands normally take effect within tens of seconds and expire after 24 hours if the client never collects them.

For safety, the phone cannot add follower accounts or accept a follower main/trading password. Never enter a trading password on the phone.

## Risk controls

### Equity-risk stop

Each follower can have an equity-risk percentage:

`trigger equity = balance × risk %`

When equity falls to that line, positions are closed and copying stops. A higher percentage triggers earlier and is more conservative.

- Set **80%**: equity falling to 80% of balance triggers, i.e. about a 20% loss.
- Set **70%**: about a 30% loss triggers.
- Set **30%**: about a **70% loss** must occur before it triggers. This is very aggressive; do not copy it as a default.

New users should start conservatively, for example 80%, and test on demo first. Gaps and slippage can make the actual loss slightly larger than the formula.

### Floating-loss copying

Off by default. If enabled, the follower copies the whole basket only after the master's basket floating loss stays at or above your threshold (default $160, adjustable) for at least 1.5 seconds. It resets after the master basket fully closes. Test the trigger and reset on demo before live use.

### Turning copying off

| State | New trades | Close sync | Existing positions |
|---|---|---|---|
| Copying on | Copied | Synchronized | Follow normally |
| Turned off | Not copied | Close sync only | Left untouched |
| Fully stopped/disconnected | Not copied | No longer synchronized | Detached; manage them yourself |

Turning copying off does not close existing positions.

## Where to find the investor (read-only) password

1. **In MT4/MT5:** sign in with the main password, then open **Tools → Options → Server → Change**, choose the investor-password change option, set a new investor password, and save it.
2. **Account-opening email:** brokers often send both main and investor passwords.
3. **Broker client area:** view or reset the investor password in the trading-account details.
4. **Broker support:** ask support to reset the investor password.

Use only the investor password for a master. Never send your main password to anyone.

## Getting started

1. Download and extract the client on your Windows computer/VPS. Keep it online 24/7.
2. Register a software account and sign in. The free plan works immediately; no top-up is required first.
3. Add up to 2 custom masters using investor/read-only passwords.
4. Add up to 2 followers using their main passwords **only on your own computer/VPS**.
5. Choose the lot mode and equity-risk stop for each follower. Start conservatively.
6. Test connection, opening, closing, turning copying off, and manual catch-up preview on demo or with minimum lots.
7. Only then consider live accounts and larger lots.
8. If you exceed the free allowance or want built-in signals, buy X-coins and activate the relevant plan.

## Symbol mapping and contract size

Different brokers may name the same instrument differently. Map the master symbol to the exact symbol shown in the follower account, including suffixes such as `.m`, `.pro`, or `.raw`. A missing or wrong suffix can prevent trades from opening.

Also check contract size. For example, one gold lot may represent 100 ounces at one broker and 10 ounces at another; the same lot size then creates a 10× profit/loss difference. Verify one demo or minimum-size trade before scaling up.

## Security

- Follower main passwords and locally added read-only passwords stay on the computer/VPS running the client, protected with Windows encryption. They are not uploaded to our server.
- The only exception is a read-only password entered on the phone when adding a custom signal: it is sent over HTTPS, stored encrypted on the server temporarily, delivered to your authenticated client, then deleted from the server. It ends up stored only locally.
- Do not share your software account. Anyone signed in on mobile can turn copying on/off and add signals.
- Do not copy the same follower with two copy systems at the same time. Switch systems only after positions reach zero to avoid duplicate trades.

## FAQ

**It cannot connect. What should I check?**  
Check the broker server, MT4 vs MT5 selection, account number, and password type: investor password for masters, main password for followers. Confirm the computer/VPS is online. Broker maintenance and weekends can also prevent connection or trading. If your broker is not among the 444 built-in servers, enter its server address/port manually or contact us.

**The master opened a trade but my follower did not. Why?**  
Check that the client stayed online, copying is enabled, and the trade opened after copying started. Then check symbol mapping, minimum lot size, margin/balance, floating-loss-copying threshold, and X-coin balance.

**The lot size looks wrong.**  
Check the lot mode and multiplier, then compare contract sizes and each broker's minimum lot/step. Test one demo trade first.

**I missed trades while offline. Can they be copied later?**  
Use manual catch-up for one or all accounts. Preview the list and confirm before execution. Missed trades are never copied automatically.

**How do I move to another computer?**  
Copy the whole program folder and preserve `servers.ini` and `client.json`. Stop the old client before enabling the new one so the same follower is not copied twice. Switching at zero positions is safest.

**Does the 350 plan include Basic? Are weekends charged? What if my balance runs out?**  
Yes, 350 includes Basic. Daily built-in billing does not charge weekends/non-trading days. Insufficient balance pauses new trades without debt, while close sync continues.

## Strategy-market notes

Subscribing alone does not start copying. After subscribing, select the strategy in the strategy editor, bind follower accounts, and enable copying.

Before subscribing, review the provider's history, maximum drawdown, and running days. Cancelling does not refund the current charged period; it stops future renewal. Past performance does not guarantee future results. Be wary of any strategy claiming guaranteed or risk-free returns. Providers should also confirm that charging for signals is permitted in their jurisdiction.

## Links and contact

- Shop: https://shop.2xinhui.com
- Product page: https://shop.2xinhui.com/products/xinhui-api-xcoin-card
- Mobile management: https://ea.2xinhui.com/copy-h5/
- Signal site: https://ea.2xinhui.com
- Chinese tutorial: https://2xinhui.com/article/xinhui-api-copy-tutorial/
- Video: https://www.bilibili.com/video/BV1h72EziEcb/
- Forum: https://bbs.2xinhui.com
- Telegram: https://t.me/xinhui8888

## Risk warning

This software is a copy-trading tool. It does not promise profits, manage money for you, or guarantee that any signal or strategy will perform as it did in the past. Trading involves substantial risk; only use funds you can afford to lose. Test thoroughly on a demo account first, keep lot sizes and equity-risk settings conservative, and keep the client online 24/7 while live positions depend on it.
