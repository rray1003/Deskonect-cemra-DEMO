# Windows 攝影機與 Windows／Android 觀看端實機驗收指南 / Hardware validation plan

本文件為待執行測試，不是成功報告。只使用自己的設備與明確同意的場景；勿拍攝私人資訊。公開展示前逐格檢查影片、遮蔽登入資料、IP、裝置識別碼及人臉。請勿使用合成圖假冒實拍。

## Windows ↔ Windows 跨網

- 兩台 Windows 使用不同的 Internet 連線（例如固定網路與另一個 ISP 的手機熱點），確認非同一 LAN。
- 在主專案的已授權攝影機功能開始測試；不需要為展示降低安全設定或公開連接埠。
- 記錄觀看按下到首幀的時間；如果可取得 ICE 統計，確認選中候選類型不是 relay 且兩端直接通訊才標為 P2P。失敗也須記錄。
- 重複至少十次，列出成功數、失敗原因、首幀時間中位數及範圍；記錄版本、攝影機、解析度與網路類型。
- 測試使用者主動停止觀看、撤銷授權、斷線及網路恢復，確認不再觀看時釋放攝影機。不要宣稱未測功能通過。

## Android 手機觀看 Windows 攝影機（手機僅觀看端）

- Windows 主機與 Android 手機使用不同 Internet 連線，分別測 Wi-Fi、4G 或 5G；記錄版本及網路環境，依上述首幀與 ICE 統計方式驗收。
- 手機從已授權裝置清單選取 Windows 攝影機，確認正常接收影像，切換關閉、自動微光、微光全彩、黑白及綠色夜視，確認 Windows 主機進行影像處理。
- 測試主動結束觀看、切網重連、撤銷授權、長時間觀看的 FPS、耗電與發熱；確認沒有觀看者時 Windows 主機釋放攝影機。
- 對未來獨立的觀看端交付包檢查程式、依賴及 Android manifest；確認不含手機攝影機擷取或分享、螢幕擷取或分享、手機被觀看或被控功能，不要求這些功能所需的不必要權限。
- 歷史文件記錄 Android 16／4G+ 成功一例；本次及 Build 100 尚未重新完成這些實機測試。

## 夜視 A/B

- 同一設備、場景與光線，先錄原始影像，再切換自動微光、微光全彩、黑白及綠色夜視；有原始與處理配對影格時優先使用配對資料。
- 比較暗部、亮部、色彩、移動物體、雜訊、FPS 與 CPU；有照度計時記錄 lux，沒有則只描述場景，勿估造數值。
- 可使用原專案本機影像診斷工具；只公開經審查的素材。合成圖只作概念示意。

| 指標 | 目前結果 |
|---|---|
| Windows-to-Windows 跨網成功率 | 尚未量測 |
| Android 手機觀看 Windows 跨網 | 歷史成功一例；最新 Build 100 尚未重新驗收 |
| 首幀時間 | 尚未量測；開發者觀察連線較慢 |
| 實機夜視 A/B | 尚未提供經授權素材 |
| CPU、FPS、功耗 | 尚無標準化量測 |

English: Record separate-network Windows-to-Windows and Android-viewer-to-Windows-webcam connection attempts, first-frame time and selected ICE candidate type. Record actual low-light A/B footage under the same scene and illumination, CPU/FPS, disconnect/revocation and camera release. The Android client is viewer-only; exclude all mobile capture, hosting and remote-control functionality. Historical Android success is documented, but no new hardware test results have been filled in because these tests have not been performed here.
