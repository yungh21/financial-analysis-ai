"""
간단한 테스트 서버
"""
from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>테스트 서버</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            }
            .container {
                background: white;
                padding: 50px;
                border-radius: 15px;
                text-align: center;
                box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            }
            h1 { color: #667eea; }
            p { color: #666; font-size: 18px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>✅ 서버가 정상적으로 실행되었습니다!</h1>
            <p>Flask 웹 서버가 작동 중입니다.</p>
            <p>포트: 5000</p>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    print("=" * 80)
    print("🌐 테스트 서버 시작")
    print("http://localhost:5000")
    print("=" * 80)
    app.run(debug=True, host='0.0.0.0', port=5000)

