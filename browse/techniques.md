# 技巧收藏

[新增方法](../docs/agents.md) · [目錄](README.md)

候選只供研究。先確認來源和使用條件，再另存試作。

## AI 首尾幀生成轉場

候選 ｜ Luma Dream Machine ｜ 2026-12-16 ｜ [Instagram 創作者（未具名）](https://www.instagram.com/reel/DNluo_YiUlp/) · [資料卡](../collection/ai-frame-morph-transition.json)

命理圖騰切換、外景與教室換場、課程主題跳轉，不需固定機位也能無縫變形。

1. 用 FFmpeg 截取 A 鏡最後一幀與 B 鏡第一幀，當作首尾幀圖片。
2. 把兩幀丟進 Luma Dream Machine，寫提示詞生成中間變形片段。
3. 把生成段剪回時間軸，加速至 250% 並加 Frame Blending 平滑銜接。
4. 檢查變形中段有無人物崩壞或物件錯位，有問題就換提示詞重生。
5. 先做 6 秒短樣，確認轉場不搶走口播重點。

- 驗收　看 6 秒短樣，檢查首尾幀是否對得上、變形中段有無崩壞、加速後是否順滑。
- 權利　依公開 IG 教學整理本例，僅保存連結與摘要，授權待核。
- 紀錄　已核對 IG 來源連結與手法說明，尚未以本片試作。

## 把縮圖移到主畫面再移回

候選 ｜ GSAP Flip ｜ 2026-12-16 ｜ [GSAP](https://gsap.com/docs/v3/Plugins/Flip/) · [資料卡](../collection/gsap-flip-focus.json)

教學影片先列出三張課程卡，再把正在講解的一張移到中央。

1. 給每張卡穩定識別碼，先用 Flip.getState 記錄位置。
2. 把選中的卡移入放大區域，保持同一個元素。
3. 用 Flip.from 從原位置過渡，試作先用 0.45 秒，再讓內容停留兩秒。
4. 回到清單前重新擷取狀態，檢查卡片是否回到原位。

- 驗收　錄下 6 秒，檢查字型載入後有無跳動、重複卡片或字幕遮擋。
- 權利　依公開技術文件整理本例。軟體及素材的使用條件另查原作者。
- 紀錄　已核對官方文件，尚未以本片試作。

## 實拍三招轉場：失焦、甩物、轉頭對位

候選 ｜ 實拍＋FFmpeg ｜ 2026-12-16 ｜ [Instagram 創作者（未具名）](https://www.instagram.com/reel/DagMlVUtlPC/) · [資料卡](../collection/live-action-three-transitions.json)

口播主題切換、命理工具特寫、命理館導覽換場景，三招都不靠後製特效。

1. Focus Pull：第一鏡手動失焦收尾，第二鏡從失焦起拍再對焦，模糊銜接換場。
2. Subject-Whip：俯拍把漫畫書或小物件滑過鏡頭，動態模糊當擦拭轉場，適合強調小物件細節。
3. Head-Turn Match Cut：桌前轉頭與門口轉頭動作對位，轉頭瞬間換地點。
4. 拍攝時固定機位與動作節奏，剪接點對齊動作；Focus Pull 可用 FFmpeg boxblur 關鍵幀加 crossfade 模擬。
5. 先做 6 秒短樣，確認三招各只用一次，不要連續堆疊。

- 驗收　看 6 秒短樣，檢查失焦銜接是否自然、滑動物件有無穿幫、轉頭對位是否在同一節拍。
- 權利　依公開 IG 教學整理本例，僅保存連結與摘要，授權待核。
- 紀錄　已核對 IG 來源連結與手法說明，尚未以本片試作。

## 一個音效三種變形

候選 ｜ FFmpeg ｜ 2026-12-16 ｜ [Instagram 創作者（未具名）](https://www.instagram.com/reel/DES9y-aTlHA/) · [資料卡](../collection/one-sfx-three-ways.json)

所有轉場音效，一個 whoosh 音效當三個用，省音效包、省找音效的時間。

1. 取一個已授權的 whoosh 音效，保留原始檔當對照。
2. 加速變短促 whip，配快速甩鏡；用 FFmpeg atempo 加速並以 aresample 補償音高。
3. 減速拉長成緩慢 whoosh，配慢動作轉場，同樣用 atempo 減速。
4. 反向播放得另一種收尾音效，用 FFmpeg areverse 反向。
5. 變速後把音效對齊轉場切點的波形峰值，再聽一次確認不刺耳。

- 驗收　戴耳機聽三次，檢查加速版是否太尖、減速版是否拖拍、反向版收尾是否自然。
- 權利　依公開 IG 教學整理本例，僅保存連結與摘要，授權待核。
- 紀錄　已核對 IG 來源連結與手法說明，尚未以本片試作。

## 算準轉場後的字幕進場格

候選 ｜ Remotion ｜ 2026-12-16 ｜ [Remotion](https://www.remotion.dev/docs/transitions/transitionseries) · [資料卡](../collection/remotion-overlap.json)

兩段相鄰畫面要重疊淡化，第二句字幕仍須對音。

1. 建立兩段各 90 格的畫面，採用 30 fps。
2. 加入 15 格的重疊轉場。第二段從第 75 格進場，總長為 165 格，以 0 起算。
3. 把第二句字幕對到實際發聲影格，避免把轉場時間扣兩次。

- 驗收　輸出 5.5 秒，逐格比對第 74、75、89、90 格和最後一格，另聽完交接處。
- 權利　依公開技術文件整理本例。軟體及素材的使用條件另查原作者。
- 紀錄　已核對官方文件，尚未以本片試作。

## 比較兩組靜音門檻，標出口播候選剪點

已試作 ｜ FFmpeg silencedetect ｜ 2026-12-16 ｜ [FFmpeg 文件與福星何大師工作區試測](https://ffmpeg.org/ffmpeg-filters.html#silencedetect) · [資料卡](../collection/speech-pause-compare.json)

在剪掉停頓之前，先判斷背景噪音或安靜尾音會不會讓機器誤判。

1. 選擇一段有講話和換氣的原音。先用 8 秒測試，來源命名為 input.mp4。
2. 執行 ffmpeg -hide_banner -nostdin -ss 8 -t 8 -i input.mp4 -vn -af silencedetect=noise=-38dB:d=0.20 -f null -，只讀取偵測紀錄。
3. 把 -38dB 改成 -32dB，再跑一次。記下 silence_start、silence_end 和持續秒數。
4. 將相對秒數加回起點 8 秒以定位原片。對照兩次差異，回聽每段前後各半秒，再決定保留或縮短。

- 驗收　候選區若包含尾音、呼吸、現場回應或教學停頓，先保留。連續兩組都找不到停頓時，檢查背景音，不要整段自動刪除。
- 權利　技術摘要與量測結果。使用自己的口播片段，無須提交原音。
- 紀錄　FFmpeg 8.1.1 在原片第 8–16 秒試測。-38 dB 無候選，-32 dB 找到相對 1.211–2.004 秒，約 0.794 秒。只驗證偵測，人工聽校 not_run，未執行剪除。

## 用講話音量帶動配樂降低

候選 ｜ FFmpeg ｜ 2026-12-16 ｜ [FFmpeg](https://ffmpeg.org/ffmpeg-filters.html#sidechaincompress) · [資料卡](../collection/voice-ducking.json)

希望保留講師自然語氣，並讓空白處的音樂柔和回升。

1. 取已授權的 8 秒人聲與背景音樂，在說話前後各留一段空白。
2. 把人聲分成控制與直出兩路，音樂作為 sidechaincompress 第一輸入，控制路作第二輸入。
3. 把壓低後的音樂與直出人聲混合，比較不同回復時間，保留未壓縮對照。

- 驗收　耳機和手機各聽一次，檢查首字、句尾、抽吸感、響度與削波。
- 權利　依公開技術文件整理本例。軟體及素材的使用條件另查原作者。
- 紀錄　已核對官方文件，尚未以本片試作。
