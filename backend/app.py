from flask import Flask, app
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)


    db_path = os.path.join(os.path.dirname(__file__), '../database/seed.db')

    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'super-secret-key'

    CORS(app)
    db.init_app(app)

    # Import routes
    from auth import auth_bp
    from attendance import attendance_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(attendance_bp, url_prefix='/api/attendance')

    with app.app_context():
        db.create_all()
    

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)