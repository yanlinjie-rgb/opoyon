# -*- coding: utf-8 -*-
"""
从 OPOYOCONN API 拉取全量目录，写入 _build/opoyoconn_export.json。

用法：
    python _build/sync_opoyoconn.py            # 拉取 + 写入；数据没变就跳过
    python _build/sync_opoyoconn.py --force    # 不管有没有变都重写

Key 读取顺序：环境变量 OPOYOCONN_API_KEY → _build/opoyoconn_key.txt
拉完如果要更新网站，再跑一次 python _build/build.py

接口：GET https://www.opoyoconn.com/api/v1/export （X-API-Key 认证，30 次/分钟）
"""
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "opoyoconn_export.json")
KEY_FILE = os.path.join(HERE, "opoyoconn_key.txt")
URL = "https://www.opoyoconn.com/api/v1/export"


def read_key():
    k = os.environ.get("OPOYOCONN_API_KEY", "").strip()
    if not k and os.path.exists(KEY_FILE):
        with open(KEY_FILE, encoding="utf-8") as f:
            k = f.read().strip()
    if not k:
        sys.exit("OPOYOCONN_API_KEY 未配置（环境变量或 _build/opoyoconn_key.txt）")
    return k


def main():
    force = "--force" in sys.argv
    req = urllib.request.Request(URL, headers={"X-API-Key": read_key(),
                                               "Accept-Encoding": "gzip",
                                               "User-Agent": "opoyon-site-sync/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            raw = r.read()
            if r.headers.get("Content-Encoding") == "gzip":
                import gzip
                raw = gzip.decompress(raw)
    except urllib.error.HTTPError as e:
        body = e.read()[:400].decode("utf-8", "replace")
        sys.exit("HTTP %s %s | server=%s | ray=%s | body=%s"
                 % (e.code, e.reason, e.headers.get("server"),
                    e.headers.get("cf-ray") or e.headers.get("x-vercel-id"), body))
    data = json.loads(raw.decode("utf-8"))
    if not data.get("ok"):
        sys.exit("API 返回异常：%s" % str(data)[:200])

    new_hash = hashlib.sha256(raw).hexdigest()
    if os.path.exists(OUT) and not force:
        old_hash = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
        if old_hash == new_hash:
            print("OPOYOCONN 数据未变化（%s，%d 型号）" % (data.get("data_updated"),
                                                    len(data.get("products", []))))
            return
    with open(OUT, "wb") as f:
        f.write(raw)
    print("已更新 %s：%d 型号，data_updated=%s" % (OUT, len(data.get("products", [])),
                                              data.get("data_updated")))
    print("下一步：python _build/build.py")


if __name__ == "__main__":
    main()
