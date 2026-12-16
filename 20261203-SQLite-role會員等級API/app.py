from flask import Flask, jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash
from flask_cors import CORS
import sqlite3
import uuid

# generate_password_hash:雜湊函數，讓密碼加密不會顯示
# check_password_hash:比對密碼是否正確


app = Flask(__name__)

# 啟用 CORS，允許 Vue 前端呼叫會員 API
CORS(app, resources={r"/member/*": {"origins": "http://127.0.0.1:5500"}})


# 自動建立資料庫
def init_db():
    conn = sqlite3.connect("member.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            email TEXT NOT NULL,
            auth_token TEXT,
            role TEXT NOT NULL DEFAULT "member",
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    # 檢查預設管理員是否存在，搜尋表單中是否有admin的會員資料存在
    cursor.execute("SELECT id FROM users WHERE username = ?", ("admin",))
    row = cursor.fetchone()

    # 如果沒有admin存在就建立一個新的。
    if row is None:
        # 新增 admin/admin   role:admin
        username = "admin"
        password = "admin"
        email = "admin@admin.com"
        role = "admin"

        hashed_password = generate_password_hash(password)

        cursor.execute(
            "INSERT INTO users(username,password,email,role) VALUES(?,?,?,?)",
            (username, hashed_password, email, role),
        )
        print("預設管理員建立成功")
    else:
        print("預設管理員已存在，不重複建立")

    conn.commit()
    conn.close()


# 驗證auth_token (專門給API 呼叫用的 跟驗證登入不同功能)
def check_auth_token():
    # 從Header中取得auth_token
    auth_token = request.headers.get("Auth_Token")

    if not auth_token:
        return None

    # 查詢該筆auth_token對應到的會員 查看會員id資料跟會員等級role
    conn = sqlite3.connect("member.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id,username,email,role FROM users WHERE auth_token =?", (auth_token,)
    )
    row = cursor.fetchone()
    conn.close()

    if row is None:
        return None

    user = {"id": row[0], "username": row[1], "email": row[2], "role": row[3]}
    return user


# API 測試維修孔 確認後台API順利啟動
@app.route("/info")
def info():
    # 身分驗證
    login_user = check_auth_token()
    if login_user is None:
        return jsonify({"error": "請先登入會員!!"})

    return jsonify(
        {"message": "後台API順利跑起來啦~出錯可以推給前端了!!", "user": login_user}
    )


# 註冊新會員 API /member POST
@app.route("/member", methods=["POST"])
def member_add():
    try:
        data = request.get_json()
        if not isinstance(data, dict):
            raise ValueError
    except Exception:
        return jsonify({"error": "請傳送JSON格式的資料"}), 400

    username = data.get("username")
    password = data.get("password")
    email = data.get("email")

    # 檢查必填欄位 username password email 不得為空值
    if not isinstance(username, str):
        return jsonify({"error": "username必須為文字格式"}), 400

    if not isinstance(password, str):
        return jsonify({"error": "password必須為文字格式"}), 400

    # 可以補email的正規表達式
    if not isinstance(email, str):
        return jsonify({"error": "email必須為文字格式"}), 400
    if not username.strip() or not password.strip() or not email.strip():
        return jsonify({"error": "username、password、email皆為必填欄位"}), 400

    conn = sqlite3.connect("member.db")
    cursor = conn.cursor()

    # 檢查帳號是否已經存在
    # 1. 解釋什麼是SQL injection
    # 2. 專案用在哪裡解決與防止這個攻擊?

    cursor.execute("SELECT username FROM users WHERE username=?", (username,))
    existing_username = cursor.fetchone()
    if existing_username:
        conn.close()
        return jsonify({"error": "此帳號已經存在!!"}), 409

    # 密碼雜湊(hash) 讓密碼產生亂碼
    hashed_password = generate_password_hash(password)

    # 新增資料到資料庫
    cursor.execute(
        "INSERT INTO users (username,password,email) VALUES(?,?,?)",
        (username, hashed_password, email),
    )
    conn.commit()
    conn.close()

    return (
        jsonify({"message": "會員註冊成功!!!", "username": username, "role": "member"}),
        201,
    )


# 登入會員 API /member/id "R"->SELETE
@app.route("/member/login", methods=["POST"])
def memeber_login():
    try:
        data = request.get_json()
        if not isinstance(data, dict):
            raise ValueError
    except Exception:
        return jsonify({"error": "請傳送JSON格式的資料"}), 400
    username = data.get("username")
    password = data.get("password")

    if username is not None and not isinstance(username, str):
        return jsonify({"error": "username必須為文字格式"}), 400
    if password is not None and not isinstance(password, str):
        return jsonify({"error": "password必須為文字格式"}), 400

    # 先查詢帳號是否存在，再比對密碼!
    conn = sqlite3.connect("member.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id,username,password,email,role,datetime(created_at, '+8 hours') AS create_at FROM users WHERE username=?",
        (username,),
    )
    row = cursor.fetchone()

    if row is None:
        conn.close()
        return jsonify({"error": "帳號密碼錯誤!!"}), 400

    # 再比對密碼
    # check_password_hash(加密過的密碼,使用者輸入的密碼)
    if not check_password_hash(row[2], password):
        conn.close()
        return jsonify({"error": "帳號密碼錯誤!!"}), 400

    # 產生Auth_Token 簽證
    auth_token = uuid.uuid4().hex

    # 將Auth_Token更新至資料庫
    cursor.execute(
        "UPDATE users SET auth_token = ? WHERE id = ? ", (auth_token, row[0])
    )
    conn.commit()
    conn.close()
    # password:row[2]
    user = {
        "id": row[0],
        "username": row[1],
        "email": row[3],
        "role": row[4],
        "created_at": row[5],
        "auth_token": auth_token,
    }
    return jsonify({"message": "登入成功!", "user": user})


# 登出會員 API  /member/logout   POST
@app.route("/member/logout", methods=["POST"])
def member_logout():
    # 身分驗證
    login_user = check_auth_token()

    # 如果auth_token為空值(代表尚未登入)，回復"請登入會員"
    if login_user is None:
        return jsonify({"error": "請先登入會員!!!"}), 401

    conn = sqlite3.connect("member.db")
    cursor = conn.cursor()

    # 將目前已登入會員的 auth_Token 更改設定為NULL
    cursor.execute(
        "UPDATE users SET auth_token = NULL WHERE id = ?", (login_user["id"],)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "會員已登出!!"})


# 驗證登入會員 API 狀態  /member/checktoken  GET (這隻API專門給前端測試用的)
@app.route("/member/checktoken", methods=["GET"])
def member_checktoken():
    # 身分驗證
    login_user = check_auth_token()

    # 如果auth_token為空值(代表尚未登入)，回復"請登入會員"
    if login_user is None:
        return jsonify({"error": "會員 API 尚未登入，請重新登入!!"}), 401

    return jsonify({"message": "登入狀態成功", "user": login_user})


# 查詢所有會員 API /member GET (僅限 "admin" 才能查詢所有資料)
@app.route("/member", methods=["GET"])
def member_get_all():
    # 身分驗證 確認auth_token是否合法(存在)
    login_user = check_auth_token()

    if login_user is None:
        return jsonify({"error": "請先登入會員 API"}), 401

    # 權限控管
    if login_user["role"] != "admin":
        return jsonify({"error": "沒有API管理權限"}), 401

    conn = sqlite3.connect("member.db")
    cursor = conn.cursor()

    # 可以查詢所有登入會員的資料
    cursor.execute(
        "SELECT id,username,email,role,datetime(created_at, '+8 hours') AS create_at FROM users"
    )

    rows = cursor.fetchall()
    conn.close()

    # 將撈取出來的資料，轉換成陣列(物件)
    users = []
    for row in rows:
        user = {
            "id": row[0],
            "username": row[1],
            "email": row[2],
            "role": row[3],
            "create_at": row[4],
        }
        users.append(user)

    return jsonify({"message": "取得登入會員資料成功", "members": users}), 200


# 查詢單一會員 API /member/id GET
@app.route("/member/<int:id>", methods=["GET"])
def member_get_one(id):
    # 身分驗證 確認auth_token是否合法(存在)
    login_user = check_auth_token()

    if login_user is None:
        return jsonify({"error": "請先登入會員 API"}), 401

    # 權限控管(僅限登入者本人API)
    if login_user["role"] != "admin" and login_user["id"] != id:
        return jsonify({"error": "沒有API查詢權限!!"}), 403

    conn = sqlite3.connect("member.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id,username,email,role,datetime(created_at, '+8 hours') AS create_at FROM users WHERE id =?",
        (id,),
    )
    row = cursor.fetchone()
    conn.close()

    # 判斷會員資料是否存在
    if row is None:
        return jsonify({"error": "查無此會員訊息!!!"}), 404

    # 將撈取出來的資料，轉換成陣列(物件)
    user = {
        "id": row[0],
        "username": row[1],
        "email": row[2],
        "role": row[3],
        "create_at": row[4],
    }

    return jsonify({"message": "取得查詢會員資料成功", "member": user}), 200


# 修改(更新)會員資料 API /member/id PATCH(只允許 admin/或是帳號本人 更新:email)
@app.route("/member/<int:id>", methods=["PATCH"])
def member_update(id):
    # 身分驗證 確認auth_token是否合法(存在)
    login_user = check_auth_token()

    if login_user is None:
        return jsonify({"error": "請先登入會員 API"}), 401

    # 權限控管(僅限登入者本人API)
    if login_user["role"] != "admin" and login_user["id"] != id:
        return jsonify({"error": "沒有API查詢權限!!"}), 403

    try:
        data = request.get_json()
        if not isinstance(data, dict):
            raise ValueError
    except Exception:
        return jsonify({"error": "請傳送JSON格式的資料"}), 400

    email = data.get("email")

    # 檢查必填欄位
    if not email:
        return jsonify({"error": "email為必填欄位"}), 400

    # 可以補email的正規表達式
    if not isinstance(email, str):
        return jsonify({"error": "email必須為文字格式"}), 400

    conn = sqlite3.connect("member.db")
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE users SET email=? WHERE id=?",
        (
            email,
            id,
        ),
    )

    # 判斷是否有更新會員資料
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "查無此會員"}), 404

    conn.commit()
    conn.close()

    return jsonify({"message": "會員資料更新成功!!", "id": id, "email": email}), 200


# 修改(更新)會員密碼 API /member/password/id PATCH(只允許帳號本人更新:password)
@app.route("/member/password/<int:id>", methods=["PATCH"])
def member_update_password(id):
    # 身分驗證 確認auth_token是否合法(存在)
    login_user = check_auth_token()

    if login_user is None:
        return jsonify({"error": "請先登入會員 API"}), 401

    # 權限控管(僅限登入者本人API)
    if login_user["id"] != id:
        return jsonify({"error": "沒有API查詢權限!!"}), 403

    # 資料庫連線
    conn = sqlite3.connect("member.db")
    cursor = conn.cursor()

    # 確認會員ID是否存在
    cursor.execute("SELECT id FROM users WHERE id=?", (id,))
    row = cursor.fetchone()

    if row is None:
        # 關閉資料庫並且即時釋放
        conn.close()
        return jsonify({"error": "查無此會員!!!"}), 404

    try:
        data = request.get_json()
        if not isinstance(data, dict):
            raise ValueError
    except Exception:
        # 關閉資料庫並且即時釋放
        conn.close()
        return jsonify({"error": "請傳送JSON格式的資料"}), 400

    password = data.get("password")

    # 檢查必填欄位  # 可以補password正規表達式
    # if password is not None and not isinstance(password, str):
    #     conn.close()
    #     return jsonify({"error": "password為必填欄位"}), 400
    # 檢查必填欄位
    # not isinstance(password, str)：不是文字就拒絕。
    # not password：沒有內容就拒絕
    # or：只要其中一個條件成立，就拒絕。

    if not isinstance(password, str) or not password:
        conn.close()
        return jsonify({"error": "password為必填欄位"}), 400

    # 將密碼雜湊化
    hashed_password = generate_password_hash(password)

    # 更新資料庫密碼
    cursor.execute(
        "UPDATE users SET password=?,auth_token= NULL WHERE id=?",
        (hashed_password, id),
    )

    # 判斷密碼是否更新
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "查無此會員!!!"}), 404

    conn.commit()
    conn.close()

    return jsonify({"message": "會員密碼已更新!!，請重新登入", "id": id}), 200


# 刪除會員 API /member/id DELETE (僅限帳號本人及admin，不可以刪除admin本身)
@app.route("/member/<int:id>", methods=["DELETE"])
def member_delete(id):
    # 身分驗證 確認auth_token是否合法(存在)
    login_user = check_auth_token()

    if login_user is None:
        return jsonify({"error": "請先登入會員 API"}), 401

    # 權限控管(僅限登入者本人API)
    if login_user["role"] != "admin" and login_user["id"] != id:
        return jsonify({"error": "沒有API刪除權限!!"}), 403

    conn = sqlite3.connect("member.db")
    cursor = conn.cursor()

    # 避免 admin 被刪除
    cursor.execute("SELECT username,role FROM users WHERE id =?", (id,))
    row = cursor.fetchone()

    if row is None:
        return jsonify({"error": "查無此會員!!!"}), 404
    # 保護初始管理員 admin
    if row[0] == "admin":
        return jsonify({"error": "不可以刪除預設管理員!!!自刎歸天!!!"}), 403

    # 避免 role="admin" 其他管理員被刪除
    if row[1] == "admin" and login_user["id"] != id:
        return jsonify({"error": "不可以刪除預設管理員!!!"}), 403

    # 刪除指定id會員
    cursor.execute("DELETE FROM users WHERE id =?", (id,))

    # 判斷是否被刪除
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "查無此會員!!!"}), 404

    conn.commit()
    conn.close()

    return jsonify({"message": "會員資料已刪除!!", "id": id}), 200


# 修改(更新)會員等級 API /member/id PATCH(只允許 admin 更新:role)
# @app.route("/member/<int:id>", methods=["PATCH"])
# def member_update(id):
#     # 身分驗證 確認auth_token是否合法(存在)
#     login_user = check_auth_token()

#     if login_user is None:
#         return jsonify({"error": "請先登入會員 API"}), 401

#     # 權限控管(僅限登入者本人API)
#     if login_user["role"] != "admin":
#         return jsonify({"error": "此為Admin特權!!"}), 403

#     try:
#         data = request.get_json()
#         if not isinstance(data, dict):
#             raise ValueError
#     except Exception:
#         return jsonify({"error": "請傳送JSON格式的資料"}), 400

#     role = data.get("role")

#     # 檢查 role 必填欄位
#     if role is not None:
#         return jsonify({"error": "role為必填欄位"}), 400

#     # role 只能設定為 admin 或 member
#     if role not in ["admin", "member"]:
#         return jsonify({"error": "role只能設定為admin或member"}), 400

#     conn = sqlite3.connect("member.db")
#     cursor = conn.cursor()
#     cursor.execute(
#         "UPDATE users SET role=? WHERE id=?",
#         (
#             role,
#             id,
#         ),
#     )

#     # 判斷是否有更新會員等級
#     if cursor.rowcount == 0:
#         conn.close()
#         return jsonify({"error": "查無此會員"}), 404

#     conn.commit()
#     conn.close()

#     return jsonify({"message": "會員等級更新成功!!", "id": id, "role": role}), 200


if __name__ == "__main__":
    init_db()
    print(app.url_map)
    app.run(debug=True, port=8010)
