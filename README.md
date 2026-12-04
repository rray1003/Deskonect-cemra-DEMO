# Deskonect Camera DEMO

**StarDesk 功能提案 / Feature proposal · Windows webcam host · Windows & Android viewers · Alpha research preview**

[English overview](docs/ENGLISH.md) · [技術架構](docs/ARCHITECTURE.md) · [已知缺點與驗證](docs/LIMITATIONS.md) · [實機驗收指南](docs/VALIDATION.md)

## 提案：遠端攝影機與數位夜視

讓使用者在 StarDesk 裝置清單中，除了遠端桌面外，也能透過 Windows 電腦或 Android 手機觀看已明確授權的 Windows 電腦攝影機，例如查看自己的工作空間、設備或遠端工作環境。光線不足時可切換微光全彩、黑白或綠色數位夜視。應保留清楚的啟用狀態、撤銷授權與停止觀看方式。

這是獨立的 StarDesk 賞金計畫功能提案，並非官方產品、合作公告或可直接安裝的完整串流應用程式。本 DEMO 只展示部分影像處理概念；完整 Windows 攝影機主機、Windows 觀看端及 Android 手機觀看端的相關 P2P 實作仍保留於私人 Deskonect 原始碼庫。

## 分享範圍

| 攝影機來源 | 觀看裝置 | 分享 |
|---|---|---|
| Windows 電腦 | Windows 電腦 | 包含 |
| Windows 電腦 | Android 手機 | 包含 |
| Android 手機 | 任何裝置 | 不包含 |

手機僅作為 Windows 攝影機的觀看端，可接收影像並操作已授權的 Windows 夜視模式。**不提供手機攝影機擷取或分享、手機螢幕擷取或分享、手機被遠端觀看或控制，以及任何讓手機成為被觀看主機的功能。** 未實作或驗證 iOS 觀看端，不列入提案。

## 實際已開發的內容

| 功能 | 已有實作 | 驗證界線 |
|---|---|---|
| Windows 攝影機串流 | Python、OpenCV、aiortc/WebRTC 主機與觀看端 | 原專案記錄一組 Android 16 / 4G+ 至 Windows 的跨網成功案例；不是 Windows-to-Windows 實測證明 |
| Android 手機觀看 Windows 攝影機 | Android WebRTC 觀看端，接收 Windows 主機的影像；經授權控制主機數位夜視 | 歷史文件記錄 Android 16／4G+ 的一組跨網直連成功；最新版本及更多網路仍待驗收 |
| 跨網 P2P | ICE/STUN 優先直連，選配 TURN | 不保證所有 NAT；雙 Windows 與最新 Android 觀看端的完整驗收待完成 |
| 背景接聽及按需擷取 | 經授權，Windows 登入後由背景代理接聽，有有效觀看需求才開鏡頭 | 登入前、睡眠、復原與不同硬體尚待完整驗收 |
| 自適應畫質 | 根據網路統計調整輸出大小 | 無正式 FPS、延遲、CPU 效能基準 |
| 數位夜視 | 關閉、自動微光、微光全彩、黑白、綠色 | 非紅外線夜視，實機效果依鏡頭而異 |
| 曝光輔助 | 相容 Windows 驅動上嘗試調整曝光並回復原設定 | 不保證驅動相容 |
| 影像診斷 | 本機原始/處理影格、曝光與 FPS 記錄 | 尚無本 DEMO 的實機素材 |

2026-12-04 查核來源：原私人專案 README 記錄最新公開版本為 0.3.4-alpha.100，本機雙平台建置及自動檢查通過；實體 Android／HyperOS、跨網媒體及原地升級仍未驗收。歷史 Android 跨網成功案例不代表 Build 100 已通過跨網實測。以上為原始碼與歷史紀錄查核，不代表本次重新完成硬體測試。

## 優點

- Windows 與 Android 手機皆可作為觀看端，手機不需要分享自身鏡頭或螢幕即可觀看已授權的電腦攝影機。
- 普通 Windows 攝影機即可使用軟體低光增強，不強制購買紅外線設備或使用付費 AI API。
- 媒體優先在端點之間直接傳輸，雲端信令不承載影音；若使用 TURN 則由中繼傳輸。
- 背景接聽與按需開鏡頭，可減少無人觀看時的攝影機工作負載（尚無量化省電結果）。
- 微光全彩設計兼顧亮度、色度、細節與運動時的穩定性。
- 串流與影像增強可獨立評估整合，不必採用原專案帳號系統或介面。

## 公開 DEMO：可重現的合成影像示範

![Synthetic input and simplified color, mono and green processing — not webcam footage](demo/synthetic-preview.svg)

*合成測試圖的低解析度、量化色彩預覽；原始完整解析度可用下方指令重現。*

公開程式 [demo/lowlight_demo.py](demo/lowlight_demo.py) 為獨立撰寫的簡化概念範例，展示 Gamma、CLAHE、空間降噪及色彩模式。生成的比較圖使用合成場景，**非攝影機實拍、非完整 Deskonect 演算法輸出，不證明跨網、實機畫質或即時效能**。

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python demo/lowlight_demo.py --output demo/synthetic-comparison.png
.\.venv\Scripts\python -m pytest -q
```

需要 Python 3.11+。範例本身不連網、不開鏡頭、不讀取帳號憑證、不安裝背景服務。既有 DEMO 在本機重新執行 12 項單元測試全部通過，與原產品實機驗收不同。

## 已知缺點（重要）

原專案連線建立速度偏慢（開發者觀察，無標準化秒數）；ICE gathering、信令往返及攝影機初始化為待量測的可能因素。部分 NAT/CGNAT/防火牆無法直連。重連、長時間穩定度、多觀看者、高解析度效能、低光雜訊、色偏、模糊與曝光驅動相容性仍待驗證或優化。沒有可用光線時不能恢復不存在的影像資訊。詳見 [LIMITATIONS](docs/LIMITATIONS.md)。

## 私人技術資源與聯繫

若 StarDesk 產品或研發團隊有興趣，歡迎回覆收到本提案的原始電子郵件。開發者願意免費提供完整的相關 Windows 攝影機主機、Windows 與 Android 觀看端（僅觀看電腦攝影機）的 P2P 串流及夜視原始碼、技術文件與整合討論，並透過私人 GitHub 授權指定研發帳號存取；商業使用與再散布條款另行確認。

公開 DEMO 不含完整 Windows 或 Android 串流程式；日後私人分享也只提供上述 Windows 攝影機主機與 Windows／Android 觀看端相關模組，不提供任何手機被觀看或被控功能。遠端桌面、鍵鼠控制、檔案傳輸、私人 Firebase 設定、憑證、私鑰及不相關模組均不公開。未授予完整私有專案再散布權利。StarDesk 名稱僅用於說明提案對象，並未聲稱官方採納或取得賞金。
