# 技術架構（原始專案概述，不是此 DEMO 的實作）

```mermaid
flowchart LR
  V[授權 Windows 或 Android 觀看端] <-->|短效 SDP / ICE 信令| S[身分驗證與信令服務]
  S <-->|短效信令| H[Windows 攝影機主機]
  H --> A[本機攝影機擷取]
  A --> N[曝光輔助與數位夜視處理]
  N --> E[WebRTC 編碼與傳輸]
  E -->|DTLS-SRTP / 優先直接連線| V
```

Windows 主機與觀看端原始碼使用 Python 3.11+、aiortc、OpenCV、PyAV，以及 Firebase 信令相關元件。ICE/STUN 嘗試穿透 NAT，選配 TURN 僅在另行設定時使用；中繼不是 P2P，無法保證零成本或所有網路可用。原專案以 Ed25519 簽署短效連線邀請，主機驗證裝置、公鑰、到期及授權後才接受；Windows 金鑰保存使用 DPAPI；Android 觀看端使用平台加密儲存。Android 觀看端透過 Flutter/WebRTC 接收 Windows 攝影機影像，經授權的 WebRTC 資料通道可切換 Windows 主機的夜視模式，影像增強由 Windows 主機處理。手機不擷取或傳送自身攝影機或螢幕畫面，也不作為被觀看或被控主機（本提案範圍）。既有同帳號自動信任模式仍存在帳號遭入侵的風險，商業整合應採更嚴格的逐裝置授權、可見狀態及撤銷流程。

## Windows 微光影像處理

原專案預設使用 OpenCV 傳統影像處理（legacy），包含 YCrCb 亮度與色度分離、Non-Local Means 降噪、運動遮罩控制的時域平滑、Gamma / CLAHE 提亮與高光保護。選配 Starlight 與本機 ONNX IAT 路徑屬實驗性，並非預設，未宣稱硬體驗收。主機端支援 off/auto/color/mono/green 五種模式。曝光輔助僅於支援且可判讀設定的 Windows 驅動嘗試改變曝光，並在停止或失敗時回復；不保證每台鏡頭支援。

本公開範例只展示簡單 Gamma、CLAHE 與空間降噪，不包含完整時域處理、曝光控制、攝影機讀取或網路傳輸。完整 Windows 主機、Windows 與 Android 觀看端的相關原始碼可於私人技術交流階段提供。公開範例並未包含可執行的 Android 觀看端；私人分享前需獨立抽取觀看模組、移除手機擷取／分享／被控程式與私人設定，並進行建置及安全驗收。

## 整合方向

建議 StarDesk 沿用自身經審查的身分驗證、信令與傳輸架構，評估以獨立攝影機媒體軌及本機低光處理管線加入功能。保留作業系統權限、攝影機啟用指示、明確使用者授權及可撤銷機制。串流與低光演算法分離，以便單獨評估效能和品質。
