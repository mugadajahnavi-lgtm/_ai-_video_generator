from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Video Generator</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #0f172a;
            color: white;
        }

        .container {
            max-width: 600px;
            margin: auto;
            padding: 25px;
        }

        h1 {
            text-align: center;
        }

        .card {
            background: #1e293b;
            padding: 20px;
            border-radius: 18px;
        }

        label {
            display: block;
            margin-top: 18px;
            margin-bottom: 8px;
        }

        textarea,
        select {
            width: 100%;
            padding: 13px;
            border-radius: 10px;
            border: none;
            font-size: 16px;
        }

        textarea {
            height: 100px;
        }

        button {
            width: 100%;
            padding: 15px;
            margin-top: 22px;
            border: none;
            border-radius: 10px;
            background: #6366f1;
            color: white;
            font-size: 18px;
            font-weight: bold;
        }

        .result {
            margin-top: 25px;
            padding: 15px;
            background: #0f172a;
            border-radius: 12px;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>🎬 AI Video Generator</h1>

    <div class="card">

        <form method="POST">

            <label>Enter your video topic</label>

            <textarea
                name="topic"
                placeholder="Example: 5 amazing facts about space"
                required
            >{{ topic }}</textarea>

            <label>Language</label>

            <select name="language">
                <option>English</option>
                <option>Telugu</option>
                <option>Hindi</option>
            </select>

            <label>Video Style</label>

            <select name="style">
                <option>Educational</option>
                <option>Motivational</option>
                <option>Facts</option>
                <option>Story</option>
            </select>

            <button type="submit">
                ✨ Generate Video
            </button>

        </form>

        {% if topic %}

        <div class="result">

            <h2>✅ Video Request Created</h2>

            <p>
                Topic: {{ topic }}
            </p>

            <p>
                Language: {{ language }}
            </p>

            <p>
                Style: {{ style }}
            </p>

            <p>
                Your video generation system is ready for the AI API connection.
            </p>

        </div>

        {% endif %}

    </div>

</div>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():

    topic = ""
    language = "English"
    style = "Educational"

    if request.method == "POST":

        topic = request.form.get("topic", "")
        language = request.form.get("language", "English")
        style = request.form.get("style", "Educational")

    return render_template_string(
        HTML,
        topic=topic,
        language=language,
        style=style
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )
