import os
import io
import base64
import random
import firebase_admin
from firebase_admin import credentials, db, exceptions
from flask import Flask, jsonify, render_template, request, redirect, url_for, session
from cachelib import SimpleCache
import qrcode

app = Flask(__name__)
app.secret_key = os.urandom(24)
cache = SimpleCache(default_timeout=60)

# Initialize Firebase
cred = credentials.Certificate('firebase-service-account.json')
firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://qrcodeauth-68444-default-rtdb.firebaseio.com/'
})


@app.route("/")
def index():
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        try:
            user_ref = db.reference(f'users/{username}')
            user = user_ref.get()

            if user and user.get('password') == password:
                session['logged_in'] = True
                session['username'] = username
                return redirect(url_for('qr'))
            elif not user:
                error = 'Usuário não encontrado. Por favor, cadastre-se.'
            else:
                error = 'Senha incorreta. Por favor, tente novamente.'

        except exceptions.NotFoundError:
            error = 'Erro de configuração: Verifique a URL do Firebase Realtime Database.'
        except Exception as e:
            error = f'Ocorreu um erro inesperado: {e}'

    return render_template('login.html', error=error)


@app.route('/register', methods=['GET', 'POST'])
def register():
    error = None
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        if not username or not password:
            error = 'Usuário e senha não podem estar em branco.'
            return render_template('register.html', error=error)

        try:
            users_ref = db.reference('users')
            if users_ref.child(username).get():
                error = 'Nome de usuário já existe. Por favor, escolha outro.'
                return render_template('register.html', error=error)

            users_ref.child(username).set({
                'password': password
            })
            return redirect(url_for('login'))
        except exceptions.NotFoundError:
            error = 'Erro de configuração: Verifique a URL do Firebase Realtime Database.'
        except Exception as e:
            error = f'Ocorreu um erro inesperado: {e}'

    return render_template('register.html', error=error)


@app.route("/qr")
def qr():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return render_template('qr.html', username=session.get('username'))


@app.route("/qrcode")
def get_qrcode():
    if not session.get('logged_in'):
        return jsonify({"error": "Unauthorized"}), 401

    qr_code = cache.get("qr_code")
    if qr_code is None:
        random_mask = random.randint(0, 7)
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
            mask_pattern=random_mask
        )
        qr.add_data(f"user:{session.get('username')}")
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")

        buf = io.BytesIO()
        img.save(buf, format='PNG')
        buf.seek(0)

        qr_code = "data:image/png;base64," + \
            base64.b64encode(buf.getvalue()).decode('utf-8')
        cache.set("qr_code", qr_code)

    return jsonify({"qr_code": qr_code})


@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    session.pop('username', None)
    return redirect(url_for('login'))


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))