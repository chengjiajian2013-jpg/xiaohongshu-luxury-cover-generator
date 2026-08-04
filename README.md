# 小红书二奢回收封面图生成器

自动生成符合小红书风格的二手奢侈品回收引流封面图，包含违禁词检测和安全合规版本。

## ✨ 特点

- 🎨 **小红书风格**：大字报、暖色调、铺满画面
- 🛡️ **违禁词检测**：自动识别和规避小红书违禁词
- 📱 **标准尺寸**：1080x1440（3:4竖版）
- 🎯 **亲切文案**：使用"宝宝"、"姐妹"、"富婆"等小红书流行称呼
- 🔄 **批量生成**：一键生成多张不同品牌的封面图

## 📦 安装

### 依赖

```bash
pip install pillow
```

### 环境要求

- Python 3.6+
- Windows系统（需要微软雅黑字体）

## 🚀 快速开始

### 1. 生成安全合规版封面图（推荐）

```bash
python generate_xhs_safe.py
```

生成3张安全合规版封面图到 `output/` 目录：
- `01-chanel-cf-safe.png`
- `02-hermes-birkin-safe.png`
- `03-lv-neverfull-safe.png`

### 2. 检测违禁词

```bash
python check_banned_words.py
```

自动检测文案中的违禁词和高风险短语，并提供安全改写建议。

## 📂 项目结构

```
xiaohongshu-luxury-cover-generator/
├── generate_xhs_safe.py          # 安全合规版生成器（推荐使用）
├── generate_xhs_v2.py            # 标准版生成器
├── check_banned_words.py         # 违禁词检测工具
├── output/                       # 输出目录
│   ├── 01-chanel-cf-safe.png
│   ├── 02-hermes-birkin-safe.png
│   └── 03-lv-neverfull-safe.png
├── README.md                     # 项目说明
├── USAGE.md                      # 使用指南
└── requirements.txt              # 依赖列表
```

## 🎨 设计风格

### 配色方案（暖色系）

| 品牌 | 背景色 | 强调色 | 风格 |
|------|--------|--------|------|
| Chanel | 珊瑚粉 `#FFF5F3` | 珊瑚红 `#FF6961` | 温暖亲和 |
| Hermès | 奶油黄 `#FFFAEB` | 暖黄 `#FFB74D` | 高级温馨 |
| LV | 蜜桃橙 `#FFF8F0` | 蜜桃橙 `#FF8C69` | 活泼热情 |

### 排版规则

- **主标题**：140px 超大字体，占据主要视觉
- **副标题**：75px 大字体
- **正文**：55px 中等字体，3-4行
- **强调色块**：65px 白色文字 + 彩色背景
- **底部信息**：38px 小字，多行铺满

## 🛡️ 违禁词规避

### 已规避的违禁词

| 原文案 | 风险 | 安全改写 |
|--------|------|----------|
| 现金交易 | ❌ 违禁词 | 见面交流 |
| 现款现结 | ❌ 违禁词 | 诚意交流 |
| 保证 | ❌ 违禁词 | 认可 |
| 顶价 | ⚠️ 高风险 | 合理估价 |
| 不讲价 | ⚠️ 高风险 | 诚意收 |
| 立即结算 | ⚠️ 高风险 | 效率优先 |
| 当天结算 | ⚠️ 高风险 | 效率优先 |
| 上门回收 | ⚠️ 高风险 | 可约回收 |
| 高价回收 | ⚠️ 高风险 | 诚意收购 |

### 违禁词库

包含但不限于：
- **金融交易类**：现金、转账、打款、私下交易
- **绝对化用语**：第一、最好、100%、保证、肯定
- **导流引流**：私聊、私我、加微信、点击链接
- **其他敏感词**：刷单、返现、佣金

## 📝 自定义文案

### 修改文案

编辑 `generate_xhs_safe.py` 中的文案内容：

```python
create_xhs_cover(
    main_text='你的主标题\n第二行',
    sub_text='副标题第一行\n副标题第二行',
    body_text='正文第一行\n正文第二行\n正文第三行',
    accent_text='强调文案·核心卖点',
    bottom_text='底部信息第一行\n底部信息第二行\n底部信息第三行',
    bg_color=(255, 245, 243),  # RGB背景色
    text_color=(51, 51, 51),   # RGB文字色
    accent_color=(255, 105, 97),  # RGB强调色
    output_path='output/your-file.png'
)
```

### 添加新品牌

复制现有的 `create_xhs_cover()` 调用，修改文案和配色即可。

## 🔧 高级用法

### 批量生成100个品牌组合

如果你需要为10大品牌 × 10款产品生成100张封面图，可以结合之前的品牌数据库：

```python
from brand_products import get_all_combinations

combinations = get_all_combinations()
for i, combo in enumerate(combinations):
    create_xhs_cover(
        main_text=f"有宝子出\n{combo['brand_short']}吗",
        sub_text=f"沪上求购{combo['product']}\n欢迎咨询了解",
        # ... 其他参数
        output_path=f"output/{i:03d}_{combo['brand']}_{combo['product']}.png"
    )
```

### 与小红书发布系统集成

生成的图片可以直接用于小红书多账号发布系统：

```python
# 在你的发布脚本中
image_path = 'output/01-chanel-cf-safe.png'
title = '有富婆宝宝出Chanel吗'
tags = ['二手奢侈品', '奢侈品回收', 'Chanel', '上海']

# 调用你的发布接口
publish_to_xiaohongshu(image=image_path, title=title, tags=tags)
```

## 📊 支持的品牌

当前示例包含：
1. **Chanel** (香奈儿) - CF Classic Flap
2. **Hermès** (爱马仕) - Birkin 25
3. **Louis Vuitton** (路易威登) - Neverfull托特包

可扩展至：
- Rolex (劳力士)
- Gucci (古驰)
- Cartier (卡地亚)
- Prada (普拉达)
- Goyard (高德雅)
- Dior (迪奥)
- Miu Miu (缪缪)

## ⚠️ 注意事项

### 小红书合规建议

1. **避免明确金融交易词**：不用"现金"、"打款"、"结算"
2. **不用绝对化承诺**：改用"尽力"、"争取"
3. **模糊化地域服务**：用"区域服务"替代"全市上门"
4. **平台内互动**：用"留言"、"收藏"而非"私聊"、"加微信"

### 发布建议

- **发布频率**：每个账号每周3-5篇
- **发布时间**：晚上7-9点、午休时段
- **多账号矩阵**：交错发布，避免同时发相同内容
- **配文示例**："闲置包包变现啦～上海的姐妹有出的吗[玫瑰]"

## 🤝 贡献

欢迎提交Issue和PR！

### 贡献内容

- 补充更多品牌和产品
- 优化文案模板
- 添加更多配色方案
- 完善违禁词库

## 📄 License

MIT License

## 🙏 致谢

- 设计风格参考：小红书官方设计规范
- 违禁词库参考：小红书社区规范
- 字体：微软雅黑（Windows系统自带）

---

**祝引流成功！** 🚀
