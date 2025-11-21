
from flask import Flask
from flask_cors import CORS



from controllers.user import user
from controllers.roles import roles

app = Flask (__name__)


CORS(app)

app.register_blueprint(user)
app.register_blueprint(roles)

@app.route('/')
def home():
    return "Ruta principal funcionando"


if __name__== '__main__':
    app.run(debug=True)
