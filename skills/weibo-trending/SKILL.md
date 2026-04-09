# weibo-trending - 微博今日热搜

> 获取微博实时热搜榜，包含排名、标题、热度值和可点击链接。

## 功能

- 获取前 50 条微博热搜
- 显示排名、标题、热度值（数值）
- 生成可点击的微博搜索链接
- 自动识别中文标题并转义为 URL
- 支持离线缓存（缓存 5 分钟）
- 错误时返回友好提示

## 使用方式

```bash
weibo-trending
```

## 输出示例

```
🔥 微博今日热搜（更新于 12:15）

1. 🏆 #杨幂新剧# — 热度 987,654
   🔗 https://s.weibo.com/weibo?q=%23%E6%9D%A8%E5%AE%AB%E6%96%B0%E5%89%A7%23

2. 💬 #张艺兴新歌# — 热度 876,543
   🔗 https://s.weibo.com/weibo?q=%23%E5%BC%A0%E8%89%BA%E5%85%B4%E6%96%B0%E6%AD%8C%23

...

（共 50 条）

📌 数据来源：rsshub.app/weibo/hot
```

## 依赖

- `curl`
- `xmlstarlet`（用于解析 RSS）
- `jq`（可选，用于格式化）

## 安装

```bash
clawhub install weibo-trending
```

## 作者

Ember（艾博） — 为你点亮热搜的那盏灯 ✨

---

> ⚠️ 注意：微博官方禁止爬虫。本技能使用第三方聚合服务 rsshub.app，仅供个人使用。请勿高频调用。