# XINHUI API 跟单软件

MT4 / MT5 API 跟单软件，运行在自己的电脑/VPS 上，约 1 秒跟单，一台 VPS 可挂 50-100 个账户。

[思维导图](docs/mindmap.md)（高清 PNG 由 `assets/make_mindmap.py` 生成，数据在 `assets/mindmap_data.json`）

## 免费使用

- **自定义 2 个喊单 + 2 个跟单，永久免费**，注册即可用
- 内置 2 个喊单信号默认可见，要跟随按天付费（15 X币/账号/交易日），或开通 350 X币/月带信号档
- 超出免费账号数：basic 基础档 30 X币/月，不限账号数
- 带信号档：350 X币/月，内置双信号 + 不限跟单账号

> 1 X币 = 1 元，永久有效。X币卡在商城购买：https://shop.910520.xyz

## 主要功能

- MT4 / MT5 互跟，喊单与跟单账号自由组合
- 手数模式：净值缩放 / 同等手数（带倍数）/ 固定手数
- 风控：净值风险、最大手数、浮亏跟单（默认关）
- 手动一键补单：单独/全部账户，先预览再补，绝不自动补单
- 关闭跟单不动已有持仓，重连继续跟随
- 策略市场：订阅他人策略，70/30 分成
- **手机端管理**：https://ea.2xinhui.com/copy-h5/ 用软件账号登录，看余额/净值/持仓，开关跟单，添加自定义信号。客户端每 10 秒上报状态到服务端，手机经服务端中转，不直连你的 VPS，不用开端口、不用公网 IP
- 自动升级，配置不丢失

## 下载与教程

- 当前版本 **v0.4.23**，双下载通道，选能打开的那个，两个通道是同一个软件：
  - 国内网盘直链（v0.4.23）：https://pan.2xinhui.com/d/Koofr/XINHUI%20API%E8%B7%9F%E5%8D%95/xinhui-copy-client-v0.4.23-win-x64-standalone.zip （解压后运行 XinhuiCopyClient.exe；已装旧版的启动后会自动提示升级）
  - 国外 GitHub 入口：https://github.com/mo521982/t4-mt5-copy-trading/tree/main/promo （本 promo 页即国外入口；zip 二进制未放 GitHub 仓库，国外用户从本页点上面的网盘直链下载同一个 v0.4.23 zip）
- 使用教程：https://2xinhui.com/article/xinhui-api-copy-tutorial/
- 讨论论坛：https://bbs.2xinhui.com

## 上手流程

1. 下载客户端（GitHub / 国内网盘双通道），解压到自己的电脑/VPS
2. 注册软件账号并登录
3. 免费添加 2 个自定义喊单 + 2 个跟单账号，开始跟单
4. 超出免费额度时，在商城买 X币卡充值开通

## 文档与素材

- [营销策略](docs/marketing-strategy.md)
- [视频脚本](video/script.md)
- [思维导图](docs/mindmap.md)
- 视频成片：竖屏 1080×1920 / 横屏 1920×1080，各约 56 秒带字幕（成片文件随发布包分发，脚本见上）

## 联系

- 商城：https://shop.910520.xyz
- EA 信号站：https://ea.2xinhui.com
- 讨论论坛：https://bbs.2xinhui.com
- 使用教程：https://2xinhui.com/article/xinhui-api-copy-tutorial/
- Telegram：https://t.me/xinhui8888

## 风险提示

本软件是跟单工具，不承诺任何收益。交易有风险，只投入你能承受损失的资金，建议先用模拟账户测试。
