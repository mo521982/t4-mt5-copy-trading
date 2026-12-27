# MT4和MT5互相跟单：XINHUI API 跟单软件思维导图

![思维导图](../assets/mindmap.png)

高清 PNG 版：`assets/mindmap.png`（3200×2500，2026-12-27 更新，图中商城域名为 shop.2xinhui.com），由 `assets/make_mindmap.py` 生成（`python3 make_mindmap.py`，数据在 `assets/mindmap_data.json`）。注：当前 GitHub 连接器快照推送仅支持 UTF-8 文本，二进制 PNG 推送被拒（`is not UTF-8`），若仓库内暂未收录该 PNG，可按上述脚本重新生成。

```mermaid
mindmap
  root((XINHUI API跟单软件))
    免费档
      自定义2个喊单永久免费
      2个跟单永久免费
    内置信号
      2个喊单默认可见要跟才收费
      按天15 X币/跟单账号/交易日
      跟两个内置双倍扣周末不扣
      带信号档350 X币/月含不限自定义
    计费表
      免费档自定义2加2零元
      basic30 X币/月喊单跟单都不限不含内置
      1 X币等于1元永久有效
      100卡够basic3个月还剩10
      X币卡100/300/350/500
    核心功能
      MT4/MT5互跟约1秒
      一台VPS可挂50-100个账户
      手数模式 净值缩放/同等带倍数/固定
      风控 净值剩30%触发即亏70%/最大手数/浮亏跟单默认关160美元持续1.5秒
      手动补单 单独/全部预览
      关闭三状态 跟单中/已关闭只同步平仓/完全停止脱钩
      策略市场70/30分成取消当期不退
      安全 主密码本地加密不上传/手机只读暂存即删
    手机端管理
      ea.2xinhui.com/copy-h5
      看余额净值持仓
      开关跟单
      添加自定义信号
      10秒上报服务端中转不用开端口
    下载与教程
      双下载 GitHub Release v0.4.23/国内网盘
      运行XinhuiCopyClient.exe
      zip 70942617字节 SHA256校验
      教程 2xinhui.com/article/xinhui-api-copy-tutorial
      讨论论坛 bbs.2xinhui.com
    上手流程
      下载客户端
      注册账号
      免费加2加2
      开始跟单
      超额买卡充值
```

联系：shop.2xinhui.com · ea.2xinhui.com · 讨论论坛 bbs.2xinhui.com · TG t.me/xinhui8888

风险提示：本软件是跟单工具，不承诺任何收益，交易有风险，建议先用模拟账户测试。
