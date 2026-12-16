# 技能總表（Skills）

[首頁](../README.md) · [製作手冊](workflows.md) · [工具與原始專案](tools.md) · [給 Agent 的指令](agents.md)

這個 repo 是給學生用的總目錄，Skills 本身住在各自的專案裡，這一頁是找 Skill 的入口：一個 Skill 是做什麼、什麼時候叫它、去哪裡拿、要什麼前置條件。

## Skill 是什麼

一個 Skill 是一個資料夾，裡面有一份 `SKILL.md`，開頭寫著名字和一句話說明，後面是完整的工作流程、檢查清單和範例。AI 助手讀到它，就知道這件事該怎麼做、做到什麼程度才算完成，而不是每次都從零摸索。

學生不用背流程，背一句話就好：**想做什麼，就叫對應的 Skill**。

## 技能一覽

| Skill | 做什麼 | 什麼時候叫它 |
|---|---|---|
| [fuxing-ho-code-film](#1-fuxing-ho-code-film--程式動畫工作室) | 程式動畫、教學圖解、品牌短片，99 種風格選型 | 要做動畫解說、風格選片、品牌短片 |
| [fuxing-ho-motion-video](#2-fuxing-ho-motion-video--程式影片) | 程式製作圖解、動態文字、片頭、教學影片，交付 MP4 和可修改工程 | 要做圖解動畫、片頭、旁白教學片 |
| [fuxing-ho-web-video](#3-fuxing-ho-web-video--教學演示網頁) | 把文章、教材、口播稿做成繁中教學或產品演示網頁 | 要做逐步講解、現場演示的網頁 |
| [fuxing-drama-studio](#4-fuxing-drama-studio--ai-短劇工作室) | 用自己的角色照片和錄音，一條龍做 AI 短劇 | 要做 30 秒或 90 秒短劇、建立角色 |
| [colab-film-workflow](#5-colab-film-workflow--colab-ai-電影製作) | 在 Google Colab 上用 MiniMax H3 生成 AI 電影成片 | 何大師給腳本和角色圖，要做出可發佈成片 |
| [human-presence-skill](#6-human-presence-skill--活人感) | 讓生成的角色看起來像活人，會看、會反應、會互動 | 角色看起來太假、太像海報，要加活人感 |

## 1. fuxing-ho-code-film — 程式動畫工作室

- **位置**：[fuxing-ho-code-film](https://github.com/ian09270927/fuxing-ho-code-film)，`skills/fuxing-ho-code-film/SKILL.md`
- **版本**：1.1.1，作者：福星何大師
- **做什麼**：為福星何大師製作指定視覺風格的程式動畫、教學圖解與品牌短片，提供繁中風格選型、品牌配方、配音字幕、MP4 與可修改工程。
- **什麼時候叫它**：做動畫解說、要從 99 種風格選一片、要做品牌短片。純剪片、純文字貼文不用叫它。
- **先做什麼**：開 [風格選片室](https://ian09270927.github.io/fuxing-ho-code-film/) 選風格，或查 99 種風格索引；製作前先讀品牌規範和導演方法。
- **交付**：MP4、封面、字幕、工程、重建方式、來源及檢查紀錄。
- **品牌色**：深寶藍、典雅金、暖白。命理依文化脈絡與個人詮釋說明，不包裝成科學驗證或保證結果。
- **注意**：99 種風格是選型與實作方向，不是 99 個已渲染驗收的模板。

## 2. fuxing-ho-motion-video — 程式影片

- **位置**：[fuxing-ho-video-skills](https://github.com/ian09270927/fuxing-ho-video-skills)，`skills/fuxing-ho-motion-video/SKILL.md`
- **版本**：0.1.0，作者：福星何大師
- **做什麼**：用程式製作福星何大師風格或使用者自訂品牌的圖解、動態文字、片頭與教學影片，交付 MP4 和可修改工程。
- **什麼時候叫它**：要做圖解動畫、動態文字、片頭、旁白教學片。真人表演要另備素材。
- **流程**：先寫製作簡報記錄規格和來源 → 分鏡先寫觀眾理解了什麼 → 畫面與聲音共用時間軸 → 匯出後跑檢查，核對尺寸、時長、fps、影格、音軌及黑幀。
- **環境**：Node 18+、FFmpeg／ffprobe，建議 Node 24。先跑 `node <skill>/scripts/setup.mjs`。
- **注意**：長片上限 20 分鐘；口播先確認原稿與真實時長再安排畫面，不能擅自冒充真人。

## 3. fuxing-ho-web-video — 教學演示網頁

- **位置**：[fuxing-ho-video-skills](https://github.com/ian09270927/fuxing-ho-video-skills)，`skills/fuxing-ho-web-video/SKILL.md`
- **版本**：0.1.0，作者：福星何大師
- **做什麼**：把文章、教材和口播稿做成繁中教學或產品演示網頁，交付可修改 React 工程與錄屏指引。
- **什麼時候叫它**：要做逐步講解、現場演示的網頁，不是一支影片。
- **流程**：讀原始教材 → 整理講稿和章節大綱 → 先做一個完整章節驗證視覺與節奏 → 再擴充 → 跑 build 檢查 → 開瀏覽器檢查實際場景。
- **環境**：Node.js 建議 24 LTS。預設 1920×1080 舞台，寶藍金主題。
- **注意**：先完成不付費的視覺版；需要 TTS 時才另外處理，憑據只放環境變數，不要因為模板有音訊 runner 就自動呼叫付費服務。未錄屏時交付狀態必須寫「網頁演示」，不能宣稱已產生 MP4。

## 4. fuxing-drama-studio — AI 短劇工作室

- **位置**：[fuxing-ai-drama-studio](https://github.com/ian09270927/fuxing-ai-drama-studio)，`.claude/skills/fuxing-drama-studio/SKILL.md`
- **做什麼**：用使用者自己的角色（參考照＋參考音）一條龍做 AI 短劇。建立角色 → 寫劇本 → 首幀 → Colab 上配音 → Colab 上 MiniMax H3 對嘴動態 → 後製交付 1080×1920 直式成片。
- **什麼時候叫它**：使用者說「做一支短劇」「用我的角色做影片」「建立角色」「四幕劇」「用 Colab 生成影片」「一路做到成片」。
- **劇本規格**：30 秒是神話層 × 真相層 × 伏筆回收，約 9 鏡、8 句；90 秒是四幕喜怒哀樂，約 22 鏡、16 句。
- **流程**：先跑 `python studio/doctor.py` 檢查環境 → `new_cast.py` 建立角色 → `new_film.py` 開片訪談 → 寫劇本和 `film.json` → 生成 → 後製。
- **注意**：只用使用者有權利的臉和聲音；每鏡只有一人開口；避開 AI 做不好的東西，例如機械動作、桌面或大頭特寫。使用者說「一路做完」就不要停下來問，只有缺角色照片、錄音、主題與紅線時才問。

## 5. colab-film-workflow — Colab AI 電影製作

- **位置**：小福星工作區限定，尚未公開上架（`colab-film-workflow`，另有一份舊版 `colab_minimax_film`，以本 Skill 為準）
- **版本**：1.0.0
- **做什麼**：在 Google Colab 上部署 MiniMax H3 公開權重模型，實際生成並交付何大師×鳳兒 AI 電影成片。涵蓋環境檢查、測試片、正式分鏡生成、聲音咬字檢查、後製字幕字卡配樂與交付清單。
- **什麼時候叫它**：何大師給腳本和角色資產圖，要做出一支可發佈的成片。先求完整成片，再一步一步修正品質。
- **已驗證**：《火影忍者：老婆，我只遲到了三千年！》60 秒 6 鏡、《X檔案：消失的第13秒》40 秒 4 鏡。
- **GPU 選擇**：優先試 A100（40GB）跑 FP8/BF16 高精度，目標提升畫質；A100 分配失敗、顯存不足或模型不相容，再換回 L4（23GB）跑 INT8。G4/H100 需 Pro+，一般不主動試。
- **流程**：收齊腳本、角色圖、聲音參考 → 查餘額、開 GPU → 5 秒測試片先驗 → 正式分鏡每鏡 10 秒 → 每段 Whisper 檢查對白 → 後製大字幕、字卡、分段配樂 → 交付成片、無字版、SRT、ASS、海報、提示詞 → 關 session、回報用量。
- **鐵律**：不用付費影片生成 API、不用 MiniMax API Key、絕不買運算單位。開 GPU 前先查餘額並回報，用完立刻關。

## 6. human-presence-skill — 活人感

- **位置**：小福星工作區限定，尚未公開上架（`human-presence-skill`）
- **版本**：1.0.0
- **做什麼**：讓生成的角色看起來像活人，會看、會反應、會互動，而不是只有好看、精緻、技術正確。適用實拍、動畫、3D 角色，靜態圖、修圖、影片生成都可用。
- **什麼時候叫它**：只有使用者明確說「用活人感」才啟動。角色看起來太假、太像海報、沒有情緒時用。
- **核心原則**：參考圖優先、只改缺少的部分；先確立人物當下的狀態（注意力、觸發、呼吸、微表情），再按因果鏈演出（刺激 → 注意 → 微表情 → 呼吸／身體反應 → 動作 → 平復），不要無緣無故擺姿勢。
- **注意**：啟動後只做需要的階段；沒有另外授權，不要生圖、生影片、花額度、匯出或發佈。

## 學生怎麼安裝使用

1. **先看這一頁**，想做什麼就找對應的 Skill，看它的位置連結。
2. **到該 Skill 的 repo**，把整個 Skill 資料夾（`SKILL.md` 所在的那一層）複製到你的 AI 助手的 skills 目錄。Claude Code 放在 `~/.claude/skills/`，Muse 放在工作區的 `custom-skills/`。
3. **對 AI 說出觸發句**，例如「用 fuxing-ho-code-film 做一支程式動畫」「用 fuxing-drama-studio 幫我做一支短劇」「用活人感」。
4. **照 Skill 的流程走**，它會告訴你要先給什麼（腳本、角色圖、錄音），做到哪一步要停下來給你看。

## 還沒收進來的 Skill 名稱

`docs/tools.md` 裡還有一份工作區技能名稱對照，列了一些只有名字、還沒確認來源的 Skill：`short-video-scriptwriter`、`shanshiba-drama`、`blender-previs`、`travel-content-factory`、`explainer-video-studio-hant`、`motion-showreel`、`fuxing-ho-video-studio`、`google-flow-short-video`、`fuxing-colab-film`、`rap-battle`、`ai-media-generator`，以及 Higgsfield、ChatCut、ElevenLabs、HyperFrames、Remotion 的外掛技能。這些等確認來源和安裝方式後，再逐一補進這一頁。使用前先核對當次可用清單，服務權限、金鑰及模型需自行管理。

## 維護方式

- 新增 Skill 時，在上面一覽表加一列，再加一節，寫清位置、版本、做什麼、什麼時候叫它、流程、交付、注意。
- Skill 改版時，更新版本號和流程，不要只改標題。
- 只有公開資訊可以寫進來。不要上傳影片、下載包、憑證、私人路徑、學員資料或受限素材。
- 本頁是索引，Skill 的正式內容以各自 repo 的 `SKILL.md` 為準，不要在這裡複製全文，以免兩邊不同步。
