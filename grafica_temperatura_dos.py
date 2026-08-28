import serial
import time
import matplotlib.pyplot as plt

PUERTO = '/dev/ttyACM0' 
BAUDIOS = 115200 

tiempos = []
temperaturas = []
tiempo_inicio = time.time()
limite_actual = 28.5 # Valor inicial referencial

plt.ion()
fig, ax = plt.subplots()

print("Buscando señal de la micro:bit...")

try:
    with serial.Serial(PUERTO, BAUDIOS, timeout=1) as ser:
        print("¡Conectado! Leyendo datos...")
        
        while True:
            linea_cruda = ser.readline().decode('utf-8').strip()
            
            if linea_cruda:
                try:
                    # 1. Separar el texto recibido usando la coma como divisor
                    datos = linea_cruda.split(',')
                    
                    # 2. Asegurarnos de que llegaron exactamente dos valores
                    if len(datos) == 2:
                        temp = float(datos[0])
                        limite_actual = float(datos[1])
                        
                        tiempo_actual = time.time() - tiempo_inicio
                        
                        tiempos.append(tiempo_actual)
                        temperaturas.append(temp)
                        
                        tiempos = tiempos[-30:]
                        temperaturas = temperaturas[-30:]
                        
                        ax.clear()
                        ax.plot(tiempos, temperaturas, marker='o', color='red', linestyle='-')
                        
                        # 3. Dibujar la línea usando el límite dinámico de la micro:bit
                        ax.axhline(y=limite_actual, color='orange', linestyle='--', label=f'Límite ({limite_actual}°C)')
                        ax.legend(loc='upper left')
                        min_y = min(temperaturas) - 1.0 
                        max_y = max(max(temperaturas), limite_actual) + 1.0 
                        ax.set_ylim(min_y, max_y)
                        ax.set_title('Termostato Interactivo en Tiempo Real')
                        ax.set_xlabel('Tiempo (segundos)')
                        ax.set_ylabel('Temperatura (°C)')
                        
                        plt.pause(0.1) 
                        
                except ValueError:
                    # Si algo interfiere en la comunicación, simplemente lo salta
                    pass 

except KeyboardInterrupt:
    print("Lectura detenida por el usuario.")
except serial.SerialException:
    print(f"Error: No se encontró la micro:bit en {PUERTO}.")