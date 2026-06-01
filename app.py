from flask import Flask, render_template

app = Flask(__name__)

# 1. 메인 홈페이지 경로
@app.route('/')
def index():
    return render_template('index.html')

# 2. 로그인 페이지 경로
@app.route('/login')
def login():
    return render_template('login.html')

# 3. K-POP 페이지 경로
@app.route('/kpop')
def kpop():
    return render_template('kpop.html')

# 모바일 등 외부 기기 접속을 허용하는 핵심 설정
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)