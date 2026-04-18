from flask import Flask, jsonify
from threading import Thread
import time
import os

# Crear la aplicación Flask
app = Flask(__name__)

# Obtener el puerto desde variables de entorno (Render usa esto)
PORT = int(os.environ.get('PORT', 8080))

@app.route('/')
def home():
    """Ruta principal - verifica que el servidor web funciona"""
    return jsonify({
        "status": "online",
        "bot": "activo",
        "message": "El bot de Discord está funcionando correctamente",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "uptime": get_uptime()
    })

@app.route('/health')
def health():
    """Ruta de salud para monitoreo (UptimeRobot)"""
    return "OK", 200

@app.route('/ping')
def ping():
    """Ruta de ping para verificar conexión"""
    return "pong", 200

@app.route('/status')
def status():
    """Ruta de estado detallado"""
    return jsonify({
        "status": "healthy",
        "bot": "running",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    })

# Variable para trackear el tiempo de inicio
start_time = time.time()

def get_uptime():
    """Calcula el tiempo que lleva funcionando el bot"""
    elapsed = time.time() - start_time
    hours = int(elapsed // 3600)
    minutes = int((elapsed % 3600) // 60)
    seconds = int(elapsed % 60)
    return f"{hours}h {minutes}m {seconds}s"

def run():
    """Ejecuta el servidor Flask"""
    try:
        # Ejecutar en el puerto correcto
        app.run(host='0.0.0.0', port=PORT, debug=False, use_reloader=False)
    except Exception as e:
        print(f"⚠️ Error en el servidor web: {e}")

def keep_alive():
    """Inicia el servidor web en un hilo separado"""
    # Crear un hilo para el servidor web
    t = Thread(target=run)
    t.daemon = True  # El hilo se cierra cuando el programa principal termina
    t.start()
    print(f"✅ Servidor web iniciado en el puerto {PORT}")
    print(f"📡 URL para monitoreo: https://https://discord-rpg-bot--venriquezanzole.replit.app")