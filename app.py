from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>CI/CD Automation Dashboard</title>
        <style>
            body{
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg,#1e3c72,#2a5298);
                color:white;
                text-align:center;
                padding-top:80px;
            }

            .card{
                width:700px;
                margin:auto;
                background:white;
                color:black;
                padding:30px;
                border-radius:15px;
                box-shadow:0px 4px 20px rgba(0,0,0,0.3);
            }

            h1{
                color:#2a5298;
            }

            .status{
                color:green;
                font-weight:bold;
                font-size:24px;
            }

            .tech{
                margin-top:20px;
                font-size:18px;
            }

            .footer{
                margin-top:25px;
                color:gray;
            }
        </style>
    </head>

    <body>

        <div class="card">

            <h1>CI/CD Pipeline Automation</h1>

            <h2>DevOps Project Dashboard</h2>

            <p class="status">
                Deployment Successful ✅
            </p>

            <hr>

            <div class="tech">
                <p><b>Version:</b> 3</p>
                <p><b>CI Tool:</b> GitHub Actions</p>
                <p><b>CD Tool:</b> Render</p>
                <p><b>Language:</b> Python Flask</p>
            </div>

            <div class="footer">
                Continuous Integration + Continuous Deployment Demonstration
            </div>

        </div>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run()