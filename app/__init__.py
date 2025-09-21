from flask import Flask
from .controllers import controllers

def create_app():
    app = Flask(__name__)



    from .views import views
    
    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(controllers, url_prefix='/')


    return app