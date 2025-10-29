from flask import Flask
from config import Config
from models.database import create_tables



def create_app():
    app = Flask(__name__, template_folder='views')
    app.config.from_object(Config)

    from controllers.auth_controller import bp as auth_controller
    app.register_blueprint(auth_controller, url_prefix='/auth')

    from controllers.dashboard_controller import bp as dashboard_controller
    app.register_blueprint(dashboard_controller)

    from controllers.tareas_controller import bp as tareas_controller
    app.register_blueprint(tareas_controller, url_prefix='/tareas')

    with app.app_context():
        create_tables()

    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
