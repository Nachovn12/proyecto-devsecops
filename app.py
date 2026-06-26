from flask import Flask, request

app = Flask(__name__)

@app.route('/hello')
def hello():
    """
    @brief Endpoint para saludar al usuario.
    @param name (str): Nombre del usuario.
    @return str: Mensaje de saludo personalizado.
    """
    name = request.args.get('name')
    return f"Hello, {name}!"

if __name__ == '__main__':
    app.run(debug=True)
