from flask import Flask, render_template

app = Flask(__name__)

# 1. 메인 홈페이지
@app.route('/')
def home():
    return render_template('index.html')

# 2. 로그인 페이지
@app.route('/login')
def login():
    return render_template('login.html')

# 3. 글로벌 K-pop
@app.route('/kpop')
def kpop():
    return render_template('kpop.html')

# 4. 회장님 비밀 일기장
@app.route('/diary')
def diary():
    return render_template('diary.html')

# 5. 재미있는 수학 퀴즈
@app.route('/math')
def math():
    return render_template('reading.html')

# 6. 슬라임 연구소
@app.route('/slime')
def slime():
    return render_template('slime copy.html')

# 외부 기기 접속 허용 설정
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)