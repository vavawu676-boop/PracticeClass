# PracticeClass｜全端開發與網頁實作學習作品集

以實際程式練習與功能實作為主的開發作品集，記錄從 HTML、CSS、JavaScript、Vue 3 到 Python Flask、SQLite 的學習歷程。

Repository 收錄前端網頁設計、CRUD 練習、Vue.js 互動應用，以及 Flask 會員管理 API，透過不同練習逐步累積前後端整合與資料庫操作經驗。

## Tech Stack

### Frontend
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Vue.js](https://img.shields.io/badge/Vue.js-4FC08D?style=for-the-badge&logo=vuedotjs&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)
![jQuery](https://img.shields.io/badge/jQuery-0769AD?style=for-the-badge&logo=jquery&logoColor=white)
![Axios](https://img.shields.io/badge/Axios-5A29E4?style=for-the-badge&logo=axios&logoColor=white)

### Backend
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)

### Database
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

### Libraries & Tools
![SweetAlert2](https://img.shields.io/badge/SweetAlert2-7066E0?style=for-the-badge&logo=javascript&logoColor=white)
![Flask-CORS](https://img.shields.io/badge/Flask--CORS-000000?style=for-the-badge)
![Werkzeug](https://img.shields.io/badge/Werkzeug-000000?style=for-the-badge)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)


## 專案量化總覽

| 指標 | 數量 | 說明 |
|---|---:|---|
| 主要專案分類 | 3 類 | 後端 API、Vue.js、前端網頁 |
| HTML 練習檔案 | 19 個 | Repository 根目錄統計 |
| 首頁展示作品 | 7 個 | `index.html` 動態統計 |
| Flask API 路由 | 10 個 | 包含 1 個資訊驗證路由 |
| 會員角色 | 2 種 | Admin、Member |
| Vue.js 練習檔案 | 5 個 | 入門、Todo、會員系統、點餐 |
| CRUD 練習檔案 | 4 個 | C / R 與 Flask 練習 |
| SQLite 資料庫 | 1 個 | `member.db` |


---

## 1. Flask SQLite 會員管理 API

**專案分類：** 後端開發｜RESTful API｜資料庫操作｜會員身分驗證

### 技術使用

- Python
- Flask
- SQLite
- Flask-CORS
- Werkzeug Security
- UUID
- JSON

### 專案說明

使用 Flask 建立會員管理 API，透過 SQLite 儲存會員資料，實作會員註冊、登入、登出、Token 驗證、會員資料查詢與修改等功能。

透過 Admin 與 Member 兩種角色進行權限判斷，練習後端 API 設計、資料庫 CRUD 操作及前後端資料交換。

### 已實作功能

| 功能 | HTTP Method | API 路徑 | 說明 |
|---|---|---|---|
| API 資訊驗證 | GET | `/info` | 驗證 Token 並回傳會員資訊 |
| 會員註冊 | POST | `/member` | 建立一般會員 |
| 會員登入 | POST | `/member/login` | 驗證帳號密碼並產生 Token |
| 會員登出 | POST | `/member/logout` | 清除資料庫中的 Token |
| Token 驗證 | GET | `/member/checktoken` | 確認登入狀態 |
| 查詢全部會員 | GET | `/member` | 僅限 Admin |
| 查詢單一會員 | GET | `/member/<id>` | 本人或 Admin |
| 修改會員資料 | PATCH | `/member/<id>` | 修改 Email |
| 修改會員密碼 | PATCH | `/member/password/<id>` | 修改本人密碼 |
| 刪除會員 | DELETE | `/member/<id>` | 本人或 Admin，並保護預設管理員 |

### 後端技術重點

1. **資料庫操作**
   - 使用 SQLite 建立 `users` 資料表。
   - 使用 SQL 新增、查詢、修改及刪除會員資料。
   - 使用參數化 SQL 傳遞查詢條件。

2. **密碼安全**
   - 使用 Werkzeug `generate_password_hash()` 進行密碼雜湊。
   - 使用 `check_password_hash()` 驗證登入密碼。
   - 不以明文方式儲存會員密碼。

3. **Token 身分驗證**
   - 使用 UUID 產生登入 Token。
   - 將 Token 儲存於資料庫。
   - 透過 HTTP Header 傳送 `Auth-Token`。
   - 登出時清除資料庫中的 Token。

4. **會員權限管理**
   - Admin：管理員。
   - Member：一般會員。
   - 依據登入身分與會員角色限制 API 操作。

5. **資料驗證與錯誤處理**
   - JSON 格式檢查。
   - 必填欄位與資料型態檢查。
   - 重複帳號檢查。
   - 使用 HTTP 狀態碼回應錯誤。

### 量化成果

| 量化項目 | 實作數量 |
|---|---:|
| 啟用中的 API 路由 | 10 個 |
| 會員角色 | 2 種 |
| SQLite 資料表 | 1 張 |
| Token 驗證機制 | 1 套 |
| 會員 CRUD 操作類型 | 4 類 |

### 資料庫結構

資料表：`users`

| 欄位 | 型態 | 說明 |
|---|---|---|
| id | INTEGER | 會員主鍵 |
| username | TEXT | 會員帳號 |
| password | TEXT | 雜湊後的密碼 |
| email | TEXT | 電子郵件 |
| auth_token | TEXT | 登入 Token |
| role | TEXT | 會員角色 |
| created_at | DATETIME | 建立時間 |

### 專案檔案

```text
20261203-SQLite-role會員等級API/
├── app.py
├── flask_member_api.pdf
└── member.db
```

### 目前實作範圍與限制

- 會員等級修改 API 尚未啟用，目前程式碼仍為註解狀態。
- Token 尚未實作有效期限機制。
- 程式目前使用預設管理員帳號 `admin / admin`，僅供練習環境使用。
- Flask 啟動設定仍使用 `debug=True`，不適合直接用於正式公開部署。
- CORS 目前僅允許指定的本機前端來源。

---

## 2. Vue.js Todo 與會員登入整合

**專案分類：** 前端開發｜Vue 3｜資料綁定｜API 串接｜會員驗證

### 技術使用

- Vue 3
- JavaScript
- HTML5
- CSS3
- Bootstrap
- Axios
- SweetAlert2
- Cookie
- localStorage

### 專案說明

使用 Vue 3 建立 Todo 待辦事項管理介面，練習資料綁定、事件處理、Computed、Watch 及動態畫面更新。

進一步串接 Flask 會員 API，讓前端可以執行會員登入、Token 保存、登入狀態驗證與登出操作。

### 已實作功能

| 功能 | 說明 |
|---|---|
| 新增待辦事項 | 輸入內容並新增項目 |
| 刪除待辦事項 | 移除指定項目 |
| 清空待辦事項 | 一次清除全部項目 |
| 完成狀態切換 | 使用 Checkbox 切換完成狀態 |
| 編輯待辦事項 | 雙擊項目進入編輯 |
| Enter 儲存 | 確認編輯內容 |
| Esc 取消 | 取消目前編輯 |
| 任務數量統計 | 計算未完成項目數量 |
| 會員登入 | 呼叫 Flask 登入 API |
| 登入狀態驗證 | 透過 Token 確認登入狀態 |
| 會員登出 | 清除前端與後端登入資訊 |

### Todo 篩選模式

| 模式 | 功能 |
|---|---|
| All | 顯示全部項目 |
| Active | 顯示未完成項目 |
| Completed | 顯示已完成項目 |

### 前後端整合流程

1. 使用者輸入帳號及密碼。
2. Vue 透過 Axios 呼叫 Flask 登入 API。
3. Flask 驗證帳號密碼。
4. 後端產生 UUID Token 並回傳會員資訊。
5. 前端保存 Token 至 Cookie 與 localStorage。
6. 網頁重新載入時，前端呼叫 Token 驗證 API。
7. 驗證成功後恢復會員登入狀態。
8. 使用者登出時，前後端同步清除登入資訊。

### 量化成果

| 量化項目 | 數量 |
|---|---:|
| Todo 互動操作 | 7 類 |
| Todo 篩選模式 | 3 種 |
| 瀏覽器端 Token 保存方式 | 2 種 |
| 會員登入與 Token 驗證 API 串接 | 2 支 |

### 專案檔案

```text
20261210-vuejs todos 會員系統練習.html
```

### 目前實作範圍與限制

- Todo 資料目前存放於 Vue 前端陣列，尚未實作 Todo 資料庫持久化。
- 會員登入與 Token 驗證依賴 Flask API 正常啟動。
- Cookie 與 localStorage 用於瀏覽器端登入資訊保存，不代表已實作完整的正式環境身分驗證安全架構。

---

## 3. 前端網頁設計與學習作品集

**專案分類：** 前端網頁開發｜RWD｜UI 設計｜表單互動｜Vue.js

### 技術使用

- HTML5
- CSS3
- JavaScript
- jQuery
- Bootstrap 5
- JSON
- Flexbox
- Vue 3

### 專案說明

透過不同主題的網頁練習，累積 HTML 結構設計、CSS 版面配置、JavaScript 互動、Bootstrap 元件使用及響應式網頁設計經驗。

作品涵蓋個人履歷、課程報名、CRUD 前端練習、Vue.js 點餐介面及 Todo 管理系統。

### 主要作品分類

| 分類 | 檔案數 | 練習內容 |
|---|---:|---|
| HTML / CSS / JSON | 4 個 | 網頁結構、樣式及 JSON |
| CRUD 後端練習 | 4 個 | Create、Read 與 Flask API 練習 |
| Vue.js 練習 | 5 個 | Vue 入門、Todo、會員系統及點餐 |
| 課程報名與表單 | 3 個 | 報名表及不同 UI 版本 |
| 個人履歷與首頁 | 2 個 | 學習歷程首頁、SPA 個人履歷 |
| 其他網頁練習 | 1 個 | 日系木頭風格網頁 |

以上分類以主要練習方向整理，個別檔案的技術內容可能有所重疊。

### 主要實作內容

1. **網頁結構與版面設計**
   - HTML 語意化結構。
   - CSS 排版與樣式設定。
   - Flexbox 版面配置。
   - Bootstrap 導覽列、卡片及表單元件。

2. **表單互動**
   - 表單欄位驗證。
   - 使用者輸入資料檢查。
   - 表單資料預覽。
   - localStorage 草稿保存與還原。

3. **JavaScript 互動**
   - 事件監聽。
   - DOM 操作。
   - 條件判斷。
   - 動態內容更新。

4. **Vue.js 練習**
   - Vue 3 資料綁定。
   - v-model 表單輸入。
   - 事件處理。
   - 動態清單與篩選。
   - Axios API 串接。

5. **SPA 個人履歷**
   - 一頁式網頁版面。
   - 多區段內容安排。
   - 個人資料與作品展示。

### 量化成果

| 量化項目 | 數量 |
|---|---:|
| Repository 根目錄 HTML 檔案 | 19 個 |
| 首頁展示作品 | 7 個 |
| CRUD 練習檔案 | 4 個 |
| Vue.js 練習檔案 | 5 個 |
| 課程報名與表單相關檔案 | 3 個 |
| 個人履歷與首頁檔案 | 2 個 |

### 學習歷程首頁

首頁使用 JavaScript 自動計算作品卡片數量，集中展示 7 個主要練習作品。

入口檔案：

```text
index.html
```

GitHub Pages：

https://vavawu676-boop.github.io/PracticeClass/

---

## 技術能力整理

| 技術領域 | 使用技術 | 實作方向 |
|---|---|---|
| 前端結構 | HTML5 | 網頁結構與表單 |
| 前端樣式 | CSS3、Bootstrap 5 | RWD、元件與版面 |
| 前端程式 | JavaScript、jQuery | 事件、DOM、資料處理 |
| 前端框架 | Vue 3 | 資料綁定、互動介面 |
| API 串接 | Axios、JSON | 前後端資料交換 |
| 後端開發 | Python、Flask | RESTful API |
| 資料庫 | SQLite | 會員資料 CRUD |
| 身分驗證 | UUID、Werkzeug | Token 與密碼雜湊 |
| 版本控制 | Git、GitHub | 版本管理與程式碼同步 |

---

## 專案架構

```text
PracticeClass/
│
├── 20261203-SQLite-role會員等級API/
│   ├── app.py
│   ├── flask_member_api.pdf
│   └── member.db
│
├── css/
├── images/
├── js/
├── webfonts/
│
├── 台灣縣市爬蟲-github/
│
├── index.html
├── 0930java-json.html
├── 20260922-1.html
├── 20260923.html
├── 20261001-BootStrap.html
│
├── 20261126-CRUD後端練習 - C -AI生成.HTML
├── 20261126-CRUD後端練習 - R -AI生成.HTML
├── 20261127-CRUD後端練習 - C -AI生成-FLASK USE.HTML
├── 20261127-CRUD後端練習 - R -AI生成-FLASK USE.HTML
│
├── 20261209 - Vuejs點餐範例.html
├── 20261209-Vuejs入門練習.html
├── 20261210-vuejs todos 會員系統練習.html
├── 20261210-vuejs todos練習.html
├── 20261210-vuejs點餐-AI生成.html
│
├── AI課程報名網站.html
├── AI課程報名網站_未來科技版.html
├── 報名表.html
├── SPA個人網站履歷-2.html
├── 日系木頭.html
│
└── README.md
```

---

## Flask API 執行方式

### 1. 進入 API 專案資料夾

```bash
cd 20261203-SQLite-role會員等級API
```

### 2. 建立 Python 虛擬環境

```bash
python -m venv venv
```

### 3. 啟動虛擬環境

Windows PowerShell：

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. 安裝套件

```bash
pip install Flask Flask-CORS
```

### 5. 啟動 Flask

```bash
python app.py
```

預設執行位置：

```text
http://127.0.0.1:8010
```

程式會透過 `init_db()` 建立資料表，並檢查預設管理員是否存在。

### 6. 前端測試

使用 VS Code Live Server 開啟前端網頁，並使用程式設定的來源：

```text
http://127.0.0.1:5500
```

---

## 目前待改善項目 Roadmap

| 項目 | 狀態 | 後續方向 |
|---|---|---|
| Flask 會員 API | 已實作 | 持續改善錯誤處理與安全性 |
| 會員角色管理 | 部分實作 | 啟用並測試角色修改 API |
| Token 驗證 | 已實作 | 增加 Token 有效期限與管理 |
| Vue 會員登入 | 已實作 | 改善登入狀態管理 |
| Todo 管理 | 已實作前端功能 | 評估串接資料庫保存 |
| 前端作品整理 | 持續累積 | 補充作品說明與畫面截圖 |
| API 文件 | 已提供 PDF | 持續補充 API 規格與錯誤碼 |
| 自動化測試 | 尚待建立 | 建立 API 測試案例 |

---

## 開發原則

- 以實際程式碼與可驗證功能作為專案介紹依據。
- 區分已實作、部分實作及尚未完成的功能。
- 不以練習成果宣稱正式商業系統或正式上線服務。
- 持續整理程式碼、文件與 Git 版本紀錄。

## Repository

GitHub：

https://github.com/vavawu676-boop/PracticeClass

GitHub Pages：

https://vavawu676-boop.github.io/PracticeClass/
