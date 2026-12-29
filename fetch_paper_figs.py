#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
论文原始主图抓取工具 · embodied-ai-radar

从 arXiv HTML 版本抓取论文原始 Figure 及英文图注，落地到笔记资源目录。
HTML 原生 PNG 比 PDF 裁图清晰、无半行文字残留，是首选图源。

用法:
    python fetch_paper_figs.py <arxiv_id> [...] --out notes/DATE-slug/assets --top 2

特性:
    - 并发下载（ThreadPoolExecutor），6 篇论文约 40 秒
    - 版本探测只试 v1/v2，命中即停
    - 主图优先排序（teaser/framework/method/pipeline 关键词）
    - 无 HTML 时回退 PDF 渲染候选页
    - 输出 figs_manifest.json 记录图注与来源 URL，供写作引用
"""
import argparse
import html
import json
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0 (compatible; embodied-ai-radar/1.0)"}


def fetch(url, timeout=40, retries=3):
    """带瞬时网络错误重试的下载（IncompleteRead / Reset 等大图常见故障）。"""
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:
            last_err = e
            if attempt < retries - 1:
                import time
                time.sleep(1.0 * (attempt + 1))
    raise last_err


def clean_caption(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def probe(aid):
    """探测 HTML 版本，返回 (vid, page_html)。"""
    for v in ("v1", "v2"):
        vid = f"{aid}{v}"
        try:
            txt = fetch(f"https://arxiv.org/html/{vid}").decode("utf-8", "ignore")
            if "<figure" in txt:
                return vid, txt
        except Exception:
            continue
    return None, None


def figure_entries(page_html):
    out = []
    seen_src = set()
    for m in re.finditer(r"<figure\b[^>]*>(.*?)</figure>", page_html, re.S):
        seg = m.group(1)
        im = re.search(r'src="([^"]+\.(?:png|jpg|jpeg))"', seg, re.I)
        cap = re.search(r"<figcaption\b[^>]*>(.*?)</figcaption>", seg, re.S)
        if im:
            out.append((im.group(1), clean_caption(cap.group(1)) if cap else ""))
            seen_src.add(im.group(1))
    # SVG 主图兜底：LaTeXML 常把 <object type="image/svg+xml" data="*.svg"> 放在 <figure> 之前，
    # 图注在紧随其后的 <figure><figcaption> 内。按就近配对提取，再用 PyMuPDF 渲染成 PNG。
    for m in re.finditer(r'<(?:object|img)\b[^>]*?(?:data|src)="([^"]+\.svg)"[^>]*>', page_html, re.I):
        src = m.group(1)
        if src in seen_src or "logo" in src.lower() or "seal" in src.lower():
            continue
        tail = page_html[m.end(): m.end() + 1600]
        cap = re.search(r"<figcaption\b[^>]*>(.*?)</figcaption>", tail, re.S)
        if cap and re.search(r"(?:Figure|Fig\.)\s*\d+", clean_caption(cap.group(1)), re.I):
            out.append((src, clean_caption(cap.group(1))))
            seen_src.add(src)
    return out


def rank(entries):
    def score(it):
        low = it[0].lower()
        cap = it[1].lower()
        s = 0
        for kw in ("teaser", "overview", "framework", "pipeline", "method", "approach", "architecture", "main", "harness", "skill"):
            if kw in low:
                s += 10
        # 原文前几张图通常是主图/方法图，给编号靠前的 Figure 加权，避免误抓附录图
        m = re.search(r"(?:figure|fig\.)\s*(\d+)", cap)
        if m:
            num = int(m.group(1))
            if num <= 3:
                s += 25 - 5 * num
            elif num > 10:
                s -= 15
        if "icon" in low or "logo" in low:
            s -= 50
        return s
    return sorted(entries, key=score, reverse=True)


def pdf_fallback(aid, out_dir, top):
    """arXiv HTML 存在 ltx_missing_image（图片未随 HTML 提供）时，从 PDF 按图注包围盒裁出前 top 张主图。

    返回 [(fname, source_url, caption_en, bytes), ...]；依赖 pymupdf，缺失时返回空列表。
    """
    try:
        import pymupdf
    except Exception as e:
        print(f"== {aid} == PDF 兜底需要 pymupdf: {e}")
        return []
    try:
        pdf_bytes = fetch(f"https://arxiv.org/pdf/{aid}", timeout=120, retries=2)
        doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    except Exception as e:
        print(f"== {aid} == PDF 下载失败: {e}")
        return []

    cands = []
    for pno in range(min(12, len(doc))):
        page = doc[pno]
        for b in page.get_text("blocks"):
            x0, y0, x1, y1, text = b[0], b[1], b[2], b[3], b[4]
            m = re.match(r"\s*(?:Figure|Fig\.)\s*(\d+)\s*[:.]", text, re.I)
            if m:
                cands.append((int(m.group(1)), pno, y0, y1, re.sub(r"\s+", " ", text).strip()))
    # 取编号最小的 top 张（通常是主图 / 方法图），同页多图按编号顺序
    cands.sort(key=lambda c: (c[0], c[1], c[2]))
    picked = cands[:top]
    out = []
    for idx, (fnum, pno, y0, y1, cap) in enumerate(picked, 1):
        page = doc[pno]
        clip = pymupdf.Rect(45, 44, page.rect.width - 45, max(46, y0 - 6))
        pix = page.get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5), clip=clip, alpha=False)
        fname = f"{aid}__fig{idx}.png"
        (out_dir / fname).write_bytes(pix.tobytes("png"))
        out.append((fname, f"https://arxiv.org/pdf/{aid}", cap, len(pix.tobytes("png"))))
    print(f"== {aid} == HTML 图像缺失，PDF 兜底裁出 {len(out)} 张：{[c[0] for c in picked]}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--top", type=int, default=2)
    args = ap.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    # 阶段一：并发探测各论文 HTML 版本
    pages = {}
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(probe, a.replace("arXiv:", "").strip()): a for a in args.ids}
        for f in as_completed(futs):
            aid = futs[f]
            try:
                pages[aid] = f.result()
            except Exception as e:
                print(f"[probe] {aid} 失败: {e}")
                pages[aid] = (None, None)

    # 阶段二：汇总下载任务，并发抓图
    results = {}
    jobs = []
    for aid in args.ids:
        aid = aid.replace("arXiv:", "").strip()
        vid, page = pages.get(aid, (None, None))
        if not vid:
            print(f"== {aid} == 无 HTML 版本，跳过（可用 PDF 裁图兜底）")
            continue
        entries = figure_entries(page)
        if not entries:
            for fname, url, cap, nbytes in pdf_fallback(aid, out_dir, args.top):
                results.setdefault(aid, []).append({"file": fname, "source_url": url, "caption_en": cap, "bytes": nbytes})
                print(f"  ✓ {fname} (PDF 裁图, {nbytes}B)")
            continue
        for idx, (src, cap) in enumerate(rank(entries)[: args.top], 1):
            url = src if src.startswith("http") else f"https://arxiv.org/html/{src}"
            fname = f"{aid}__fig{idx}.png"
            jobs.append((aid, vid, fname, url, cap))

    def dl(job):
        aid, vid, fname, url, cap = job
        data = fetch(url)
        if url.lower().endswith(".svg"):
            import pymupdf
            doc = pymupdf.open(stream=data, filetype="svg")
            pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5), alpha=False)
            data = pix.tobytes("png")
            print(f"  ↳ SVG 渲染为 PNG: {fname}")
        (out_dir / fname).write_bytes(data)
        return aid, {"file": fname, "source_url": url, "caption_en": cap, "bytes": len(data)}

    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(dl, j) for j in jobs]
        for f in as_completed(futs):
            try:
                aid, rec = f.result()
                results.setdefault(aid, []).append(rec)
                print(f"  ✓ {rec['file']} ({rec['bytes']}B)")
            except Exception as e:
                print(f"  ✗ 下载失败: {e}")

    # 合并已有 manifest：重试单个 ID 时不清空同目录其他论文的图注记录
    mpath = out_dir / "figs_manifest.json"
    by_aid = {}
    if mpath.exists():
        try:
            for rec in json.loads(mpath.read_text(encoding="utf-8")):
                by_aid[rec["arxiv"]] = rec
        except Exception:
            pass
    for aid in args.ids:
        aid = aid.replace("arXiv:", "").strip()
        vid, _ = pages.get(aid, (None, None))
        figs = sorted(results.get(aid, []), key=lambda r: r["file"]) or by_aid.get(aid, {}).get("figures", [])
        by_aid[aid] = {"arxiv": aid, "html_version": vid or by_aid.get(aid, {}).get("html_version"), "figures": figs}
    manifest = [by_aid[k] for k in sorted(by_aid)]
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n完成：{sum(len(x['figures']) for x in manifest)} 张图，清单 {mpath}")


if __name__ == "__main__":
    main()
