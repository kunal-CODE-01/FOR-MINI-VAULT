from flask import Flask, render_template, request, redirect, url_for, session
import os

app = Flask(__name__)

# =====================================================
# SECRET KEY
# =====================================================

# Production mein environment variable use karo.
# Local testing ke liye fallback bhi diya hai.
app.secret_key = os.environ.get(
    "SECRET_KEY",
    "for-mini-vault-secret-key"
)


# =====================================================
# HOME / LOGIN
# =====================================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# =====================================================
# UNLOCK
# =====================================================

@app.route("/unlock", methods=["POST"])
def unlock():

    name = request.form.get(
        "name",
        ""
    ).strip()

    # Correct answer
    if name.lower() == "mini":

        # Start fresh session
        session.clear()

        session["unlocked"] = True
        session["name"] = name

        return redirect(
            url_for("memories")
        )

    # Wrong answer
    return render_template(
        "index.html",
        error="Hmm... that's not the right answer ❤️ Try again."
    )


# =====================================================
# MEMORIES
# =====================================================

@app.route("/memories")
def memories():

    # User must unlock first
    if not session.get("unlocked"):

        return redirect(
            url_for("home")
        )

    return render_template(
        "memories.html"
    )


# =====================================================
# GAME
# =====================================================

@app.route("/game")
def game():

    # User must unlock first
    if not session.get("unlocked"):

        return redirect(
            url_for("home")
        )

    return render_template(
        "game.html"
    )


# =====================================================
# LETTER
# =====================================================

@app.route("/letter")
def letter():

    # User must unlock first
    if not session.get("unlocked"):

        return redirect(
            url_for("home")
        )

    return render_template(
        "letter.html"
    )


# =====================================================
# RESET
# =====================================================

@app.route("/reset")
def reset():

    session.clear()

    return redirect(
        url_for("home")
    )


# =====================================================
# HEALTH CHECK
# =====================================================

@app.route("/health")
def health():

    return {
        "status": "ok",
        "app": "For Mini Vault"
    }


# =====================================================
# RUN APPLICATION
# =====================================================

if __name__ == "__main__":

    # Render automatically provides PORT.
    # Local machine par 5000 use hoga.

    port = int(
        os.environ.get(
            "PORT",
            5000
        )
    )

    app.run(

        host="0.0.0.0",

        port=port,

        debug=False

    )