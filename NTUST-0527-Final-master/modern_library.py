import os
import json


class LibraryManager:
    def __init__(self, file_name="books.json"):
        self.file_name = file_name
        self.books = []
        self.load_books()

    def load_books(self):
        """從 JSON 檔案載入圖書資料"""
        if os.path.exists(self.file_name):
            try:
                with open(self.file_name, "r", encoding="utf-8") as f:
                    self.books = json.load(f)
            except json.JSONDecodeError:
                print("檔案格式錯誤，無法載入資料，將初始化為空資料。")
                self.books = []
        else:
            self.books = []

    def save_books(self):
        """將圖書資料儲存到 JSON 檔案"""
        try:
            with open(self.file_name, "w", encoding="utf-8") as f:
                json.dump(self.books, f, ensure_ascii=False, indent=4)
        except Exception as e:
            print(f"儲存資料時發生錯誤：{e}")

    def add_book(self, title, isbn, status="available"):
        """新增圖書資料"""
        if self.is_isbn_exists(isbn):
            print("ISBN 已存在，無法新增。")
            return False
        self.books.append({"title": title, "isbn": isbn, "status": status})
        print("新增成功！")
        return True

    def is_isbn_exists(self, isbn):
        """檢查 ISBN 是否已存在"""
        return any(book["isbn"] == isbn for book in self.books)

    def show_books(self):
        """顯示所有圖書資料"""
        if not self.books:
            print("目前沒有任何圖書資料。")
            return
        for book in self.books:
            print(f"書名: {book['title']}, ISBN: {book['isbn']}, 狀態: {book['status']}")

    def borrow_book(self, isbn):
        """借閱圖書"""
        for book in self.books:
            if book["isbn"] == isbn:
                if book["status"] == "available":
                    book["status"] = "borrowed"
                    print("借閱成功！")
                    return True
                else:
                    print("此書已被借出。")
                    return False
        print("找不到指定的 ISBN。")
        return False

    def return_book(self, isbn):
        """歸還圖書"""
        for book in self.books:
            if book["isbn"] == isbn:
                if book["status"] == "borrowed":
                    book["status"] = "available"
                    print("歸還成功！")
                    return True
                else:
                    print("此書未被借出。")
                    return False
        print("找不到指定的 ISBN。")
        return False


def main():
    library = LibraryManager()

    print("=== 圖書管理系統 v1.0 ===")
    while True:
        op = input("> ").strip()

        if op == "exit":
            library.save_books()
            print("系統關閉")
            break

        elif op.startswith("add "):
            raw = op[4:].split("/")
            if len(raw) == 3:
                title, isbn, status = raw
                library.add_book(title, isbn, status)
            else:
                print("格式錯誤，正確格式為：add 書名/ISBN/狀態")

        elif op == "show":
            library.show_books()

        elif op.startswith("borrow "):
            isbn = op[7:]
            library.borrow_book(isbn)

        elif op.startswith("return "):
            isbn = op[7:]
            library.return_book(isbn)

        else:
            print("未知指令，請重新輸入。")


if __name__ == "__main__":
    main()
