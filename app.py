from flask import Flask, jsonify, request

app = Flask(__name__)

books = [
    {
        "id": 1,
        "book_name": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "publisher": "George Allen & Unwin"
    },
    {
        "id": 2,
        "book_name": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "publisher": "J.B. Lippincott & Co."
    }
]


@app.route("/books", methods=["GET"])
def get_books():
    return jsonify({"books": books})


@app.route("/books/<int:id>", methods=["GET"])
def get_book(id):
    for book in books:
        if book["id"] == id:
            return jsonify(book)
    return jsonify({"message": "Book not found"}), 404


@app.route("/books", methods=["POST"])
def add_book():
    new_book = {
        "id": request.json["id"],
        "book_name": request.json["book_name"],
        "author": request.json["author"],
        "publisher": request.json["publisher"]
    }

    books.append(new_book)
    return jsonify(new_book), 201


@app.route("/books/<int:id>", methods=["PUT"])
def update_book(id):
    for book in books:
        if book["id"] == id:
            book["book_name"] = request.json["book_name"]
            book["author"] = request.json["author"]
            book["publisher"] = request.json["publisher"]
            return jsonify(book)

    return jsonify({"message": "Book not found"}), 404


@app.route("/books/<int:id>", methods=["DELETE"])
def delete_book(id):
    for book in books:
        if book["id"] == id:
            books.remove(book)
            return jsonify({"message": "Book deleted"})

    return jsonify({"message": "Book not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)