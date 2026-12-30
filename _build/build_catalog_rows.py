# -*- coding: utf-8 -*-
"""
把两本 censtry 图册解析成站点用的料号清单（列表型，不建独立产品页）。

输出：_build/catalog_rows.json
  {
    "by_category": {cat_slug: [row, ...]},   # 只有图册A 有分类信息
    "by_brand":    {brand_slug: [row, ...]}, # 图册A + 图册B 合并
    "meta": {...}
  }
row = {mpn, brand_name, brand_slug, cat_slug, cat_en, cat_cn, desc, src}

跑：python _build/build_catalog_rows.py
"""
import re, os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_ROOT = os.path.dirname(HERE)                      # opoyon-site/
WS_ROOT = os.path.dirname(SITE_ROOT)                   # 工作区根，图册在这
sys.path.insert(0, HERE)
from catalog_data import CATEGORIES, BRANDS

SRC_A = os.path.join(WS_ROOT, 'opoyon-brand', '图册-按产品分类.html')
SRC_B = os.path.join(WS_ROOT, 'opoyon-brand', '图册-按品牌.html')
OUT = os.path.join(HERE, 'catalog_rows.json')


def norm(s):
    s = (s or '').lower().replace('\u200b', '').replace('\u200c', '').replace('\ufeff', '')
    return re.sub(r'[^0-9a-z\u4e00-\u9fff]+', '', s)


def clean(s):
    s = re.sub(r'<[^>]+>', '', s or '')
    s = s.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"')
    return re.sub(r'\s+', ' ', s).strip()


# ---------------------------------------------------------------- 品牌索引
_brand_exact = {}
_brand_norm = {}
for b in BRANDS:
    _brand_exact[b['slug']] = b
    _brand_norm.setdefault(norm(b['name']), b)
    _brand_norm.setdefault(norm(b['slug']), b)


def map_brand(name):
    """图册里的品牌显示名 / slug → 站内品牌 dict。"""
    n = norm(name)
    if not n:
        return None
    if name in _brand_exact:
        return _brand_exact[name]
    if n in _brand_norm:
        return _brand_norm[n]
    # 前缀匹配：图册写 "3M"，站内是 "3M Interconnect"
    cands = [b for b in BRANDS if norm(b['name']).startswith(n) or norm(b['slug']).startswith(n)]
    if len(cands) == 1:
        return cands[0]
    if cands:
        return sorted(cands, key=lambda b: len(b['name']))[0]
    return None


# ---------------------------------------------------------------- 分类索引
by_l1 = {}
for c in CATEGORIES:
    by_l1.setdefault(c['l1'], []).append(c)

# 站内 cn 为空的分类，手工补中文名用于匹配
CN_PATCH = {'power-line-filter-modules': '电力线滤波器模块',
            'ffc-fpc-flat-flexible-connectors': 'FFC，FPC（扁平柔性）连接器',
            'sockets-for-ics-transistors': 'IC插座，晶体管',
            'usb-dvi-hdmi-connectors': 'USB，DVI，HDMI连接器'}


def match_category(l1, cn2):
    cands = by_l1.get(l1, [])
    n2 = norm(cn2)
    for c in cands:                                   # 1) 精确
        if norm(c['cn']) == n2 or norm(CN_PATCH.get(c['slug'], '')) == n2:
            return c
    hits = [c for c in cands                        # 2) 互相前缀
            if norm(c['cn']) and (n2.startswith(norm(c['cn'])) or norm(c['cn']).startswith(n2))]
    if len(hits) > 1:                                 # 3) 多个候选取中文名最长的
        hits = sorted(hits, key=lambda c: -len(norm(c['cn'])))
    return hits[0] if hits else None


# ---------------------------------------------------------------- 解析 A
ha = open(SRC_A, encoding='utf-8').read()
cat_rows, rows_a = {}, []
cat_unmatched = []
for blk in ha.split('<section class="l1" id="g-')[1:]:
    l1 = blk.split('"', 1)[0]
    for part in blk.split('<section class="l2">')[1:]:
        m = re.search(r'<h3>(.*?)<span class="cnt">(\d+)\s*条', part, re.S)
        if not m:
            continue
        cn2 = clean(m.group(1))
        cat = match_category(l1, cn2)
        if not cat:
            cat_unmatched.append((l1, cn2))
            continue
        bucket = cat_rows.setdefault(cat['slug'], [])
        for art in re.findall(r'<article class="card"[^>]*>(.*?)</article>', part, re.S):
            mpn = clean((re.search(r'<span class="mpn">(.*?)</span>', art) or [None, ''])[1] if
                        re.search(r'<span class="mpn">(.*?)</span>', art) else '')
            bm = re.search(r'<span class="brand">(.*?)</span>', art)
            dm = re.search(r'<p class="desc">(.*?)</p>', art)
            if not mpn:
                continue
            bname = clean(bm.group(1)) if bm else ''
            b = map_brand(bname)
            row = dict(mpn=mpn, brand_name=(b['name'] if b else bname),
                       brand_slug=(b['slug'] if b else ''),
                       cat_slug=cat['slug'], cat_en=cat['en'], cat_cn=cat['cn'],
                       desc=clean(dm.group(1)) if dm else '', src='a')
            bucket.append(row)
            rows_a.append(row)

# ---------------------------------------------------------------- 解析 B
hb = open(SRC_B, encoding='utf-8').read()
rows_b, brand_unmatched = [], []
for name_html, meta, body in re.findall(
        r'<article class="brandblock"[^>]*><h3>(.*?)<em>(.*?)</em></h3>(.*?)</article>', hb, re.S):
    disp = clean(name_html)
    mm = re.match(r'\s*([a-z0-9\-_.]+)\s*·\s*([\d,]+)\s*个料号', meta or '')
    slug_try = mm.group(1) if mm else ''
    b = map_brand(slug_try) or map_brand(disp)
    if not b:
        brand_unmatched.append((disp, slug_try))
        continue
    for url, mpn_html in re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', body):
        mpn = clean(mpn_html)
        if mpn:
            rows_b.append(dict(mpn=mpn, brand_name=b['name'], brand_slug=b['slug'],
                               cat_slug='', cat_en='', cat_cn='', desc='', src='b'))

# ---------------------------------------------------------------- 合并
by_brand = {}
for r in rows_a + rows_b:
    if not r['brand_slug']:
        continue
    by_brand.setdefault(r['brand_slug'], []).append(r)

# 同一品牌内按型号去重（A 优先，因为带描述）
for slug, lst in by_brand.items():
    seen, out = set(), []
    for r in sorted(lst, key=lambda x: (x['src'] != 'a', x['mpn'])):
        k = norm(r['mpn'])
        if k in seen:
            continue
        seen.add(k)
        out.append(r)
    by_brand[slug] = out

for slug, lst in cat_rows.items():
    seen, out = set(), []
    for r in lst:
        k = norm(r['mpn'])
        if k in seen:
            continue
        seen.add(k)
        out.append(r)
    cat_rows[slug] = out

data = dict(by_category=cat_rows, by_brand=by_brand,
            meta=dict(total_a=len(rows_a), total_b=len(rows_b),
                      cats_with_rows=len(cat_rows), brands_with_rows=len(by_brand),
                      generated='from 图册-按产品分类.html / 图册-按品牌.html (censtry 公开页, 2026-11-23)'))

with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, separators=(',', ':'))

# ---------------------------------------------------------------- 报告
tot_b = sum(len(v) for v in by_brand.values())
print('图册A 解析:', len(rows_a), '| 图册B 解析:', len(rows_b))
print('分类有料号:', len(cat_rows), '/ 211  料号合计:', sum(len(v) for v in cat_rows.values()))
print('品牌有料号:', len(by_brand), '/ 888  料号合计:', tot_b)
print('分类未匹配:', cat_unmatched)
print('品牌未匹配:', len(brand_unmatched), brand_unmatched[:10])
sizes = sorted(((len(v), k) for k, v in by_brand.items()), reverse=True)[:8]
print('料号最多的品牌:', sizes)
print('输出:', OUT, os.path.getsize(OUT) // 1024, 'KB')
