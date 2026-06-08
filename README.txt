#  Book Tracker

Flaskで作成した読書管理アプリです。  
本の登録・管理を行い、読書状況を視覚的に整理できるWebアプリケーションです。

---

##  アプリ概要
本を「読みたい」「未読」「読書中」「読了」のステータスで管理し、  
効率的に読書状況を把握できるように設計しました。

---

##  主な機能

-  本の登録（タイトル・著者など）
-  ステータス管理
  - 読みたい
  - 未読（購入済）
  - 読書中
  - 読了
-  フィルタ機能（未読のみ / 読了のみ など）
- ↕ ソート機能
  - あいうえお順
  - 登録順
  - ステータス順
-  メモ機能
-  編集・削除機能
-  リストの表示・非表示切り替え

---

## 🛠 使用技術

- **Backend**
  - Python (Flask)
  - SQLAlchemy
  - SQLite

- **Frontend**
  - HTML
  - CSS
  - JavaScript

---
git clone https://github.com/Y-Sasaki213/Book_Tracker.git
cd Book_Tracker
pip install -r requirements.txt
python app.py
