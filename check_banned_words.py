"""
小红书违禁词检测与安全文案生成
"""
import sys
import io

# Windows UTF-8输出
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 小红书违禁词库（部分常见词）
XHS_BANNED_WORDS = {
    # 金融交易类
    '现金交易', '现金结算', '现款现结', '打款', '转账', '私下交易',
    '加微信', '加VX', '加V', 'WeChat', 'WX', 'vx',

    # 绝对化用语
    '第一', '最好', '最强', '顶级', '国家级', '世界级',
    '100%', '绝对', '一定', '保证', '肯定',

    # 医疗相关
    '治疗', '治愈', '疗效', '药', '医院',

    # 导流引流
    '私聊', '私我', '私信价格', '评论区', 'V我',
    '点击链接', '复制链接', '淘口令',

    # 二手交易敏感词
    '验货付款', '不满意退款', '担保交易',

    # 其他
    '刷单', '优惠券', '返现', '佣金'
}

# 高风险短语（可能触发限流）
XHS_HIGH_RISK_PHRASES = {
    '顶价收购', '高价回收', '现金交易', '上门回收',
    '当天结算', '立即结算', '全都收', '不讲价'
}

# 小红书安全替换词
SAFE_REPLACEMENTS = {
    '现金交易': '见面交流',
    '现金结算': '当面沟通',
    '现款现结': '诚意交流',
    '顶价': '合理价',
    '高价回收': '诚意收购',
    '全都收': '欢迎咨询',
    '不讲价': '价格合理',
    '上门': '可约',
    '当天结算': '效率优先',
    '立即结算': '快速处理',
    '私我': '留言',
    '加微信': '感兴趣可留言'
}

def check_banned_words(text):
    """检测文案中的违禁词"""
    found = []
    for word in XHS_BANNED_WORDS:
        if word in text:
            found.append(word)
    return found

def check_high_risk(text):
    """检测高风险短语"""
    found = []
    for phrase in XHS_HIGH_RISK_PHRASES:
        if phrase in text:
            found.append(phrase)
    return found

def safe_rewrite(text):
    """自动改写为安全文案"""
    for banned, safe in SAFE_REPLACEMENTS.items():
        text = text.replace(banned, safe)
    return text

def analyze_copywriting(title, subtitle, body, accent, bottom):
    """分析完整文案的风险"""
    full_text = f"{title}\n{subtitle}\n{body}\n{accent}\n{bottom}"

    print("=" * 60)
    print("小红书违禁词检测")
    print("=" * 60)

    banned = check_banned_words(full_text)
    high_risk = check_high_risk(full_text)

    if banned:
        print(f"\n❌ 发现 {len(banned)} 个违禁词：")
        for word in banned:
            print(f"   - {word}")
    else:
        print("\n✅ 未发现明确违禁词")

    if high_risk:
        print(f"\n⚠️  发现 {len(high_risk)} 个高风险短语：")
        for phrase in high_risk:
            print(f"   - {phrase}")
    else:
        print("\n✅ 未发现高风险短语")

    print("\n" + "=" * 60)
    print("安全改写建议")
    print("=" * 60)

    safe_title = safe_rewrite(title)
    safe_subtitle = safe_rewrite(subtitle)
    safe_body = safe_rewrite(body)
    safe_accent = safe_rewrite(accent)
    safe_bottom = safe_rewrite(bottom)

    print(f"\n原文 → 安全版本：")
    print(f"\n标题：{title}")
    print(f"安全：{safe_title}")
    print(f"\n副标题：{subtitle}")
    print(f"安全：{safe_subtitle}")
    print(f"\n强调：{accent}")
    print(f"安全：{safe_accent}")
    print(f"\n底部：{bottom}")
    print(f"安全：{safe_bottom}")

    return {
        'banned': banned,
        'high_risk': high_risk,
        'safe_title': safe_title,
        'safe_subtitle': safe_subtitle,
        'safe_body': safe_body,
        'safe_accent': safe_accent,
        'safe_bottom': safe_bottom
    }


# ===== 检测当前文案 =====

print("\n【Page 1 - Chanel】")
analyze_copywriting(
    title="有富婆宝宝出Chanel吗",
    subtitle="沪上求购CF\n全套都收不挑",
    body="专柜原盒配件都要\n成色好坏都收\n价格公道诚意满满",
    accent="上门看货·现金交易",
    bottom="上海全市上门\n诚意收购·保密安全\n当面验货·立即结算"
)

print("\n\n【Page 2 - Hermès】")
analyze_copywriting(
    title="姐妹有Hermès出吗",
    subtitle="在沪收Birkin\n顶价不讲价",
    body="Birkin Kelly都要\n全新二手不限\n专业团队当天估价",
    accent="成色不限·当天结算",
    bottom="上海专业评估团队\n高价回收·信誉保证\n全市上门·安全可靠"
)

print("\n\n【Page 3 - LV】")
analyze_copywriting(
    title="宝子闲置LV别浪费",
    subtitle="上海收Neverfull\n老花托特专收",
    body="经典老花款优先\n新款也收不挑剔\n闲置变现最划算",
    accent="沪上高价·安全放心",
    bottom="上门回收·全天营业\n现款现结·保密交易\n沪上门店·值得信赖"
)

print("\n" + "=" * 60)
print("建议")
print("=" * 60)
print("""
1. 避免明确的金融交易词（现金、打款、结算）
2. 用"咨询"、"了解"、"交流"替代"交易"、"结算"
3. 地域性服务改为"限定区域"或模糊化
4. 绝对化承诺改为"尽力"、"争取"
5. 引流行为改为平台内互动（留言、收藏）

推荐话术：
- "感兴趣可留言" 替代 "私我"
- "诚意交流" 替代 "现金交易"
- "合理估价" 替代 "顶价收购"
- "效率优先" 替代 "当天结算"
""")
