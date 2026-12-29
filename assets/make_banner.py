#!/usr/bin/env python3
"""生成中英文仓库横幅和社交分享图，复用首页的真实论文数据图。"""
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
SITE = HERE.parent / "site"


def banner(en):
    """绘制论文节选、分布图与复算结果，返回独立的 SVG 文本。

    Args:
        en: 是否使用英文标题和说明。
    """
    page = (SITE / ("en/index.html" if en else "index.html")).read_text(encoding="utf-8")
    # 直接复用网页曲线，确保真实案例与分享图使用相同的数据。
    plot = re.search(r'<svg class="plot".*?>(.*?)</svg>', page, re.S)[1]
    icon = (SITE / "img/icon.svg").read_text().split('>', 1)[1].split('</svg>')[0]
    name = "Paper Flaw Finder" if en else "论文查漏"
    title = "Find the flaws" if en else "一个 Skill，"
    title2 = "in your paper." if en else "找出论文里的漏洞"
    detail = "Statistics, figures, source data and references" if en else "统计结果、图片、原始数据和参考文献"
    journal = "PNAS · 2012" if en else "Nature · 2025"
    finding = "13,488 customers" if en else "图 4c 与扩展数据图 6m"
    result = "Maximum mileage" if en else "逐行复核"
    value = "49,997 miles" if en else "35 对数，全部相差 5"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 480" role="img" aria-label="{name} · {title} {title2}">
<rect width="1200" height="480" rx="12" fill="#fafaf5"/>
<defs><pattern id="dots" width="17" height="17" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.2" fill="#ccd8cf"/></pattern></defs>
<rect x="674" y="34" width="495" height="408" fill="url(#dots)"/>
<g font-family="PingFang SC,Microsoft YaHei,Arial,sans-serif" fill="#142e29">
<g transform="translate(68 62) scale(.66)">{icon}</g>
<text x="126" y="93" font-size="28" font-weight="600">{name}</text>
<g font-family="Songti SC,Noto Serif CJK SC,Georgia,serif" font-weight="bold" font-size="68">
<text x="65" y="206">{title}</text>
<path d="M{218 if en else 471} 302 Q{359 if en else 539} 289 {493 if en else 612} 298" stroke-width="10" fill="none" stroke="#f5db8c" stroke-linecap="round"/>
<text x="65" y="290" fill="#0f5949">{title2}</text>
</g>
<text x="69" y="363" font-size="24" fill="#52635e">{detail}</text>
<text x="69" y="418" font-size="19" fill="#52635e">Get Run  ·  MIT</text>
<g transform="translate(725 73) rotate(-4)">
<rect width="370" height="326" rx="5" fill="#eef0e7" stroke="#d8ddd4" transform="translate(53 -23) rotate(8)"/>
<rect width="370" height="326" rx="5" fill="#fff" stroke="#cbd6d0"/>
<text x="27" y="36" font-size="14" letter-spacing="2" fill="#52635e">{journal}</text>
<path d="M27 49H343" stroke="#cbd6d0"/>
<path d="M32 91H300" stroke="#fce69d" stroke-width="20"/>
<text x="32" y="100" font-size="25">{finding}</text>
<g transform="translate(20 125)" font-family="Georgia,serif">{plot}</g>
</g>
<g transform="translate(801 332) rotate(2.5)">
<rect width="335" height="104" rx="4" fill="#fff2bf" stroke="#ecdfab"/>
<text x="25" y="37" font-size="18" fill="#645629">{result}</text>
<text x="25" y="79" font-weight="bold" font-size="27">{value}</text>
</g></g></svg>
'''


if __name__ == "__main__":
    for suffix in ("", ".en"):
        art = banner(bool(suffix))
        (HERE / f"banner{suffix}.svg").write_text(art, encoding="utf-8")
        # 分享图使用 1200 × 630 的完整画布，仓库横幅保留较紧凑的比例。
        inner = art.replace("<svg ", '<svg y="75" width="1200" height="480" ', 1)
        page = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#fafaf5"/>{inner}</svg>'
        subprocess.run(["rsvg-convert", "-w", "1200", "-h", "630", "-o", str(SITE / "img" / f"og{suffix}.png")], input=page.encode(), check=True)
