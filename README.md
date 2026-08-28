# 🌡️ Monitor de Temperatura en Tiempo Real con micro:bit y Python

Este proyecto educativo demuestra cómo conectar el mundo físico con la visualización de datos. Utiliza una placa micro:bit para capturar la temperatura ambiente y la transmite por puerto serial a una Raspberry Pi 5, donde se grafica en tiempo real usando Python y Matplotlib.

## 📂 Estructura del Proyecto

*   `main.py` -> Código en MicroPython para la micro:bit. Lee el sensor integrado y envía el dato por serial.
*   `grafica_temperatura_dos.py` -> Script en Python para la Raspberry Pi / PC. Lee el puerto serial y actualiza la gráfica en vivo.
*   `requirements.txt` -> Lista de dependencias de Python necesarias.

## 🚀 Cómo usar este proyecto

1. Carga el archivo `main.py` en tu placa micro:bit.
2. En tu Raspberry Pi o PC, instala las dependencias: `pip install -r requirements.txt`
3. Ejecuta el visualizador: `python grafica_temperatura_dos.py`
