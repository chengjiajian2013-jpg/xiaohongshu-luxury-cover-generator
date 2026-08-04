"""
小红书风格封面图生成器 v2
优化：减少底部空白 + 修复emoji显示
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
    body_text,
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
        font_large = ImageFont.truetype(font_paths[0], 75)    # 次标题
        font_medium = ImageFont.truetype(font_paths[0], 55)   # 正文
        font_accent = ImageFont.truetype(font_paths[0], 65)   # 强调
        font_small = ImageFont.truetype(font_paths[1], 38)    # 小字
    except:
        font_huge = ImageFont.load_default()
        font_large = ImageFont.load_default()
        font_medium = ImageFont.load_default()
        font_accent = ImageFont.load_default()
        font_small = ImageFont.load_default()

    # 紧凑内边距
    padding_x = 60
    padding_y = 70

    y = padding_y

    # 1. 顶部装饰条
    draw.rectangle([(0, 0), (1080, 15)], fill=accent_color)

    # 2. 主标题（超大字）
    for line in main_text.split('\n'):
        draw.text((padding_x, y), line, fill=text_color, font=font_huge)
        y += 160

    y += 20

    # 3. 副标题（不用emoji，用文字符号）
    for line in sub_text.split('\n'):
        draw.text((padding_x, y), line, fill=text_color, font=font_large)
        y += 90

    y += 30

    # 4. 正文补充（增加内容密度）
    for line in body_text.split('\n'):
        if line.strip():
            draw.text((padding_x, y), line, fill=text_color, font=font_medium)
            y += 75

    y += 30

    # 5. 强调文案（彩色高亮色块）
    if accent_text:
        bbox = draw.textbbox((padding_x, y), accent_text, font=font_accent)
        draw.rectangle(
            [(padding_x - 20, bbox[1] - 15), (bbox[2] + 20, bbox[3] + 15)],
            fill=accent_color
        )
        draw.text((padding_x, y), accent_text, fill='#FFFFFF', font=font_accent)
        y += 100

    y += 40

    # 6. 底部信息（上移，减少空白）
    for line in bottom_text.split('\n'):
        draw.text((padding_x, y), line, fill=text_color, font=font_small)
        y += 55

    # 7. 底部装饰条
    draw.rectangle([(0, 1440 - 15), (1080, 1440)], fill=accent_color)

    # 保存
    img.save(output_path, quality=95)
    print(f'✓ {output_path}')


# ===== 小红书风格配色 =====
coral_pink = {
    'bg': (255, 245, 243),
    'text': (51, 51, 51),
    'accent': (255, 105, 97)
}

cream_yellow = {
    'bg': (255, 250, 235),
    'text': (60, 50, 40),
    'accent': (255, 183, 77)
}

peach_orange = {
    'bg': (255, 248, 240),
    'text': (50, 40, 35),
    'accent': (255, 140, 105)
}


# ===== Page 1: Chanel =====
create_xhs_cover(
    main_text='有富婆宝宝\n出Chanel吗',
    sub_text='沪上求购CF\n全套都收不挑',
    body_text='专柜原盒配件都要\n成色好坏都收\n价格公道诚意满满',
    accent_text='上门看货·现金交易',
    bottom_text='上海全市上门\n诚意收购·保密安全\n当面验货·立即结算',
    bg_color=coral_pink['bg'],
    text_color=coral_pink['text'],
    accent_color=coral_pink['accent'],
    output_path='output/01-chanel-cf.png'
)

# ===== Page 2: Hermès =====
create_xhs_cover(
    main_text='姐妹有\nHermès出吗',
    sub_text='在沪收Birkin\n顶价不讲价',
    body_text='Birkin Kelly都要\n全新二手不限\n专业团队当天估价',
    accent_text='成色不限·当天结算',
    bottom_text='上海专业评估团队\n高价回收·信誉保证\n全市上门·安全可靠',
    bg_color=cream_yellow['bg'],
    text_color=cream_yellow['text'],
    accent_color=cream_yellow['accent'],
    output_path='output/02-hermes-birkin.png'
)

# ===== Page 3: LV =====
create_xhs_cover(
    main_text='宝子闲置\nLV别浪费',
    sub_text='上海收Neverfull\n老花托特专收',
    body_text='经典老花款优先\n新款也收不挑剔\n闲置变现最划算',
    accent_text='沪上高价·安全放心',
    bottom_text='上门回收·全天营业\n现款现结·保密交易\n沪上门店·值得信赖',
    bg_color=peach_orange['bg'],
    text_color=peach_orange['text'],
    accent_color=peach_orange['accent'],
    output_path='output/03-lv-neverfull.png'
)

print('\n✅ 3张小红书风格封面图已生成！')
print('优化：内容铺满 + emoji改为文字符号')
