# -*- coding: utf-8 -*-
"""
产品数据：字段定义 + 加载 + 校验。

数据文件：_build/products.csv（UTF-8，带 BOM 也可）
一个料号一行。字段说明见 FIELDS，也会导出成 Excel 模板的「填写说明」页。

设计原则：
  1. 只有能落到页面上的字段才设。每一个字段要么出现在页面上，要么进结构化数据。
  2. 必填 5 项就能生成一个不是空壳的页面；推荐 7 项决定这页有没有排名价值。
  3. 缺数据不编：字段空着，页面上就不出现那一行，而不是填 "N/A"。
"""

import os
import re
import sys
import csv

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalog_data import BRANDS, CATEGORIES

# ----------------------------------------------------------------------------
# 字段定义
#   key    : CSV 列名
#   label  : Excel 里显示的中文名
#   tier   : required / recommended / optional
#   note   : 填写要求
#   ex     : 示例（写进 Excel 的示例行）
# ----------------------------------------------------------------------------
FIELDS = [
    # ---- 必填 ----
    dict(key="mpn", label="型号 MPN", tier="required",
         note="完整型号，含封装/温度/包装后缀。这是页面的主键，大小写不敏感但会保留原样显示。",
         ex="STM32F103C8T6"),
    dict(key="brand", label="品牌", tier="required",
         note="填品牌 slug（如 st / murata）或品牌全名，两种都能识别。不确定就查「品牌对照」页。",
         ex="st"),
    dict(key="category", label="所属分类", tier="required",
         note="填 281 个分类里的 slug（如 embedded-processors-controllers）。一个料号只挂一个主分类，避免重复内容。",
         ex="embedded-processors-controllers"),
    dict(key="title", label="英文品名", tier="required",
         note="一句话说清这颗料是什么，不要重复型号。会成为页面副标题和 title 标签的一部分。40–90 字符最佳。",
         ex="32-bit ARM Cortex-M3 MCU, 72 MHz, 64 KB flash, LQFP-48"),
    dict(key="summary", label="简述", tier="required",
         note="3–5 句，120–260 字符。写清用途、关键特性、以及采购时要注意的一点。不要复制原厂简介。",
         ex="Entry-level STM32 with 64 KB flash and 20 KB SRAM in LQFP-48, running at up to 72 MHz from 2.0–3.6 V. "
             "The C8T6 suffix is the 48-pin 64 KB variant, the one most often used on low-cost control boards. "
             "Watch the flash size when cross-referencing: C6T6 and C8T6 share a package but not a memory map."),

    # ---- 推荐 ----
    dict(key="package", label="封装", tier="recommended",
         note="标准封装写法：LQFP-48 / 0603 / SOT-23-5 / DIP-8 / 0805。",
         ex="LQFP-48"),
    dict(key="key_specs", label="关键参数", tier="recommended",
         note="格式：参数名=值;参数名=值（最多 10 组，用分号隔开）。写客户选型时真正会比对的项，不写营销词。",
         ex="Core=ARM Cortex-M3;Max clock=72 MHz;Flash=64 KB;SRAM=20 KB;ADC=2×12-bit, 10 channels;"
             "Interfaces=2×I2C, 3×USART, 2×SPI, CAN, USB 2.0 FS"),
    dict(key="lifecycle", label="生命周期", tier="recommended",
         note="只能填：Active / NRND / EOL / Obsolete。这四个词在分销里含义不同，客户会拿它判断风险。",
         ex="Active"),
    dict(key="stock_status", label="供货状态", tier="recommended",
         note="只能填：In stock / Sourced to order / On allocation。决定客户是当天下单还是先谈交期。",
         ex="In stock"),
    dict(key="lead_time", label="交期", tier="recommended",
         note="如 2–3 days / 4 weeks / 12 weeks。库存货写实际出货时间，订货写原厂交期。",
         ex="2–3 days"),
    dict(key="applications", label="典型应用", tier="recommended",
         note="3–6 个，分号隔开。写具体产品类别（motor drives / smart meters），不写行业大词。",
         ex="Motor drives;Smart meters;Battery management;Industrial gateways"),
    dict(key="datasheet", label="数据手册链接", tier="recommended",
         note="原厂 PDF 的完整 URL。客户八成会点，缺了这页可信度掉一半。",
         ex="https://www.st.com/resource/en/datasheet/stm32f103c8.pdf"),

    # ---- 可选 ----
    dict(key="brand_display", label="品牌显示名", tier="optional",
         note="留空则用品牌库里的全名。品牌库里有 'STMicroelectronics, Inc.' 这种带后缀的写法，页面上建议填简称。",
         ex="STMicroelectronics"),
    dict(key="mounting", label="安装方式", tier="optional",
         note="SMD / Through-hole / Panel / Connector。",
         ex="SMD"),
    dict(key="pin_count", label="引脚数", tier="optional",
         note="纯数字。连接器和 IC 用得上，被动件留空。",
         ex="48"),
    dict(key="temp_min", label="工作温度下限", tier="optional",
         note="摄氏度，纯数字，含负号。",
         ex="-40"),
    dict(key="temp_max", label="工作温度上限", tier="optional",
         note="摄氏度，纯数字。",
         ex="85"),
    dict(key="voltage_min", label="电压下限", tier="optional",
         note="单位 V，纯数字，可带小数。",
         ex="2.0"),
    dict(key="voltage_max", label="电压上限", tier="optional",
         note="单位 V，纯数字。",
         ex="3.6"),
    dict(key="description", label="详细描述", tier="optional",
         note="2–4 段，用 || 分隔。写选型差异、常见坑、替代逻辑。留空则页面不显示这一段。",
         ex="The C8T6 is the 48-pin, 64 KB part, which is why it appears on so many low-cost controller "
             "boards: it is the smallest package that still exposes the full CAN and USB peripheral set.||"
             "Two things trip people up when substituting. First, the flash and SRAM figures are not "
             "interchangeable across the C6/C8/CB variants even though the pinout is identical, so firmware "
             "built for 64 KB may not link on a 32 KB part. Second, the temperature suffix matters: the "
             "plain C8T6 is −40 to 85 °C, while the C8T6TR is the same die in tape-and-reel packing."),
    dict(key="alternates", label="同厂替代型号", tier="optional",
         note="同品牌可替代型号，分号隔开。页面上会列出来，客户少问一轮。",
         ex="STM32F103CBT6;STM32F103C8T6TR"),
    dict(key="cross_ref", label="跨品牌对照", tier="optional",
         note="其他品牌的等效型号，分号隔开。没有真正等效的别硬写，写错比不写更伤。",
         ex="GD32F103C8T6;APM32F103C8T6"),
    dict(key="moq", label="最小起订量", tier="optional",
         note="纯数字或带单位（如 1 reel / 100 pcs）。",
         ex="1"),
    dict(key="notes", label="采购提示", tier="optional",
         note="1–3 句实战提醒（假货特征、常见封装混料、批次差异）。这是最能体现专业度的一栏。",
         ex="This part is heavily counterfeited in the open market — buy on traceable channel and check "
             "the date code against the reel label before committing to a production run."),
    dict(key="image", label="图片路径", tier="optional",
         note="相对站点根目录的路径，如 assets/img/product/xxx.jpg。没有就留空，页面会自动省略图片位。",
         ex=""),
    dict(key="meta_title", label="SEO 标题", tier="optional",
         note="留空自动生成（型号 + 品名 + 品牌 + OPOYON）。要手写就控制在 60 字符内。",
         ex=""),
    dict(key="meta_desc", label="SEO 描述", tier="optional",
         note="留空自动取简述。手写控制在 155 字符内。",
         ex=""),
    dict(key="slug", label="URL 名", tier="optional",
         note="留空自动由型号生成（小写、非字母数字转连字符）。一般不用填。",
         ex=""),
]

FIELD_KEYS = [f["key"] for f in FIELDS]
REQUIRED = [f["key"] for f in FIELDS if f["tier"] == "required"]
RECOMMENDED = [f["key"] for f in FIELDS if f["tier"] == "recommended"]
LABEL = {f["key"]: f["label"] for f in FIELDS}


# ----------------------------------------------------------------------------
# 索引与解析
# ----------------------------------------------------------------------------
_BRAND_BY_SLUG = {b["slug"]: b for b in BRANDS}
_CAT_BY_SLUG = {c["slug"]: c for c in CATEGORIES}


def _norm(s):
    """去掉标点、大小写差异，用于宽松匹配。"""
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())


_BRAND_BY_NORM = {}
for _b in BRANDS:
    _BRAND_BY_NORM.setdefault(_norm(_b["name"]), _b)
    _BRAND_BY_NORM.setdefault(_norm(_b["slug"]), _b)


def resolve_brand(value):
    """品牌 slug 或名称 → (slug, 库里的全名)，认不出返回 (None, None)。"""
    v = (value or "").strip()
    if not v:
        return None, None
    if v in _BRAND_BY_SLUG:
        b = _BRAND_BY_SLUG[v]
        return b["slug"], b["name"]
    b = _BRAND_BY_NORM.get(_norm(v))
    if b:
        return b["slug"], b["name"]
    return None, None


def resolve_category(value):
    """分类 slug → 分类 dict。"""
    return _CAT_BY_SLUG.get((value or "").strip())


def slugify(value):
    s = re.sub(r"[^a-z0-9]+", "-", (value or "").strip().lower())
    return re.sub(r"-{2,}", "-", s).strip("-")


def split_list(value, sep=";"):
    if not value:
        return []
    return [x.strip() for x in str(value).split(sep) if x.strip()]


def parse_specs(value):
    """'A=1;B=2' → [('A','1'), ('B','2')]，容错：没有等号的项丢掉。"""
    out = []
    for chunk in split_list(value):
        if "=" not in chunk:
            continue
        k, v = chunk.split("=", 1)
        k, v = k.strip(), v.strip()
        if k and v:
            out.append((k, v))
    return out


def num(value):
    """数字字段容错：'−40'、'-40 °C' → '-40'。"""
    if value is None:
        return ""
    s = str(value).strip().replace("−", "-").replace("–", "-")
    m = re.match(r"-?\d+(?:\.\d+)?", s)
    return m.group(0) if m else s


def spec_rows(p):
    """页面上「规格」表的行：先专用字段，再关键参数（去重）。"""
    rows = []
    if p["mounting"]:
        rows.append(("Mounting", p["mounting"]))
    if p["package"]:
        rows.append(("Package", p["package"]))
    if p["pin_count"]:
        rows.append(("Pin count", p["pin_count"]))
    tmin, tmax = num(p["temp_min"]), num(p["temp_max"])
    if tmin and tmax:
        rows.append(("Operating temperature", "%s to %s °C" % (tmin, tmax)))
    elif tmin or tmax:
        rows.append(("Operating temperature", "%s °C" % (tmin or tmax)))
    vmin, vmax = num(p["voltage_min"]), num(p["voltage_max"])
    if vmin and vmax:
        rows.append(("Supply voltage", "%s to %s V" % (vmin, vmax)))
    elif vmax:
        rows.append(("Voltage rating", "%s V" % vmax))
    elif vmin:
        rows.append(("Voltage", "%s V minimum" % vmin))

    seen = {k.lower() for k, _ in rows}
    for k, v in p["specs"]:
        if k.lower() in seen:
            continue
        rows.append((k, v))
        seen.add(k.lower())
    return rows


def headline_specs(p, n=2):
    """列表里用来区分同款不同规格的一行摘要。"""
    out = []
    if p["package"]:
        out.append(p["package"])
    for k, v in p["specs"]:
        if len(out) >= n:
            break
        out.append("%s %s" % (k, v) if k.lower() not in ("core",) else v)
    return " · ".join(out)


# ----------------------------------------------------------------------------
# 加载与校验
# ----------------------------------------------------------------------------
def load(path):
    """
    读 CSV，返回 (products, report)。

    products: 已规范化的 dict 列表，带 url / brand_slug / brand_name / cat 等派生字段
    report  : {rows, ok, skipped:[(行号, 原因)], warnings:[...], thin:[mpn...], dup:[...]}
    单行出错只跳过该行，不中断构建。
    """
    report = {"rows": 0, "ok": 0, "skipped": [], "warnings": [], "thin": [], "dup": [], "file": path}
    products = []

    if not os.path.exists(path):
        report["warnings"].append("数据文件不存在：%s" % path)
        return products, report

    seen = {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            report["warnings"].append("CSV 没有表头")
            return products, report
        missing_cols = [k for k in REQUIRED if k not in reader.fieldnames]
        if missing_cols:
            report["warnings"].append("CSV 缺少必填列：%s" % ", ".join(missing_cols))

        for i, row in enumerate(reader, start=2):
            if not any((v or "").strip() for v in row.values()):
                continue
            report["rows"] += 1

            p = {k: (row.get(k) or "").strip() for k in FIELD_KEYS}
            p["mpn_raw"] = p["mpn"]
            empty_req = [LABEL[k] for k in REQUIRED if not p.get(k)]
            if empty_req:
                report["skipped"].append((i, "缺少必填项：" + "、".join(empty_req)))
                continue

            cat = resolve_category(p["category"])
            if not cat:
                report["skipped"].append((i, "分类 slug 不存在：%s（查「分类对照」页）" % p["category"]))
                continue

            bslug, bname = resolve_brand(p["brand"])
            if not bslug:
                bslug = slugify(p["brand"])
                bname = p["brand"]
                report["warnings"].append("第 %d 行品牌「%s」不在品牌库里，已按自定义品牌处理" % (i, p["brand"]))

            key = p["mpn"].upper()
            if key in seen:
                report["dup"].append((i, p["mpn"], seen[key]))
                continue
            seen[key] = i

            p["brand_slug"] = bslug
            p["brand_name"] = p["brand_display"] or bname
            p["cat"] = cat
            p["l1"] = cat["l1"]
            p["cat_en"] = cat["en"]
            p["cat_cn"] = cat["cn"]
            p["specs"] = parse_specs(p["key_specs"])
            p["apps"] = split_list(p["applications"])
            p["alts"] = split_list(p["alternates"])
            p["xref"] = split_list(p["cross_ref"])
            p["paras"] = [x.strip() for x in str(p["description"] or "").split("||") if x.strip()]
            p["slug"] = p["slug"] or slugify(p["mpn"])
            p["url"] = "/product/%s/%s.html" % (bslug, p["slug"])

            # 薄页面判断：推荐字段缺 4 项以上，基本没有排名价值
            lack = [LABEL[k] for k in RECOMMENDED if not p.get(k)]
            if len(lack) >= 4:
                report["thin"].append((p["mpn"], lack))

            products.append(p)
            report["ok"] += 1

    # 示例行提醒：Excel 模板里的两行示例如果没删就导出，会变成两个假产品页
    DEMO_MPNS = {"STM32F103C8T6", "GRM188R71H104KA93D"}
    if "products.csv" in os.path.basename(path):
        left = [p["mpn"] for p in products if p["mpn"].upper() in DEMO_MPNS]
        if left:
            report["warnings"].append(
                "数据表里仍有模板示例行（%s），上线前请删除，否则会生成假产品页" % "、".join(left))

    return products, report


def index(products):
    """按分类、按品牌建索引。"""
    by_cat, by_brand = {}, {}
    for p in products:
        by_cat.setdefault(p["category"], []).append(p)
        by_brand.setdefault(p["brand_slug"], []).append(p)
    return by_cat, by_brand


def print_report(report):
    print("  products.csv: %d 行 → 有效 %d" % (report["rows"], report["ok"]))
    for line, msg in report["skipped"]:
        print("    ✗ 第 %d 行：%s" % (line, msg))
    for msg in report["warnings"]:
        print("    ! %s" % msg)
    for line, mpn, first in report["dup"]:
        print("    ! 第 %d 行 %s 与第 %d 行重复，已跳过" % (line, mpn, first))
    if report["thin"]:
        print("    ! %d 个料号推荐字段缺 4 项以上，页面会偏薄：" % len(report["thin"]))
        for mpn, lack in report["thin"][:5]:
            print("        %s — 缺 %s" % (mpn, "、".join(lack)))
