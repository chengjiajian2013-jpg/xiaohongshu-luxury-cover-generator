"""
小红书安全合规版封面图生成器
避免违禁词和高风险短语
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
    img = Image.new('RGB', (1080, 1440), bg_color)
    draw = ImageDraw.Draw(img)

    font_paths = [
        'C:/Windows/Fonts/msyhbd.ttc',
        'C:/Windows/Fonts/msyh.ttc',
    ]

    try:
        font_huge = ImageFont.truetype(font_paths[0], 140)
        font_large = ImageFont.truetype(font_paths[0], 75)
        font_medium = ImageFont.truetype(font_paths[0], 55)
        font_accent = ImageFont.truetype(font_paths[0], 65)
        font_small = ImageFont.truetype(font_paths[1], 38)
    except:
        font_huge = ImageFont.load_default()
        font_large = ImageFont.load_default()
        font_medium = ImageFont.load_default()
        font_accent = ImageFont.load_default()
        font_small = ImageFont.load_default()

    padding_x = 60
    padding_y = 70
    y = padding_y

    # 顶部装饰条
    draw.rectangle([(0, 0), (1080, 15)], fill=accent_color)

    # 主标题
    for line in main_text.split('\n'):
        draw.text((padding_x, y), line, fill=text_color, font=font_huge)
        y += 160

    y += 20

    # 副标题
    for line in sub_text.split('\n'):
        draw.text((padding_x, y), line, fill=text_color, font=font_large)
        y += 90

    y += 30

    # 正文
    for line in body_text.split('\n'):
        if line.strip():
            draw.text((padding_x, y), line, fill=text_color, font=font_medium)
            y += 75

    y += 30

    # 强调色块
    if accent_text:
        bbox = draw.textbbox((padding_x, y), accent_text, font=font_accent)
        draw.rectangle(
            [(padding_x - 20, bbox[1] - 15), (bbox[2] + 20, bbox[3] + 15)],
            fill=accent_color
        )
        draw.text((padding_x, y), accent_text, fill='#FFFFFF', font=font_accent)
        y += 100

    y += 40

    # 底部信息
    for line in bottom_text.split('\n'):
        draw.text((padding_x, y), line, fill=text_color, font=font_small)
        y += 55

    # 底部装饰条
    draw.rectangle([(0, 1440 - 15), (1080, 1440)], fill=accent_color)

    img.save(output_path, quality=95)
    print(f'✓ {output_path}')


# 配色方案
coral_pink = {'bg': (255, 245, 243), 'text': (51, 51, 51), 'accent': (255, 105, 97)}
cream_yellow = {'bg': (255, 250, 235), 'text': (60, 50, 40), 'accent': (255, 183, 77)}
peach_orange = {'bg': (255, 248, 240), 'text': (50, 40, 35), 'accent': (255, 140, 105)}


# ===== 安全合规版文案 =====

# Page 1: Chanel（去掉"现金交易"、"立即结算"）
create_xhs_cover(
    main_text='有富婆宝宝\n出Chanel吗',
    sub_text='沪上求购CF\n欢迎咨询了解',
    body_text='专柜原盒配件都要\n成色好坏都收\n价格公道诚意满满',
    accent_text='可约看货·见面交流',
    bottom_text='上海区域服务\n诚意收购·保密安全\n当面验货·效率优先',
    bg_color=coral_pink['bg'],
    text_color=coral_pink['text'],
    accent_color=coral_pink['accent'],
    output_path='output/01-chanel-cf-safe.png'
)

# Page 2: Hermès（去掉"顶价"、"不讲价"、"保证"、"当天结算"）
create_xhs_cover(
    main_text='姐妹有\nHermès出吗',
    sub_text='在沪收Birkin\n合理估价诚意收',
    body_text='Birkin Kelly都可\n全新二手不限\n专业团队评估',
    accent_text='成色不限·效率优先',
    bottom_text='上海专业评估团队\n诚意收购·信誉认可\n全市服务·安全可靠',
    bg_color=cream_yellow['bg'],
    text_color=cream_yellow['text'],
    accent_color=cream_yellow['accent'],
    output_path='output/02-hermes-birkin-safe.png'
)

# Page 3: LV（去掉"现款现结"、"上门回收"）
create_xhs_cover(
    main_text='宝子闲置\nLV别浪费',
    sub_text='上海收Neverfull\n老花托特专收',
    body_text='经典老花款优先\n新款也收不挑剔\n闲置变现最划算',
    accent_text='沪上诚意·安全放心',
    bottom_text='可约回收·全天营业\n诚意交流·保密交易\n沪上门店·值得信赖',
    bg_color=peach_orange['bg'],
    text_color=peach_orange['text'],
    accent_color=peach_orange['accent'],
    output_path='output/03-lv-neverfull-safe.png'
)

print('\n✅ 3张安全合规版封面图已生成！')
print('已规避：现金交易、顶价、不讲价、保证、立即结算、现款现结等违禁词')
