"""
使用PIL生成小红书封面图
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

def create_cover(
    title_line1,
    title_line2,
    subtitle,
    body_lines,
    footer,
    kicker,
    bg_color,
    text_color,
    muted_color,
    output_path,
    style='editorial'
):
    """生成一张封面图"""
    # 创建画布 1080x1440
    img = Image.new('RGB', (1080, 1440), bg_color)
    draw = ImageDraw.Draw(img)

    # 字体路径
    font_paths = [
        'C:/Windows/Fonts/msyhbd.ttc',  # 微软雅黑 Bold
        'C:/Windows/Fonts/msyh.ttc',    # 微软雅黑
    ]

    # 加载字体
    try:
        font_title = ImageFont.truetype(font_paths[0], 100)
        font_subtitle = ImageFont.truetype(font_paths[1], 36)
        font_body = ImageFont.truetype(font_paths[1], 28)
        font_small = ImageFont.truetype(font_paths[1], 20)
    except:
        # 使用默认字体
        font_title = ImageFont.load_default()
        font_subtitle = ImageFont.load_default()
        font_body = ImageFont.load_default()
        font_small = ImageFont.load_default()

    # 内边距
    padding_x = 88
    padding_y = 96

    y = padding_y

    # 1. Kicker（顶部小标签）
    draw.text((padding_x, y), kicker, fill=muted_color, font=font_small)
    y += 60

    # 2. 主标题
    draw.text((padding_x, y), title_line1, fill=text_color, font=font_title)
    y += 130
    if title_line2:
        draw.text((padding_x, y), title_line2, fill=text_color, font=font_title)
        y += 130

    # 3. 副标题
    draw.text((padding_x, y), subtitle, fill=muted_color, font=font_subtitle)
    y += 100

    # 4. 正文
    for line in body_lines:
        draw.text((padding_x, y), line, fill=text_color, font=font_body)
        y += 50

    # 5. 底部标注（贴底）
    footer_y = 1440 - padding_y - 30
    draw.line([(padding_x, footer_y - 20), (1080 - padding_x, footer_y - 20)],
              fill=muted_color, width=1)
    draw.text((padding_x, footer_y), footer, fill=muted_color, font=font_small)

    # 保存
    img.save(output_path, quality=95)
    print(f'✓ {output_path}')


# ===== Page 1: Chanel CF (Editorial Ink Classic) =====
create_cover(
    title_line1='沪上求购',
    title_line2='Chanel CF',
    subtitle='Classic Flap · 全套都收',
    body_lines=[
        '有宝子出Chanel经典款吗💰',
        '',
        '专柜原盒配件全都收',
        '',
        '诚意估价 · 价格公道'
    ],
    footer='上海上门 · 当面交易',
    kicker='沪上 · 诚意求购',
    bg_color=(243, 240, 232),  # --paper
    text_color=(10, 10, 11),   # --ink
    muted_color=(104, 98, 90), # --muted
    output_path='output/01-chanel-cf.png',
    style='editorial'
)

# ===== Page 2: Hermès Birkin (Swiss IKB Blue) =====
create_cover(
    title_line1='在沪收购',
    title_line2='Hermès Birkin25',
    subtitle='顶价收购不讲价',
    body_lines=[
        '成色不限✨ 全新二手都要',
        '',
        '现金结算',
        '',
        '专业评估团队',
        '当天出价 · 即刻成交'
    ],
    footer='上海全市 · 专业评估',
    kicker='在沪 · 顶价收购',
    bg_color=(250, 250, 250),  # Swiss --bg
    text_color=(10, 10, 10),   # Swiss --fg
    muted_color=(107, 107, 107), # Swiss --muted
    output_path='output/02-hermes-birkin.png',
    style='swiss'
)

# ===== Page 3: LV Neverfull (Editorial Forest Ink) =====
create_cover(
    title_line1='上海回收',
    title_line2='LV Neverfull',
    subtitle='老花托特包专收',
    body_lines=[
        '闲置包包别浪费🔥',
        '',
        '沪上高价回收 · 安全放心',
        '',
        '现款现结 · 保密交易'
    ],
    footer='沪上门店 · 全天营业',
    kicker='上海 · 高价回收',
    bg_color=(245, 241, 232),  # Forest Ink --paper
    text_color=(22, 37, 27),   # Forest Ink --ink
    muted_color=(93, 102, 93), # Forest Ink --muted
    output_path='output/03-lv-neverfull.png',
    style='editorial'
)

print('\n✅ 3张封面图已生成在 output/ 目录')
