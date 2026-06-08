from flask import Flask, render_template, request, redirect
from models import db, Book

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///books.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# 初回起動時にDB作成
with app.app_context():
    db.create_all()

# ステータス表示用
STATUS_LABEL = {
    "want_to_read": "読みたい",
    "owned_unread": "購入済み未読",
    "reading": "読書中",
    "finished": "読了"
}


# 一覧

@app.route("/")
def index():
    sort = request.args.get("sort")
    genres = request.args.getlist("genre")
    statuses = request.args.getlist("status")

    query = Book.query

    # ✅ ジャンルフィルタ
    if genres:
        query = query.filter(Book.genre.in_(genres))

    # ✅ ステータスフィルタ
    if statuses:
        query = query.filter(Book.status.in_(statuses))

    # ✅ ソート
    if sort == "title":
        query = query.order_by(Book.title)

    elif sort == "created":
        query = query.order_by(Book.id.desc())

    elif sort == "status":
        order = {
            "want_to_read": 1,
            "owned_unread": 2,
            "reading": 3,
            "finished": 4
        }
        books = sorted(query.all(), key=lambda b: order.get(b.status, 99))
        return render_template("index.html", books=books, STATUS_LABEL=STATUS_LABEL)

    books = query.all()
    return render_template("index.html", books=books, STATUS_LABEL=STATUS_LABEL)

# 登録
@app.route("/create", methods=["GET", "POST"])
def create():
    error = None

    if request.method == "POST":
        title = request.form["title"]
        status = request.form["status"]

        if not title or not status:
            error = "タイトルとステータスは必須です"
            return render_template("create.html", error=error)

        book = Book(
            title=title,
            author=request.form["author"],
            status=status,
            genre=request.form["genre"],
            memo=request.form["memo"]
        )
        db.session.add(book)
        db.session.commit()
        return redirect("/")

    return render_template("create.html", error=error)

# 編集
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    book = Book.query.get(id)

    if request.method == "POST":
        book.title = request.form["title"]
        book.author = request.form["author"]
        book.genre = request.form["genre"]        
        book.status = request.form["status"]
        book.memo = request.form["memo"]
        db.session.commit()
        return redirect("/")

    return render_template("edit.html", book=book)


# 削除
@app.route("/delete/<int:id>")
def delete(id):
    book = Book.query.get(id)
    db.session.delete(book)
    db.session.commit()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
