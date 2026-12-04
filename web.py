# web.py
# A very simple web page for the Lab Equipment Loans program.
# Run:  python web.py   then open  http://localhost:8000

import io
from contextlib import redirect_stdout
from html import escape
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

from equipment import Laptop, ArduinoKit, RaspberryPiKit
from storage import load_items, save_items

items = load_items()
message = ""  # shown at the top of the page after an action

STYLE = """
body { font-family: Arial, sans-serif; max-width: 900px; margin: 20px auto; padding: 0 10px; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #ccc; padding: 6px; text-align: left; }
th { background: #eee; }
.late { color: red; font-weight: bold; }
.msg { background: #ffd; padding: 8px; border: 1px solid #cc9; }
form { display: inline; }
input { width: 110px; }
.box { margin: 12px 0; }
"""


def item_row(item):
    # One table row for one item
    item_id = escape(item.get_id())
    if item.is_on_loan():
        status = f"{escape(item.get_borrower())} (due {item.get_due()})"
        if item.is_overdue():
            status += ' <span class="late">OVERDUE</span>'
        action = (f'<form method="post" action="/return">'
                  f'<input type="hidden" name="id" value="{item_id}">'
                  f'<button>Return</button></form>')
    else:
        status = "available"
        action = (f'<form method="post" action="/lend">'
                  f'<input type="hidden" name="id" value="{item_id}">'
                  f'<input name="student" placeholder="Student">'
                  f'<input name="days" placeholder="Days (max {item.max_days()})">'
                  f'<button>Lend</button></form>')
    return (f"<tr><td>{item_id}</td><td>{item.kind()}</td>"
            f"<td>{escape(item.get_name())}</td><td>{status}</td>"
            f"<td>{action}</td></tr>")


def build_page(item_list):
    global message
    rows = ""
    for item in item_list:
        rows += item_row(item)
    if rows == "":
        rows = '<tr><td colspan="5">Nothing to show.</td></tr>'

    msg = ""
    if message != "":
        msg = f'<p class="msg">{escape(message)}</p>'
        message = ""

    return f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Lab Equipment Loans</title>
<style>{STYLE}</style></head><body>
<h1>Lab Equipment Loans</h1>
{msg}
<div class="box">
  <a href="/">All items</a> |
  <a href="/?show=overdue">Overdue only</a> |
  <form method="get" action="/">
    <input name="q" placeholder="Name or student"> <button>Search</button>
  </form>
</div>
<table>
<tr><th>ID</th><th>Type</th><th>Name</th><th>Status</th><th>Action</th></tr>
{rows}
</table>
<h3>Add item</h3>
<form method="post" action="/add">
  <select name="type"><option value="1">Laptop</option>
  <option value="2">Arduino kit</option>
  <option value="3">Raspberry Pi kit</option></select>  # new
  <input name="id" placeholder="ID e.g. L4">
  <input name="name" placeholder="Name">
  <button>Add</button>
</form>
<h3>Rename item</h3>
<form method="post" action="/rename">
  <input name="id" placeholder="ID">
  <input name="name" placeholder="New name">
  <button>Rename</button>
</form>
</body></html>"""


def filter_items(query):
    # Pick which items to show, based on the address bar
    if query.get("show", [""])[0] == "overdue":
        return [i for i in items.values() if i.is_overdue()]
    word = query.get("q", [""])[0].strip().lower()
    found = []
    for item in items.values():
        if word in item.get_name().lower() or word in item.get_borrower().lower():
            found.append(item)
    return found


def do_action(path, get):
    # Runs one form action and returns a message for the page
    item_id = get("id").strip().upper()

    if path == "/add":
        name = get("name").strip()
        if item_id == "" or item_id in items:
            return "ID is empty or already used."
        if name == "":
            return "Name cannot be empty."
        if get("type") == "1":
            items[item_id] = Laptop(item_id, name)
        elif get("type") == "2":
            items[item_id] = ArduinoKit(item_id, name)
        else:
            items[item_id] = RaspberryPiKit(item_id, name)
        return "Item added."

    if item_id not in items:
        return "No item with that ID."
    item = items[item_id]

    if path == "/lend":
        days = get("days").strip()
        if not days.isdigit():
            return "Days must be a whole number."
        if item.lend(get("student"), int(days)):
            return f"Lent. Due on {item.get_due()}"
    elif path == "/return":
        if item.give_back():
            return "Item returned."
    elif path == "/rename":
        if item.set_name(get("name")):
            return "Name updated."
    return ""


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/":
            self.send_error(404)
            return
        page = build_page(filter_items(parse_qs(url.query)))
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page.encode("utf-8"))

    def do_POST(self):
        global message
        length = int(self.headers.get("Content-Length", 0))
        data = parse_qs(self.rfile.read(length).decode("utf-8"))

        def get(key):
            return data.get(key, [""])[0]

        # The classes print their error messages, so catch them here
        printed = io.StringIO()
        with redirect_stdout(printed):
            result = do_action(self.path, get)
        message = result or printed.getvalue().strip()
        save_items(items)

        # Go back to the main page
        self.send_response(303)
        self.send_header("Location", "/")
        self.end_headers()


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), Handler)
    print("Open http://localhost:8000 in your browser. Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
