# 推送

密钥一律走环境变量，不要写进代码或仓库。

## Telegram（图 + 文）
```bash
export TELEGRAM_BOT_TOKEN=...   # @BotFather 创建
export TELEGRAM_CHAT_ID=...
curl -s "https://api.telegram.org/bot$TELEGRAM_BOT_TOKEN/sendPhoto" -F chat_id=$TELEGRAM_CHAT_ID -F photo=@out.png
curl -s "https://api.telegram.org/bot$TELEGRAM_BOT_TOKEN/sendMessage" -d chat_id=$TELEGRAM_CHAT_ID -d parse_mode=HTML --data-urlencode text@brief.txt
```

## 企业微信（只图，群机器人/消息推送 webhook）
```bash
export WECOM_WEBHOOK_KEY=...
python3 - <<'PY'
import base64, hashlib, json, os, urllib.request
data = open("out.png","rb").read()
body = {"msgtype":"image","image":{"base64":base64.b64encode(data).decode(),"md5":hashlib.md5(data).hexdigest()}}
req = urllib.request.Request(f"https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key={os.environ['WECOM_WEBHOOK_KEY']}",
    data=json.dumps(body).encode(), headers={"Content-Type":"application/json"})
print(urllib.request.urlopen(req).read())
PY
```

## 调度
每日 12:00、每周一 12:00 加发周报、每月 1 号 12:00 月报（1 号是周一则月报替代周报）。用 cron / GitHub Actions / 任意 agent 定时任务均可；先发图后发文。
