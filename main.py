
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from password_checker import check_password

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
    <head>
        <title>Password Security Tester</title>
        <style>
            body {
    background: linear-gradient(135deg, #071b3a, #123c69);
    color: white;
    font-family: Arial, sans-serif;
    text-align: center;
    padding: 50px;
}

h1 {
    color: #ffffff;
    font-size: 35px;
}

input {
    padding: 14px;
    width: 260px;
    border: 2px solid #4169e1;
    border-radius: 8px;
    font-size: 16px;
}

button {
    padding: 14px 22px;
    background: #4169e1;
    color: white;
    border: none;
    border-radius: 8px;
    cursor: pointer;
    margin: 5px;
}

button:hover {
    background: #27408b;
}
        </style>
    </head>
    <body>
        <h1>Password Security Tester</h1>
        <form action="/check" method="post">
            <input type="password" id="password" name="password"
       placeholder="Enter test password" required>

<button type="button" onclick="
    const p = document.getElementById('password');
    p.type = p.type === 'password' ? 'text' : 'password';
">Show / Hide</button>s
            <button type="submit">Check Password</button>
        </form>
    </body>
    </html>
    """

@app.post("/check", response_class=HTMLResponse)
def check(password: str = Form(...)):
    result = check_password(password)
    score = result["score"]
    percentage = int((score / 6) * 100)

    return f"""
    <html>
    <body style="background:#071b3a;color:white;
                 text-align:center;font-family:Arial;padding:50px">
        <h1>Password Result</h1>
        <h2>{result["strength"]}</h2>
        <p>Score: {score}/6</p>
        <div style="background:#ddd;width:300px;margin:auto;
                    height:20px;border-radius:10px">
            <div style="background:#00cc66;width:{percentage}%;
                        height:20px;border-radius:10px"></div>
        </div>
        <p>{percentage}% Strength Meter</p>
        <h3>Suggestions</h3>
        <ul style="display:inline-block;text-align:left">
            {''.join(f"<li>{s}</li>" for s in result["suggestions"])}
        </ul>
        <br><a href="/" style="color:white">Try Again</a>
    </body>
    </html>
    """
