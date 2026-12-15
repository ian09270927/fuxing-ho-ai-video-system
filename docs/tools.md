# 製片工具與參考來源

[首頁](../README.md) · [使用權](../SOURCES.md) · [本週版本](../WATCH.md)

## 福星何大師的公開工程

| 專案 | 從哪裡開始 | 預期產物 |
|---|---|---|
| [AI 工廠](https://github.com/ian09270927/fuxing-ai-factory) | 觀眾、主題、文案與 15 秒腳本 | 貼文、圖像及影片指令、檢查清單 |
| [影片技能庫](https://github.com/ian09270927/fuxing-ho-video-skills) | 程式影片技能或網頁演示技能 | MP4 與程式碼，或另行錄屏的 React 演示 |
| [程式動畫工作室](https://github.com/ian09270927/fuxing-ho-code-film) | [風格選片室](https://ian09270927.github.io/fuxing-ho-code-film/)與 6 套品牌配方 | 動畫、配音、字幕和可重建專案 |
| [視覺靈感庫](https://github.com/ian09270927/fuxing-ho-visual-gallery) | [圖鑑](https://ian09270927.github.io/fuxing-ho-visual-gallery/)依原始 ID 或中文名稱搜尋 | 動作、鏡頭、介面、配色與動效提示詞 |
| [品牌影片實作室](https://github.com/ian09270927/fuxing-ho-video-studio) | 產品、科普與操作教學 | Remotion 工程及 24 秒示範 |
| [短劇公版](https://github.com/ian09270927/fuxing-ai-drama-studio) | 用有權使用的照片和錄音建立角色 | 直式短劇、聲畫分軌與後製檢查 |
| [旅遊分鏡](https://github.com/ian09270927/taiwan-travel-agent/tree/main/video) | 研究快照、場景素材與鏡頭表 | 分鏡、提示詞、製作紀錄 |
| [旅遊簡報](https://github.com/ian09270927/travel-ai-agent-20261205) | 圖片式簡報與查證流程 | 8 張簡報、HTML 與 PPTX |
| [舊版旅遊企劃](https://github.com/ian09270927/travel-ai-agent/tree/main/video) | 以日期區分各版企劃 | 行銷短片規劃 |
| [字幕學習專案](https://github.com/ian09270927/yt-subtitles-agent-sandbox) | 了解如何整理學習素材 | 學習索引與字幕整理案例 |

## 依手邊的環境調度

| 要做的事 | 優先查看 | 注意事項 |
|---|---|---|
| 口播剪輯 | FFmpeg、FFprobe、Whisper、faster-whisper、SenseVoice | 比較噪音、專有名詞和講話速度的影響 |
| 桌面剪輯 | Editkin、CapCut、video-autopilot-kit | 在副本上測試版本、草稿格式、花字、空白剪除與輸出後製 |
| 錄屏與多機 | OBS Studio、ChatCut | 先錄測試口令與動作，排除重複收音 |
| 動畫解說 | HTML、Canvas、SVG、GSAP、HyperFrames、Remotion、React | 固定畫布、字型、時間基準和隨機種子，逐格匯出 |
| 立體教學 | Blender、Three.js | 保留模型、材質、鏡位、光源及渲染設定 |
| 新增畫面 | Google Flow、Higgsfield、Sora、Colab | 登入、服務可用性、使用條件、解析度與額度逐案確認 |
| 配音、翻譯與音樂 | ElevenLabs、ChatCut、原片聲軌、合法音源 | 先核對聲線同意與配樂條件，再做音畫對位 |
| 封面與宣傳 | 原片截圖、Canva、圖像工具 | 優先使用正式講者素材，確認手機上可讀 |
| 上架 | Google Drive、YouTube Studio | 下載來源和頻道權限分開核對，發布由當次任務決定 |

### 工作區技能名稱對照

這些識別字方便對照已安裝的助手。未安裝時可先照手冊製作。服務權限、金鑰及模型需自行管理。

- 內容與鏡表　`short-video-scriptwriter`、`shanshiba-drama`、`blender-previs`、`travel-content-factory`
- 動效與解說　`fuxing-ho-code-film`、`explainer-video-studio-hant`、`motion-showreel`、`fuxing-ho-video-studio`
- 短劇與音樂　`google-flow-short-video`、`fuxing-colab-film`、`rap-battle`、`ai-media-generator`
- 生成與剪接　Higgsfield、ChatCut、ElevenLabs、HyperFrames 與 Remotion 的外掛技能，使用前核對當次可用清單。

## 本機索引

`base`、`fx`、`card`、`sfx`、`bgm`、`clip`、`preset`、`asset`、`case` 共 898 筆有本機定位。持有人在解壓後的搜尋頁按「載入本機對照檔」，選擇工作區的「剪輯素材導覽／影音總庫_本機對照.json」。只會在當前頁面讀取，重新整理後要再選一次。路徑失效時依素材 ID、原包名稱和相對位置重新定位。瀏覽器禁止開啟本機檔案時改在檔案總管開啟。

學員整合教材與自用完整素材分開管理。前者只列 4 筆音效和 2 筆配樂。個人工作區使用完整素材版的 36 筆音效與 102 筆配樂。
