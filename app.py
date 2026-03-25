from flask import Flask, render_template, request
from routes.PromptRoutes import prompt_bp

def create_app():
    app = Flask(__name__)
 
    # Register blueprints
    app.register_blueprint(prompt_bp)

  
    return app



if __name__ == "__main__":
    app = create_app()
    app.run(debug = True)
