# 福星何大師｜AI 影音工作流與剪輯參考庫

從一段口播開始，挑選合適的字幕、動效與聲音，做完短樣再交付。這裡也收錄讓 AI 助手持續尋找新技巧的方法。

**[瀏覽分類](browse/README.md)　·　[製作手冊](docs/workflows.md)　·　[給 Dot／Muse 的指令](docs/agents.md)　·　[每週工具更新](WATCH.md)　·　[新技巧收藏](browse/techniques.md)**

## 第一次來，先試這三步

1. [下載完整 ZIP](https://github.com/ian09270927/fuxing-ho-ai-video-system/archive/refs/heads/main.zip)，解壓後用瀏覽器開啟根目錄的 `index.html`。不需安裝程式或登入。也能直接在 GitHub 閱讀下方分類。
2. 搜尋「螢光筆」，比較 `preset-056` 文字樣式與 `vis-1-066` 畫線動畫。展開提示詞，改成這次要突顯的句子。公開版可查詢，使用本機檔案須另有對照表及素材。
3. 指定「講到關鍵詞時才畫線，保留原聲，先做 6 秒樣片」。看看動畫是否幫助理解、是否擋字幕，再決定採用。

## 現有參照

首版收錄 **1,807 筆基礎索引**。數量以來源紀錄計，包含同款不同版本、預覽與分層檔。另有獨立的[技巧卡](browse/techniques.md)，持續增補。

| 我想找 | 可以查到 | 使用方式 |
|---|---|---|
| [原包模板](browse/base.md)與[補充特效](browse/fx.md) | 42 個目錄、35 種效果 | 依情境挑選，名稱可回查原包 |
| [綜藝字卡](browse/card.md) | 75 款 | 查款式代碼，在本機換字 |
| [音效](browse/sfx.md)與[背景音樂](browse/bgm.md) | 36 筆、102 筆 | 依類型、秒數及使用條件選擇 |
| [示範與分層素材](browse/clip.md) | 95 筆 | 回查所屬模板、檔名與原索引順序 |
| [Editkin 預設與外掛](browse/preset.md)、[素材](browse/asset.md) | 95 項功能與 395 筆素材 | 依安裝版本核對，含音樂與白板手勢 |
| [程式動畫風格](browse/style.md) | 99 張風格卡 | 直接連到每張卡的原始說明 |
| [視覺圖鑑](browse/vis.md) | 810 項參考，其中 636 項含完整提示詞 | 可在離線搜尋頁展開或複製 |
| [影片案例](browse/case.md) | 19 個版本、4 份發布紀錄 | 依題材比較風格，附公開影片連結 |

## 依任務選入口

| 任務 | 建議先讀 |
|---|---|
| 刪重講、上字幕、加配樂、調整直式畫面 | [口播與短影音](docs/workflows.md) |
| 原聲講師窗、16:9 解說、Blender 與 Three.js | [動畫、產品與短劇](docs/production.md) |
| 挑軟體、找技能、查公版工程 | [工具與原始專案](docs/tools.md) |
| 找技能、學流程、看 Skill 總表 | [技能總表](docs/skills.md) |
| 交付、退件修改、縮圖及 YouTube | [驗收與上架](docs/delivery.md) |
| 請 Agent 找技巧、去重、送審 | [收藏說明與可貼上的指令](docs/agents.md) |
| 準備一支片、記錄時碼與試剪結果 | [製片任務單](templates/brief.md) |
| 判斷可否下載、改作或使用素材 | [來源與使用限制](SOURCES.md) |

## 這個庫怎麼持續更新

每週一台北時間 09:17，GitHub Actions 會檢查五個官方工具的正式發版。新版本列入[追蹤表](WATCH.md)。[執行紀錄](https://github.com/ian09270927/fuxing-ho-ai-video-system/actions/workflows/refresh.yml)可查本週是否成功。

Dot、Muse 或其他助手可以從官方文件、創作者教學和自己的短樣找到值得收藏的做法，經 [Issue 提案](https://github.com/ian09270927/fuxing-ho-ai-video-system/issues/new?template=technique.yml) 或 Pull Request 送審。合併資料卡後，自動更新網頁和分類目錄。外部助手要在各自的平台設定排程及權限，這個專案沒有存放任何登入資訊。

保留教學素材、角色肖像與原音在持有人端。公開索引、軟體授權、原始音樂及影片使用權分開管理。下載前請讀[來源說明](SOURCES.md)。
