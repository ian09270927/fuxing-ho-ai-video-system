"""Build reproducible Markdown and an offline viewer. No network or dependencies."""
import json
import re
import sys
import html
import unicodedata
from datetime import date
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    "base": "原包模板", "fx": "補充特效", "card": "綜藝字卡",
    "sfx": "音效", "bgm": "背景音樂", "clip": "示範與分層",
    "preset": "Editkin 預設與外掛", "asset": "Editkin 素材",
    "case": "影片案例", "style": "程式動畫風格", "vis": "視覺圖鑑",
}
EXPECTED = dict(zip(GROUPS, [42,35,75,36,102,95,95,395,23,99,810]))
FIELDS = set("id title category tool author url checked rights use steps qa status evidence".split())
BAD = re.compile(r"(?i)file:|[a-z]:[\\/]users[\\/]|/users/|/home/|[\w.+-]+@[\w.-]+\.\w+|drive\.google\.com|github_pat_|gh[pousr]_|sk-[a-z0-9_-]{18,}|[\x00-\x1f]|<script|BEGIN .*PRIVATE KEY")
def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def read(p):
    return p.read_text(encoding="utf-8-sig")

def write(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s.rstrip()+"\n", encoding="utf-8", newline="\n")

def norm(text):
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", text).casefold())

def canonical(url):
    u = urlsplit(url)
    check(u.scheme=="https" and u.hostname and "." in u.hostname and not u.username
          and not u.password and not re.search(r"[\s<>()\\\[\]|]",url), "需要公開 HTTPS 來源頁")
    query = sorted((k,v) for k,v in parse_qsl(u.query)
                   if not k.lower().startswith("utm_") and k.lower() not in {"fbclid","gclid","si"})
    check(not any(re.search("token|secret|signature|api.key|^key$|password|^x-amz", k, re.I)
                  for k,_ in query), "請移除私密參數")
    return (u.netloc.lower().removeprefix("www."),u.path.rstrip("/"),urlencode(query),u.fragment)

def validate(card, slug, ids, names, sources):
    check(isinstance(card,dict) and set(card)==FIELDS, f"{slug} 欄位應為 {sorted(FIELDS)}")
    check(card["id"]==slug and re.fullmatch(r"[a-z][a-z0-9-]{3,62}", slug)
          and slug not in ids, f"重複或錯誤的編號 {slug}")
    steps = card["steps"]
    check(isinstance(steps,list) and 3<=len(steps)<=7, f"{slug} 需要 3 到 7 步")
    for k,v in card.items():
        for x in (steps if k=="steps" else [v]):
            check(isinstance(x,str) and x==x.strip() and 1<=len(x)<=400 and not BAD.search(x),
                  f"{slug} 請檢查 {k} 的長度、換行或私密內容")
    check(len(card["title"])<=65 and norm(card["title"]),slug+" 標題錯誤")
    check(date.fromisoformat(card["checked"]).isoformat()==card["checked"], slug+" 日期格式")
    check(card["status"] in {"候選","已試作","已採用","停用"},slug+" 狀態錯誤")
    if card["status"] in {"已試作","已採用"}:
        check(len(card["evidence"])>=12 and "未測" not in card["evidence"] and "未試" not in card["evidence"],slug+" 需實測紀錄")
    src=canonical(card["url"])
    name=norm(card["title"])
    check(name not in names,slug+" 與既有項目同名，請補充原卡或區分用途")
    check(src not in sources,slug+" 重複來源，請合併或提供對應章節連結")
    names.add(name)
    sources.add(src)
    ids.add(slug)

def load():
    rows=[]
    ids,names,sources=set(),set(),set()
    prompts={}
    for path in sorted((ROOT/"prompts").glob("motion-*.json")):
        chunk=json.loads(read(path))
        check(not set(prompts).intersection(chunk),"提示詞代碼重複")
        prompts.update(chunk)
    check(len(prompts)>=636 and all(isinstance(v,str) and v.strip() for v in prompts.values()),"提示詞不完整")
    for key,label in GROUPS.items():
        entries=json.loads(read(ROOT/"catalog"/(key+".json")))
        check(len(entries)>=EXPECTED[key],label+" 紀錄減少，請保留編號並加註停用")
        for row in entries:
            code=row["id"]
            check(re.fullmatch(key+r"-[a-z0-9_-]+",code) and code not in ids, "代碼重複 "+code)
            check(set(row)<=set("id title category note url prompt".split()),code+" 欄位多餘")
            for k in ["title","category","note"]:
                check(row[k] and not BAD.search(row[k]),code+" 請檢查 "+k)
            if "url" in row:
                canonical(row["url"])
            if "prompt" in row:
                check(row["prompt"] in prompts and key=="vis","缺少提示詞 "+code)
                row["text"]=prompts.pop(row["prompt"])
            ids.add(code)
            names.add(norm(row["title"]))
            rows.append(dict(row,group=label))
    check(not prompts,"存在未對應的提示詞")
    cards=[]
    paths=sorted((ROOT/"collection").glob("*"))
    for path in paths:
        check(path.is_file() and not path.is_symlink() and path.suffix==".json" and path.stat().st_size<20000,"只收小型 JSON 卡")
        card=json.loads(read(path))
        validate(card,path.stem,ids,names,sources)
        cards.append(card)
    cards.sort(key=lambda x:x["checked"],reverse=True)
    rows.extend(dict(c,group="技巧收藏",note=c["use"]) for c in cards)
    return rows,cards

def safe(s):
    return html.escape(s).replace("|","&#124;").replace("[","&#91;").replace("]","&#93;").replace("`","&#96;").replace("@","&#64;")

def build():
    rows,cards=load()
    out=ROOT/"browse"
    toc=["# 參考目錄","","[回首頁](../README.md) · [技巧收藏](techniques.md) · [工具更新](../WATCH.md) · [來源與限制](../SOURCES.md)","",
         f"合計 {len(rows)-len(cards):,} 筆基礎索引與 {len(cards)} 張技巧卡。636 份提示詞已對應至視覺圖鑑，未重複計數。各類按來源計筆，不代表不同素材的總數。","","| 分類 | 筆數 | 如何使用 |","|---|---:|---|"]
    for key,label in GROUPS.items():
        subset=[r for r in rows if r["group"]==label]
        hint={"vis":"依編號搜尋圖鑑。含提示詞的項目可在離線頁複製。","style":"點名稱開啟個別風格卡，範例媒體另依原站條件。","case":"有連結者可查已發布版本，其他按名稱查本機工程。"}.get(key,"本機索引，先確認持有素材、用途與授權。")
        toc.append(f"| [{label}]({key}.md) | {len(subset)} | {hint} |")
        lines=["# "+label,"","[所有分類](README.md) · [工作流](../docs/workflows.md) · [出處](../SOURCES.md)","",hint,"","| 編號 | 名稱 | 類別 | 使用提示 |","|---|---|---|"]
        for r in subset:
            title=safe(r['title'])
            if r.get("url"):
                title=f"[{title}]({r['url']})"
            if r.get("prompt"):
                title+=f" · [提示詞 {r['prompt']}](../prompts/motion-{r['prompt'][0]}.json)"
            lines.append(f"| {r['id']} | {title} | {safe(r['category'])} | {safe(r['note'])} |")
        write(out/(key+".md"),"\n".join(lines))
    write(out/"README.md","\n".join(toc))
    lines=["# 技巧收藏","","[新增方法](../docs/agents.md) · [目錄](README.md)","", "候選只供研究。先確認來源和使用條件，再另存試作。"]
    for raw in cards:
        c={k:safe(v) for k,v in raw.items() if k!="steps"}
        lines+=["",f"## {c['title']}","",f"{c['status']} ｜ {c['tool']} ｜ {c['checked']} ｜ [{c['author']}]({raw['url']}) · [資料卡](../collection/{c['id']}.json)","",c["use"],""]
        lines.extend(f"{i}. {safe(s)}" for i,s in enumerate(raw["steps"],1))
        lines+=["","- 驗收　"+c["qa"],"- 權利　"+c["rights"],"- 紀錄　"+c["evidence"]]
    write(out/"techniques.md","\n".join(lines))
    data=json.dumps(rows,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
    write(ROOT/"index.html",read(ROOT/"scripts/viewer.html").replace("__CATALOG__",data))
    print(len(rows)-len(cards),"references,",len(cards),"techniques,",sum("text" in r for r in rows),"prompts")

if __name__=="__main__":
    if len(sys.argv)==1:
        build()
    else:
        query=" ".join(sys.argv[1:]).casefold()
        for r in load()[0]:
            if query in " ".join([r["id"],r["title"],r["category"],r["note"]]).casefold():
                print(r["id"],r["title"],r["category"],r["note"],r.get("url",""))
