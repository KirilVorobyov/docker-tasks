import random

from flask import Flask, render_template

app = Flask(__name__)

# Фото з Lorem Picsum: тварини та природа
IMAGE_IDS = [10, 15, 29, 237, 1003, 1015, 1018, 1025]
images = [f"https://picsum.photos/id/{i}/800/500" for i in IMAGE_IDS]


@app.route("/")
def index():
    return render_template("index.html", url=random.choice(images))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
