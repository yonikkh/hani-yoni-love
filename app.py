import os
from flask import (
    Flask, request, redirect, url_for,
    render_template, render_template_string,
    send_from_directory, abort
)
from werkzeug.utils import secure_filename

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Media folders
PHOTO_FOLDER = os.path.join(BASE_DIR, "private_media", "photos")
MUSIC_FOLDER = os.path.join(BASE_DIR, "private_media", "music")
VIDEO_FOLDER = os.path.join(BASE_DIR, "private_media", "videos")

for folder in (PHOTO_FOLDER, MUSIC_FOLDER, VIDEO_FOLDER):
    os.makedirs(folder, exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024 * 1024

ALLOWED_PHOTOS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
ALLOWED_MUSIC = {".mp3", ".mp4"}
ALLOWED_VIDEOS = {".mp4", ".webm", ".mov"}


def allowed_file(filename, extensions):
    return (
        bool(filename)
        and "." in filename
        and os.path.splitext(filename)[1].lower() in extensions
    )


def save_uploads(files, folder, extensions):
    saved = 0

    for uploaded in files:
        if not uploaded or not uploaded.filename:
            continue

        filename = secure_filename(uploaded.filename)

        if not allowed_file(filename, extensions):
            continue

        stem, extension = os.path.splitext(filename)
        destination = os.path.join(folder, filename)
        counter = 1

        while os.path.exists(destination):
            filename = f"{stem}_{counter}{extension}"
            destination = os.path.join(folder, filename)
            counter += 1

        uploaded.save(destination)
        saved += 1

    return saved


# BEAUTIFUL CREATE PAGE
PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>HANI ❤️ YONI LOVE</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    min-height: 100vh;
    font-family: Arial, sans-serif;
    color: white;
    background:
        radial-gradient(circle at 20% 20%, #8d286d 0, transparent 35%),
        radial-gradient(circle at 80% 80%, #44266e 0, transparent 40%),
        linear-gradient(135deg, #130d24, #32132f, #160d25);
    overflow-x: hidden;
}

.heart {
    position: fixed;
    bottom: -40px;
    color: #ff80b5;
    opacity: .45;
    animation: float 12s linear infinite;
    pointer-events: none;
    z-index: 0;
}

@keyframes float {
    from { transform: translateY(0) rotate(0); }
    to { transform: translateY(-110vh) rotate(360deg); }
}

.container {
    position: relative;
    z-index: 1;
    width: 92%;
    max-width: 720px;
    margin: 45px auto;
    padding: 32px;
    border: 1px solid rgba(255,255,255,.2);
    border-radius: 28px;
    background: rgba(255,255,255,.09);
    backdrop-filter: blur(18px);
    box-shadow: 0 20px 70px rgba(0,0,0,.4);
}

.header {
    text-align: center;
    margin-bottom: 30px;
}

.heart-logo {
    font-size: 55px;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    50% { transform: scale(1.15); }
}

h1 {
    font-size: clamp(27px, 6vw, 42px);
    margin: 10px 0;
    letter-spacing: 2px;
}

.subtitle {
    color: #ffc3dc;
    letter-spacing: 3px;
    font-size: 11px;
}

.description {
    color: #e8d9e8;
    text-align: center;
    line-height: 1.7;
}

.section-title {
    margin-top: 27px;
    margin-bottom: 12px;
    color: #ffb5d4;
    font-size: 17px;
}

label {
    display: block;
    margin-top: 17px;
    margin-bottom: 7px;
    font-size: 14px;
}

input, textarea {
    width: 100%;
    padding: 14px;
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,.2);
    background: rgba(15,10,25,.55);
    color: white;
    outline: none;
    font-size: 15px;
}

input:focus, textarea:focus {
    border-color: #ff8cba;
    box-shadow: 0 0 12px rgba(255,105,170,.3);
}

input[type=file] {
    padding: 12px;
    cursor: pointer;
}

textarea {
    min-height: 115px;
    resize: vertical;
}

.upload-box {
    margin-top: 15px;
    padding: 17px;
    border-radius: 16px;
    background: rgba(255,255,255,.07);
    border: 1px solid rgba(255,255,255,.12);
}
.upload-box p {
    color: #d9c9db;
    font-size: 12px;
}

.main-button {
    width: 100%;
    padding: 17px;
    margin-top: 27px;
    border: none;
    border-radius: 35px;
    background: linear-gradient(90deg, #ff649d, #b65cff);
    color: white;
    font-weight: bold;
    font-size: 17px;
    cursor: pointer;
    box-shadow: 0 8px 25px rgba(255,80,160,.3);
    transition: .3s;
}

.main-button:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 30px rgba(255,80,160,.5);
}

.slideshow-button {
    display: block;
    text-align: center;
    margin-top: 18px;
    padding: 15px;
    border: 1px solid #ff9dc8;
    border-radius: 30px;
    text-decoration: none;
    color: white;
    transition: .3s;
}

.slideshow-button:hover {
    background: rgba(255,120,180,.2);
}

.footer {
    text-align: center;
    margin-top: 28px;
    color: #d8b9d3;
    font-size: 12px;
}

@media(max-width:500px) {
    .container {
        padding: 23px 17px;
        margin: 20px auto;
    }
}
</style>
</head>

<body>

<div class="heart" style="left:10%;animation-delay:0s">♥</div>
<div class="heart" style="left:30%;animation-delay:3s">♥</div>
<div class="heart" style="left:55%;animation-delay:5s">♥</div>
<div class="heart" style="left:80%;animation-delay:2s">♥</div>

<div class="container">

    <div class="header">
        <div class="heart-logo">❤️</div>
        <h1>HANI ❤️ YONI LOVE</h1>
        <div class="subtitle">OUR CINEMATIC LOVE STORY</div>
    </div>

    <p class="description">
        Every picture holds a memory.
        Every song tells a story.
        Create your beautiful collection of memories.
    </p>

    <form method="POST" enctype="multipart/form-data">

        <div class="section-title">✨ OUR STORY</div>

        <label>Story title</label>
        <input name="title"
               placeholder="Our Beautiful Memories"
               required>

        <label>Your name</label>
        <input name="your_name"
               placeholder="Your name"
               required>

        <label>Her name</label>
        <input name="her_name"
               placeholder="Her name"
               required>

        <label>Your personal message</label>
        <textarea name="message"
                  placeholder="Write your special message..."></textarea>

        <div class="section-title">📸 OUR MEMORIES</div>

        <div class="upload-box">
            <label>Choose your photos</label>
            <input type="file" name="photos"
                   accept=".jpg,.jpeg,.png,.webp,.gif"
                   multiple>
            <p>JPG, JPEG, PNG, WEBP and GIF</p>
        </div>

        <div class="upload-box">
            <label>Choose your videos</label>
            <input type="file" name="videos"
                   accept=".mp4,.webm,.mov"
                   multiple>
            <p>MP4, WEBM and MOV</p>
        </div>

        <div class="upload-box">
            <label>Choose your music</label>
            <input type="file" name="music"
                   accept=".mp3,audio/mpeg"
                   multiple>
            <p>Upload your MP3 songs.</p>
        </div>

        <button class="main-button" type="submit">
            ❤️ CREATE OUR STORY
        </button>

    </form>

    <a class="slideshow-button" href="/slideshow">
        🎬 OPEN CINEMATIC SLIDESHOW
    </a>

    <div class="footer">
        Made with ❤️ and beautiful memories
    </div>

</div>
</body>
</html>
"""


@app.route("/")
def home():
    return redirect(url_for("create"))


@app.route("/create", methods=["GET", "POST"])
def create():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        your_name = request.form.get("your_name", "").strip()
        her_name = request.form.get("her_name", "").strip()
        message = request.form.get("message", "").strip()

        if not title or not your_name or not her_name:
            return "Please complete the required fields.", 400

        photo_count = save_uploads(
            request.files.getlist("photos"),
            PHOTO_FOLDER,
            ALLOWED_PHOTOS
        )

        music_count = save_uploads(
            request.files.getlist("music"),
            MUSIC_FOLDER,
            ALLOWED_MUSIC
        )

        video_count = save_uploads(
            request.files.getlist("videos"),
            VIDEO_FOLDER,
            ALLOWED_VIDEOS
        )

        return render_template_string("""
        <html>
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
        body {
            background: linear-gradient(135deg,#21102e,#9b326e);
            color:white;
            font-family:Arial;
            text-align:center;
            padding:60px 20px;
        }
        .box {
            max-width:500px;
            margin:auto;
            padding:30px;
            border-radius:25px;
            background:rgba(255,255,255,.12);
        }
        a {
            display:inline-block;
            margin:10px;
            padding:15px 22px;
            border-radius:30px;
            background:#ff72ad;
            color:white;
            text-decoration:none;
        }
        </style>
        </head>
        <body>
        <div class="box">
            <h1>❤️ Story uploads complete!</h1>
            <h2>{{ title }}</h2>
            <p>{{ your_name }} ❤️ {{ her_name }}</p>
            <p>{{ message }}</p>
            <p>Photos uploaded: {{ photos }}</p>
            <p>Videos uploaded: {{ videos }}</p>
            <p>Songs uploaded: {{ music }}</p>
            <a href="/slideshow">🎬 Open Slideshow</a>
            <a href="/create">Create Another Story</a>
        </div>
        </body>
        </html>
        """, title=title, your_name=your_name,
             her_name=her_name, message=message,
             photos=photo_count, videos=video_count,
             music=music_count)

    return render_template_string(PAGE)


@app.route("/media/<category>/<path:filename>")
def protected_media(category, filename):

    folders = {
        "photos": PHOTO_FOLDER,
        "music": MUSIC_FOLDER,
        "videos": VIDEO_FOLDER
    }

    folder = folders.get(category)

    if folder is None:
        abort(404)

    return send_from_directory(folder, filename)


@app.route("/slideshow")
def slideshow():

    photos = sorted(
        f for f in os.listdir(PHOTO_FOLDER)
        if allowed_file(f, ALLOWED_PHOTOS)
    )

    videos = sorted(
        f for f in os.listdir(VIDEO_FOLDER)
        if allowed_file(f, ALLOWED_VIDEOS)
    )

    music = sorted(
        f for f in os.listdir(MUSIC_FOLDER)
        if allowed_file(f, ALLOWED_MUSIC)
    )

    memories = []

    for filename in photos:
        memories.append({
            "type": "photo",
            "src": url_for(
                "protected_media",
                category="photos",
                filename=filename
            ),
            "caption": os.path.splitext(filename)[0]
        })

    for filename in videos:
        memories.append({
            "type": "video",
            "src": url_for(
                "protected_media",
                category="videos",
                filename=filename
            ),
            "caption": os.path.splitext(filename)[0]
        })

    songs = []

    for filename in music:
        songs.append({
            "title": os.path.splitext(filename)[0],
            "src": url_for(
                "protected_media",
                category="music",
                filename=filename
            )
        })

    return render_template(
        "slideshow.html",
        memories=memories,
        songs=songs
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )