"""
小红书风格封面图生成器
特点：大字报、暖色调、铺满画面、亲切文案
"""
from PIL import Image, ImageDraw, ImageFont
import os
import sys
import io

# Windows UTF-8输出
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 创建输出目录
os.makedirs('output', exist_ok=True)

def create_xhs_cover(
    main_text,
    sub_text,
    accent_text,
    bottom_text,
    bg_color,
    text_color,
    accent_color,
    output_path
):
    """生成小红书大字报风格封面"""
    # 创建画布 1080x1440
    img = Image.new('RGB', (1080, 1440), bg_color)
    draw = ImageDraw.Draw(img)

    # 字体路径
    font_paths = [
        'C:/Windows/Fonts/msyhbd.ttc',  # 微软雅黑 Bold
        'C:/Windows/Fonts/msyh.ttc',    # 微软雅黑
    ]

    # 加载字体 - 小红书风格：超大标题
    try:
        font_huge = ImageFont.truetype(font_paths[0], 140)    # 主标题巨大
        font_large = ImageFont.truetype(font_paths[0], 90)    # 次标题大
        font_medium = ImageFont.truetype(font_paths[0], 60)   # 正文
        font_small = ImageFont.truetype(font_paths[1], 40)    # 小字
    except:
        font_huge = ImageFont.load_default()
        font_large = ImageFont.load_default()
        font_medium = ImageFont.load_default()
        font_small = ImageFont.load_default()

    # 小红书风格：紧凑内边距，内容铺满
    padding_x = 60
    padding_y = 80

    y = padding_y

    # 1. 顶部装饰条（小红书常见）
    draw.rectangle([(0, 0), (1080, 15)], fill=accent_color)

    # 2. 主标题（超大字，多行拆分）
    for line in main_text.split('\n'):
        draw.text((padding_x, y), line, fill=text_color, font=font_huge)
        y += 160

    y += 30

    # 3. 副标题（带emoji，醒目）
    for line in sub_text.split('\n'):
        draw.text((padding_x, y), line, fill=text_color, font=font_large)
        y += 110

    y += 40

    # 4. 强调文案（彩色高亮）
    if accent_text:
        # 背景色块（小红书常见设计）
        bbox = draw.textbbox((padding_x, y), accent_text, font=font_medium)
        draw.rectangle(
            [(padding_x - 20, bbox[1] - 15), (bbox[2] + 20, bbox[3] + 15)],
            fill=accent_color
        )
        draw.text((padding_x, y), accent_text, fill='#FFFFFF', font=font_medium)
        y += 100

    # 5. 底部信息（贴底）
    bottom_y = 1440 - padding_y - 50
    draw.text((padding_x, bottom_y), bottom_text, fill=text_color, font=font_small)

    # 6. 底部装饰条
    draw.rectangle([(0, 1440 - 15), (1080, 1440)], fill=accent_color)

    # 保存
    img.save(output_path, quality=95)
    print(f'✓ {output_path}')


# ===== 小红书风格配色 =====
# 暖色系1：珊瑚粉
coral_pink = {
    'bg': (255, 245, 243),      # 暖白偏粉
    'text': (51, 51, 51),       # 深灰黑
    'accent': (255, 105, 97)    # 珊瑚红
}

# 暖色系2：奶油黄
cream_yellow = {
    'bg': (255, 250, 235),      # 奶油色
    'text': (60, 50, 40),       # 深棕
    'accent': (255, 183, 77)    # 暖黄
}

# 暖色系3：蜜桃橙
peach_orange = {
    'bg': (255, 248, 240),      # 浅桃色
    'text': (50, 40, 35),       # 深棕
    'accent': (255, 140, 105)   # 蜜桃橙
}


# ===== Page 1: 有富婆宝宝出Chanel吗 =====
create_xhs_cover(
    main_text='有富婆宝宝\n出Chanel吗',
    sub_text='沪上求购CF💰\n全套都收不挑',
    accent_text='上门看货 · 现金交易',
    bottom_text='上海全市 · 诚意收购 · 保密安全',
    bg_color=coral_pink['bg'],
    text_color=coral_pink['text'],
    accent_color=coral_pink['accent'],
    output_path='output/01-chanel-cf.png'
)

# ===== Page 2: 姐妹有Hermès出吗 =====
create_xhs_cover(
    main_text='姐妹有\nHermès出吗',
    sub_text='在沪收Birkin✨\n顶价不讲价',
    accent_text='成色不限 · 当天结算',
    bottom_text='上海专业团队 · 高价回收 · 信誉保证',
    bg_color=cream_yellow['bg'],
    text_color=cream_yellow['text'],
    accent_color=cream_yellow['accent'],
    output_path='output/02-hermes-birkin.png'
)

# ===== Page 3: 宝子闲置LV别浪费 =====
create_xhs_cover(
    main_text='宝子闲置\nLV别浪费',
    sub_text='上海收Neverfull🔥\n老花托特专收',
    accent_text='沪上高价 · 安全放心',
    bottom_text='上门回收 · 全天营业 · 现款现结',
    bg_color=peach_orange['bg'],
    text_color=peach_orange['text'],
    accent_color=peach_orange['accent'],
    output_path='output/03-lv-neverfull.png'
)

print('\n✅ 3张小红书风格封面图已生成！')
print('特点：大字报 + 暖色调 + 铺满画面 + 亲切文案')
