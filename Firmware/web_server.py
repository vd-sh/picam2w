import os
import re
import json
import time
import hmac
import hashlib
import logging
import tempfile
import threading
import zipfile
from pathlib import Path

from flask import Flask, request, jsonify, send_file, abort, render_template_string, session, redirect
from PIL import Image

from log_setup import get_logger, LOG_FILE

PORT = 80
PHOTO_DIR = Path("/home/pi/photos")
CACHE_DIR = Path("/home/pi/.picam2w_cache")
CONFIG_FILE = Path("/home/pi/.picam2w_config.json")
SECRET_FILE = Path("/home/pi/.picam2w_secret")
MIN_PASSWORD_LENGTH = 6
LOG_LINES_TO_SHOW = 300

PHOTO_NAME = re.compile(r"^photo_\d{8}_\d{6}(_\d+)?\.jpg$")

logger = get_logger("picam2w-web")
logging.getLogger("werkzeug").setLevel(logging.ERROR)

app = Flask(__name__)

PHOTO_DIR.mkdir(parents=True, exist_ok=True)
(CACHE_DIR / "thumb").mkdir(parents=True, exist_ok=True)
(CACHE_DIR / "preview").mkdir(parents=True, exist_ok=True)


def load_secret():
    if not SECRET_FILE.exists():
        SECRET_FILE.write_text(os.urandom(32).hex())
        os.chmod(SECRET_FILE, 0o600)
    return SECRET_FILE.read_text()


app.secret_key = load_secret()
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["PERMANENT_SESSION_LIFETIME"] = 7 * 24 * 3600


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 100000).hex()


def load_config():
    try:
        return json.loads(CONFIG_FILE.read_text())
    except Exception:
        return {}


def save_config(config):
    CONFIG_FILE.write_text(json.dumps(config))
    os.chmod(CONFIG_FILE, 0o600)


def password_is_set():
    return "hash" in load_config()


def password_is_correct(password):
    config = load_config()
    if "hash" not in config:
        return True
    attempt = hash_password(password or "", config["salt"])
    return hmac.compare_digest(attempt, config["hash"])


def is_logged_in():
    config = load_config()
    if "hash" not in config:
        return True
    return session.get("version") == config["hash"][:16]


def mark_logged_in():
    session.permanent = True
    session["version"] = load_config()["hash"][:16]


def list_photos():
    photos = []
    for path in PHOTO_DIR.iterdir():
        if PHOTO_NAME.match(path.name) and path.is_file():
            photos.append({"name": path.name, "size": round(path.stat().st_size / 1024 / 1024, 1)})
    photos.sort(key=lambda photo: photo["name"], reverse=True)
    return photos


def photo_path_or_404(name):
    if not PHOTO_NAME.match(name):
        abort(404)
    path = PHOTO_DIR / name
    if not path.is_file():
        abort(404)
    return path


def make_small_copy(name, folder, size, quality):
    source = photo_path_or_404(name)
    target = CACHE_DIR / folder / name
    if target.exists() and target.stat().st_mtime >= source.stat().st_mtime:
        return target
    temp = target.with_name(name + "." + str(threading.get_ident()) + ".tmp")
    with Image.open(source) as image:
        image.draft("RGB", (size, size))
        image = image.convert("RGB")
        image.thumbnail((size, size))
        image.save(temp, "JPEG", quality=quality)
    os.replace(temp, target)
    return target


def delete_photo(name):
    (PHOTO_DIR / name).unlink()
    for folder in ("thumb", "preview"):
        try:
            (CACHE_DIR / folder / name).unlink()
        except FileNotFoundError:
            pass


BASE_CSS = """
:root {
  --bg: #f6f6f4;
  --card: #ffffff;
  --text: #1c1c1c;
  --muted: #6b6b6b;
  --line: #dcdcd8;
  --accent: #1f4d3a;
  --danger: #a33a2b;
  --banner: #fff3cd;
  --banner-text: #5c4500;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #161616;
    --card: #202020;
    --text: #ececec;
    --muted: #9a9a9a;
    --line: #333333;
    --accent: #7fc4a0;
    --danger: #e27d6d;
    --banner: #3b3114;
    --banner-text: #f1dc9b;
  }
}
:root[data-theme="dark"] {
  --bg: #161616;
  --card: #202020;
  --text: #ececec;
  --muted: #9a9a9a;
  --line: #333333;
  --accent: #7fc4a0;
  --danger: #e27d6d;
  --banner: #3b3114;
  --banner-text: #f1dc9b;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
  line-height: 1.4;
}
a { color: var(--accent); }
button {
  font: inherit;
  padding: 7px 14px;
  border: 1px solid var(--line);
  background: var(--card);
  color: var(--text);
  border-radius: 6px;
  cursor: pointer;
}
button:hover { border-color: var(--accent); }
button:disabled { opacity: 0.4; cursor: default; border-color: var(--line); }
button.danger { color: var(--danger); }
button.primary { background: var(--accent); color: var(--bg); border-color: var(--accent); }
input[type=password] {
  font: inherit;
  padding: 8px 10px;
  width: 100%;
  margin: 6px 0;
  border: 1px solid var(--line);
  border-radius: 6px;
  background: var(--bg);
  color: var(--text);
}
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.theme-button { padding: 4px 10px; font-size: 13px; color: var(--muted); }
.error { color: var(--danger); min-height: 20px; font-size: 14px; }
"""

THEME_JS = """
var THEME_KEY = "picam2w-theme";
function getTheme() {
  try { return localStorage.getItem(THEME_KEY) || "auto"; } catch (e) { return "auto"; }
}
function applyTheme(theme) {
  if (theme === "light" || theme === "dark") {
    document.documentElement.setAttribute("data-theme", theme);
  } else {
    document.documentElement.removeAttribute("data-theme");
  }
  var button = document.getElementById("themeButton");
  if (button) {
    var names = { auto: "Theme: Auto", light: "Theme: Light", dark: "Theme: Dark" };
    button.textContent = names[theme];
  }
}
function changeTheme() {
  var order = ["auto", "light", "dark"];
  var next = order[(order.indexOf(getTheme()) + 1) % order.length];
  try { localStorage.setItem(THEME_KEY, next); } catch (e) {}
  applyTheme(next);
}
applyTheme(getTheme());
document.addEventListener("DOMContentLoaded", function () {
  applyTheme(getTheme());
  document.getElementById("themeButton").addEventListener("click", changeTheme);
});
"""

LOGIN_PAGE = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PiCam2W</title>
<script>{{ theme_js|safe }}</script>
<style>
{{ base_css|safe }}
.box { max-width: 340px; margin: 18vh auto 0; padding: 0 16px; }
h1 { font-size: 22px; margin: 0 0 4px; }
p { color: var(--muted); margin: 0 0 12px; }
.top { position: absolute; top: 14px; right: 16px; }
.box button.primary { width: 100%; margin-top: 8px; }
</style>
</head>
<body>
<div class="top"><button id="themeButton" class="theme-button" type="button">Theme</button></div>
<form class="box" method="post" action="/login">
  <h1>PiCam2W</h1>
  <p>Enter the password to see your photos.</p>
  <input type="password" name="password" placeholder="Password" autocomplete="current-password" autofocus>
  <div class="error">{{ error }}</div>
  <button class="primary" type="submit">Log in</button>
</form>
</body>
</html>
"""


PAGE = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PiCam2W</title>
<script>{{ theme_js|safe }}</script>
<style>
{{ base_css|safe }}
header, main, footer { max-width: 1100px; margin: 0 auto; padding: 0 16px; }
header { padding-top: 20px; padding-bottom: 8px; display: flex; align-items: baseline; justify-content: space-between; }
h1 { font-size: 22px; margin: 0; letter-spacing: 0.3px; }
.banner {
  background: var(--banner);
  color: var(--banner-text);
  padding: 12px 16px;
  text-align: center;
  font-size: 15px;
}
.banner button { margin-left: 10px; padding: 4px 12px; }
.toolbar { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; padding: 12px 0; }
.toolbar label { display: flex; align-items: center; gap: 6px; color: var(--muted); }
.toolbar .count { color: var(--muted); margin-left: auto; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); gap: 12px; padding-bottom: 30px; }
.card { background: var(--card); border: 1px solid var(--line); border-radius: 8px; overflow: hidden; position: relative; }
.card.selected { border-color: var(--accent); box-shadow: 0 0 0 2px var(--accent); }
.card img { display: block; width: 100%; aspect-ratio: 4 / 3; object-fit: cover; background: var(--line); cursor: zoom-in; }
.card input[type=checkbox] { position: absolute; top: 8px; left: 8px; width: 20px; height: 20px; cursor: pointer; }
.card .info { padding: 8px 10px; font-size: 13px; }
.card .name { word-break: break-all; }
.card .meta { color: var(--muted); display: flex; justify-content: space-between; align-items: center; margin-top: 4px; }
.card .meta span a { margin-left: 10px; cursor: pointer; }
.card .meta .del { color: var(--danger); }
.header-right { display: flex; align-items: center; gap: 12px; color: var(--muted); }
.empty { text-align: center; color: var(--muted); padding: 60px 0; }
footer { padding-top: 10px; padding-bottom: 30px; color: var(--muted); font-size: 14px; display: flex; gap: 18px; }
dialog { border: 1px solid var(--line); border-radius: 10px; background: var(--card); color: var(--text); padding: 20px; width: min(380px, 92vw); }
dialog::backdrop { background: rgba(0, 0, 0, 0.5); }
dialog h2 { margin: 0 0 8px; font-size: 18px; }
dialog p { margin: 0 0 8px; color: var(--muted); }
dialog .actions { display: flex; justify-content: flex-end; gap: 8px; margin-top: 14px; }
.error { color: var(--danger); min-height: 20px; font-size: 14px; }
#viewer { width: min(1000px, 96vw); padding: 12px; }
#viewer img { display: block; max-width: 100%; max-height: 72vh; margin: 0 auto; }
#viewer .bar { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px; margin-top: 10px; }
#viewer .bar div { display: flex; gap: 8px; }
</style>
</head>
<body>

{% if not has_password %}
<div class="banner">
  No password is set yet. Set one to protect deleting several photos at once.
  <button onclick="openPasswordDialog()">Set password</button>
</div>
{% endif %}

<header>
  <h1>PiCam2W</h1>
  <div class="header-right">
    <span>{{ photos|length }} photo{{ '' if photos|length == 1 else 's' }}</span>
    <button id="themeButton" class="theme-button" type="button">Theme</button>
  </div>
</header>

<main>
  {% if photos %}
  <div class="toolbar">
    <label><input type="checkbox" id="selectAll"> Select all</label>
    <button id="downloadSelected" disabled>Download selected</button>
    <button id="deleteSelected" class="danger" disabled>Delete selected</button>
    <span class="count" id="count"></span>
  </div>
  <div class="grid">
    {% for photo in photos %}
    <div class="card" data-name="{{ photo.name }}">
      <input type="checkbox" class="pick" aria-label="Select {{ photo.name }}">
      <img src="/thumb/{{ photo.name }}" loading="lazy" alt="{{ photo.name }}">
      <div class="info">
        <div class="name">{{ photo.name }}</div>
        <div class="meta">
          <span>{{ photo.size }} MB</span>
          <span>
            <a href="/download/{{ photo.name }}">Download</a>
            <a class="del">Delete</a>
          </span>
        </div>
      </div>
    </div>
    {% endfor %}
  </div>
  {% else %}
  <div class="empty">No photos yet. Press the camera button to take one.</div>
  {% endif %}
</main>

<footer>
  <a href="/log" target="_blank">View log</a>
  {% if has_password %}<a href="#" onclick="openPasswordDialog(); return false;">Change password</a>
  <a href="/logout">Log out</a>{% endif %}
</footer>

<dialog id="viewer">
  <img id="viewerImage" alt="">
  <div class="bar">
    <span id="viewerName"></span>
    <div>
      <button id="prevPhoto">Previous</button>
      <button id="nextPhoto">Next</button>
      <button id="viewerDownload">Download</button>
      <button id="viewerDelete" class="danger">Delete</button>
      <button id="viewerClose">Close</button>
    </div>
  </div>
</dialog>

<dialog id="deleteDialog">
  <h2 id="deleteTitle"></h2>
  <p id="deleteText"></p>
  <input type="password" id="deletePassword" placeholder="Password" autocomplete="current-password">
  <div class="error" id="deleteError"></div>
  <div class="actions">
    <button id="deleteCancel">Cancel</button>
    <button id="deleteConfirm" class="danger">Delete</button>
  </div>
</dialog>

<dialog id="passwordDialog">
  <h2 id="passwordTitle"></h2>
  <p>At least {{ min_length }} characters. It is asked when you delete more than one photo.</p>
  <input type="password" id="currentPassword" placeholder="Current password" autocomplete="current-password">
  <input type="password" id="newPassword" placeholder="New password" autocomplete="new-password">
  <input type="password" id="repeatPassword" placeholder="Repeat new password" autocomplete="new-password">
  <div class="error" id="passwordError"></div>
  <div class="actions">
    <button id="passwordCancel">Cancel</button>
    <button id="passwordSave" class="primary">Save password</button>
  </div>
</dialog>

<script>
var hasPassword = {{ 'true' if has_password else 'false' }};
var minLength = {{ min_length }};
var cards = Array.from(document.querySelectorAll(".card"));
var names = cards.map(function (card) { return card.dataset.name; });
var viewerIndex = 0;
var namesToDelete = [];

function $(id) { return document.getElementById(id); }

function selectedNames() {
  return cards.filter(function (card) {
    return card.querySelector(".pick").checked;
  }).map(function (card) { return card.dataset.name; });
}

function updateToolbar() {
  var picked = selectedNames();
  cards.forEach(function (card) {
    card.classList.toggle("selected", card.querySelector(".pick").checked);
  });
  if (!$("count")) { return; }
  $("count").textContent = picked.length ? picked.length + " selected" : "";
  $("downloadSelected").disabled = picked.length === 0;
  $("deleteSelected").disabled = picked.length === 0;
  $("selectAll").checked = picked.length === cards.length && cards.length > 0;
}

function downloadMany(list) {
  var form = document.createElement("form");
  form.method = "post";
  form.action = "/download-zip";
  list.forEach(function (name) {
    var input = document.createElement("input");
    input.type = "hidden";
    input.name = "names";
    input.value = name;
    form.appendChild(input);
  });
  document.body.appendChild(form);
  form.submit();
  form.remove();
}

function askDelete(list) {
  namesToDelete = list;
  $("deletePassword").value = "";
  $("deleteError").textContent = "";
  if (list.length === 1) {
    $("deleteTitle").textContent = "Delete this photo?";
    $("deleteText").textContent = list[0] + " will be removed for good.";
    $("deletePassword").style.display = "none";
  } else {
    $("deleteTitle").textContent = "Delete " + list.length + " photos?";
    if (hasPassword) {
      $("deleteText").textContent = "Enter your password to delete these photos for good.";
      $("deletePassword").style.display = "block";
    } else {
      $("deleteText").textContent = "No password is set, so there is nothing to enter. These photos will be removed for good.";
      $("deletePassword").style.display = "none";
    }
  }
  $("deleteDialog").showModal();
  if (list.length > 1 && hasPassword) { $("deletePassword").focus(); }
}

function confirmDelete() {
  fetch("/delete", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ names: namesToDelete, password: $("deletePassword").value })
  }).then(function (response) {
    if (response.status === 401) { location.reload(); }
    return response.json().then(function (data) { return { ok: response.ok, data: data }; });
  }).then(function (result) {
    if (result.ok) {
      location.reload();
    } else {
      $("deleteError").textContent = result.data.error;
    }
  }).catch(function () {
    $("deleteError").textContent = "Could not reach the camera.";
  });
}

function showViewer(index) {
  if (index < 0 || index >= names.length) { return; }
  viewerIndex = index;
  $("viewerImage").src = "/preview/" + names[index];
  $("viewerName").textContent = names[index];
  $("prevPhoto").disabled = index === 0;
  $("nextPhoto").disabled = index === names.length - 1;
  if (!$("viewer").open) { $("viewer").showModal(); }
}

function openPasswordDialog() {
  $("passwordTitle").textContent = hasPassword ? "Change password" : "Set password";
  $("currentPassword").style.display = hasPassword ? "block" : "none";
  $("currentPassword").value = "";
  $("newPassword").value = "";
  $("repeatPassword").value = "";
  $("passwordError").textContent = "";
  $("passwordDialog").showModal();
}

function savePassword() {
  if ($("newPassword").value.length < minLength) {
    $("passwordError").textContent = "Use at least " + minLength + " characters.";
    return;
  }
  if ($("newPassword").value !== $("repeatPassword").value) {
    $("passwordError").textContent = "The two passwords do not match.";
    return;
  }
  fetch("/password", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ current: $("currentPassword").value, new: $("newPassword").value })
  }).then(function (response) {
    if (response.status === 401) { location.reload(); }
    return response.json().then(function (data) { return { ok: response.ok, data: data }; });
  }).then(function (result) {
    if (result.ok) {
      location.reload();
    } else {
      $("passwordError").textContent = result.data.error;
    }
  }).catch(function () {
    $("passwordError").textContent = "Could not reach the camera.";
  });
}

cards.forEach(function (card, index) {
  var name = card.dataset.name;
  card.querySelector(".pick").addEventListener("change", updateToolbar);
  card.querySelector("img").addEventListener("click", function () { showViewer(index); });
  card.querySelector(".del").addEventListener("click", function () { askDelete([name]); });
});

if (cards.length) {
  $("selectAll").addEventListener("change", function () {
    var checked = $("selectAll").checked;
    cards.forEach(function (card) { card.querySelector(".pick").checked = checked; });
    updateToolbar();
  });
  $("downloadSelected").addEventListener("click", function () {
    var list = selectedNames();
    if (list.length === 1) {
      location.href = "/download/" + list[0];
    } else {
      downloadMany(list);
    }
  });
  $("deleteSelected").addEventListener("click", function () { askDelete(selectedNames()); });
}

$("prevPhoto").addEventListener("click", function () { showViewer(viewerIndex - 1); });
$("nextPhoto").addEventListener("click", function () { showViewer(viewerIndex + 1); });
$("viewerClose").addEventListener("click", function () { $("viewer").close(); });
$("viewerDownload").addEventListener("click", function () { location.href = "/download/" + names[viewerIndex]; });
$("viewerDelete").addEventListener("click", function () {
  $("viewer").close();
  askDelete([names[viewerIndex]]);
});
$("viewer").addEventListener("click", function (event) {
  if (event.target === $("viewer")) { $("viewer").close(); }
});
document.addEventListener("keydown", function (event) {
  if (!$("viewer").open) { return; }
  if (event.key === "ArrowLeft") { showViewer(viewerIndex - 1); }
  if (event.key === "ArrowRight") { showViewer(viewerIndex + 1); }
});

$("deleteCancel").addEventListener("click", function () { $("deleteDialog").close(); });
$("deleteConfirm").addEventListener("click", confirmDelete);
$("deletePassword").addEventListener("keydown", function (event) {
  if (event.key === "Enter") { confirmDelete(); }
});
$("passwordCancel").addEventListener("click", function () { $("passwordDialog").close(); });
$("passwordSave").addEventListener("click", savePassword);

updateToolbar();
</script>
</body>
</html>
"""


@app.before_request
def require_login():
    if request.endpoint == "login" or is_logged_in():
        return None
    if request.method == "GET" and "text/html" in request.headers.get("Accept", ""):
        return redirect("/login")
    return jsonify(error="Please log in."), 401


@app.route("/login", methods=["GET", "POST"])
def login():
    if not password_is_set():
        return redirect("/")
    error = ""
    if request.method == "POST":
        if password_is_correct(request.form.get("password", "")):
            mark_logged_in()
            logger.info("Someone logged in")
            return redirect("/")
        logger.warning("Wrong password on login")
        time.sleep(1)
        error = "Wrong password."
    return render_template_string(LOGIN_PAGE, error=error, base_css=BASE_CSS, theme_js=THEME_JS)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.route("/")
def index():
    return render_template_string(
        PAGE,
        photos=list_photos(),
        has_password=password_is_set(),
        min_length=MIN_PASSWORD_LENGTH,
        base_css=BASE_CSS,
        theme_js=THEME_JS,
    )


@app.route("/thumb/<name>")
def thumb(name):
    path = make_small_copy(name, "thumb", 360, 70)
    return send_file(path, mimetype="image/jpeg", max_age=86400)


@app.route("/preview/<name>")
def preview(name):
    path = make_small_copy(name, "preview", 1600, 82)
    return send_file(path, mimetype="image/jpeg", max_age=86400)


@app.route("/download/<name>")
def download(name):
    path = photo_path_or_404(name)
    logger.info("Downloaded %s", name)
    return send_file(path, mimetype="image/jpeg", as_attachment=True, download_name=name)


@app.route("/download-zip", methods=["POST"])
def download_zip():
    names = request.form.getlist("names")
    if not names:
        abort(400)
    paths = [photo_path_or_404(name) for name in names]
    temp = tempfile.TemporaryFile()
    with zipfile.ZipFile(temp, "w", zipfile.ZIP_STORED) as archive:
        for path in paths:
            archive.write(path, path.name)
    temp.seek(0)
    logger.info("Downloaded %d photos as a zip", len(paths))
    return send_file(temp, mimetype="application/zip", as_attachment=True, download_name="picam2w_photos.zip")


@app.route("/delete", methods=["POST"])
def delete():
    data = request.get_json(silent=True) or {}
    names = data.get("names", [])

    if not isinstance(names, list) or not names:
        return jsonify(error="No photos selected."), 400
    if not all(isinstance(name, str) and PHOTO_NAME.match(name) for name in names):
        return jsonify(error="Invalid photo name."), 400

    if len(names) > 1 and not password_is_correct(data.get("password")):
        logger.warning("Wrong password while deleting %d photos", len(names))
        time.sleep(1)
        return jsonify(error="Wrong password."), 403

    deleted = 0
    for name in names:
        try:
            delete_photo(name)
            deleted += 1
        except FileNotFoundError:
            pass
    logger.info("Deleted %d photo(s)", deleted)
    return jsonify(deleted=deleted)


@app.route("/password", methods=["POST"])
def password():
    data = request.get_json(silent=True) or {}
    new_password = data.get("new", "")

    if not isinstance(new_password, str) or len(new_password) < MIN_PASSWORD_LENGTH:
        return jsonify(error="Use at least " + str(MIN_PASSWORD_LENGTH) + " characters."), 400

    if password_is_set() and not password_is_correct(data.get("current")):
        logger.warning("Wrong current password while changing password")
        time.sleep(1)
        return jsonify(error="Current password is wrong."), 403

    salt = os.urandom(16).hex()
    save_config({"salt": salt, "hash": hash_password(new_password, salt)})
    mark_logged_in()
    logger.info("Password was set or changed")
    return jsonify(ok=True)


@app.route("/log")
def show_log():
    try:
        with open(LOG_FILE, "rb") as f:
            f.seek(0, os.SEEK_END)
            size = f.tell()
            f.seek(max(0, size - 200 * 1024))
            text = f.read().decode("utf-8", errors="replace")
    except FileNotFoundError:
        text = "The log is empty."
    lines = text.splitlines()[-LOG_LINES_TO_SHOW:]
    response = app.response_class("\n".join(lines) + "\n", mimetype="text/plain")
    response.headers["Cache-Control"] = "no-store"
    return response


if __name__ == "__main__":
    logger.info("Web page started on port %d", PORT)
    app.run(host="0.0.0.0", port=PORT, threaded=True)
