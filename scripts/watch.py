"""Refresh discovery leads from known release endpoints, never execute upstream code."""
import json
import os
import re
from datetime import datetime
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote

ROOT=Path(__file__).resolve().parents[1]
FEEDS={
    "remotion-dev/remotion":"轉場長度、字幕與逐格渲染",
    "heygen-com/hyperframes":"HTML 動畫、時間軸與影片匯出",
    "openai/whisper":"中文辨識、分段和時間戳",
    "mltframework/shotcut":"轉場、視訊濾鏡與聲音修整",
    "obsproject/obs-studio":"錄屏、色彩、來源切換與音畫同步",
}

def latest(repo):
    headers={"User-Agent":"FuxingVideoLibrary","Accept":"application/vnd.github+json"}
    if os.getenv("GH_TOKEN"):
        headers["Authorization"]="Bearer "+os.environ["GH_TOKEN"]
    url="https://api.github.com/repos/"+repo+"/releases/latest"
    with urlopen(Request(url,headers=headers),timeout=25) as response:
        data=json.load(response)
    tag=data["tag_name"]
    if not re.fullmatch(r"[A-Za-z0-9._+-]{1,60}",tag) or data["draft"] or data["prerelease"]:
        raise ValueError("Unrecognized release for "+repo)
    return tag,datetime.fromisoformat(data["published_at"].replace("Z","+00:00")).date().isoformat()

def render(fetch=latest):
    lines=["# 每週工具更新","","[工作流](docs/workflows.md) · [收藏規則](docs/agents.md) · [執行紀錄](https://github.com/ian09270927/fuxing-ho-ai-video-system/actions/workflows/refresh.yml)","",
           "每週一台北時間 09:17 排程讀取最新正式 Release。欄位是上游發布日期（UTC）。版本沒有變化時不新增提交。點版本查看原始公告，再判斷有沒有值得試剪的功能。","","| 來源 | 正式版 | 發布日 | 下次蒐集方向 |","|---|---|---|---|"]
    for repo,topic in FEEDS.items():
        tag,when=fetch(repo)
        url="https://github.com/"+repo+"/releases/tag/"+quote(tag,safe="")
        lines.append(f"| {repo} | [{tag}]({url}) | {when} | {topic} |")
    return "\n".join(lines)+"\n"

if __name__=="__main__":
    text=render()
    (ROOT/"WATCH.md").write_text(text,encoding="utf8",newline="\n")
    print("Checked",len(FEEDS),"official release feeds")
