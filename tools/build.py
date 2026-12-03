import json, pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
src_dir = pathlib.Path(__file__).parent
book = json.loads((root / "book.json").read_text(encoding="utf-8"))
src = (src_dir / "index.src.html").read_text(encoding="utf-8")
data = json.dumps(book, ensure_ascii=False).replace("</", "<\\/")
(root / "index.html").write_text(src.replace("/*BOOK_JSON*/", data), encoding="utf-8")
print("ok", len(book["chapters"]), "chapters")
