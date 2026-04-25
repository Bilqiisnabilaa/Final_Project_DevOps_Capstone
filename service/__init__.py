from flask import Flask
from flask_talisman import Talisman
from flask_cors import CORS

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret-key-12345'

# Setup CORS
CORS(app)

# Setup Talisman for Security Headers
talisman = Talisman(
    app,
    content_security_policy={
        'default-src': [
            '\'self\'',
        ]
    },
    force_https=False
)

import service.routes
