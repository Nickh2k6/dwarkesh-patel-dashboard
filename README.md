# Dwarkesh Patel 影片數據儀表板（PWA）

Dwarkesh Patel YouTube 頻道公開長影片數據儀表板，打包成可安裝的 PWA，
部署在 GitHub Pages：https://nickh2k6.github.io/dwarkesh-patel-dashboard/

## 內容

- 220 支公開長影片（不含 Shorts 與直播），資料擷取於 2026-12-10 11:31（Asia/Taipei）
- KPI、日期／年份／觀看／片長／關鍵字篩選、六分頁圖表、資料表
- 可下載原始 CSV 與篩選後 CSV；原始資料在 `data/dwarkesh_videos.csv`
  （欄位：video_id, title, publish_date, duration_sec, views, likes, comments, url）

## PWA

- `manifest.webmanifest`：App 名稱、圖示、standalone 顯示
- `sw.js`：離線快取（app shell）；更新內容時請同步提高 `CACHE_VERSION`
- 圖示由 GitHub Actions 在部署時產生（`icons/icon-192.png` 等），
  本機可用 `python3 tools_build_pwa.py <匯出的儀表板.html>` 重新產生
  `index.html` 與圖示
- 在支援的瀏覽器開啟固定連結後，點「安裝 App」或瀏覽器選單的
  「安裝應用程式／加入主畫面」即可安裝；安裝後可離線開啟

## 部署

推送到 `main` 後，GitHub Actions（`.github/workflows/deploy-pages.yml`）
會產生圖示並部署到 GitHub Pages。Pages 來源需設為 GitHub Actions。

## 版本紀錄

- v1（2026-12-17）：由 Muse Space「Dwarkesh Patel 影片數據儀表板」
  匯出並打包成 PWA，首次上 GitHub 做版本管理。含 CSV 下載修復版。
