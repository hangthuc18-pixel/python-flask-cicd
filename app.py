import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="vi">
    <head>
        <meta charset="UTF-8">
        <title>Python Flask CI/CD Demo</title>
        <style>
            body { font-family: Arial, sans-serif; max-width: 700px; margin: 50px auto; line-height: 1.6; }
            .card { border: 1px solid #ddd; border-radius: 8px; padding: 20px; background: #f9f9f9; }
            h1 { color: #0d6efd; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Triển khai tự động Python Flask thành công!</h1>
            <p><strong>Sinh viên thực hiện:</strong> Hàng Minh Thức</p>
            <p><strong>GitHub:</strong> hangthuc18-pixel</p>
            <p><strong>Phiên bản CI/CD:</strong> v1.0 - Auto Deploy từ nhánh main</p>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)