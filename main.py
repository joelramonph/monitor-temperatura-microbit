from microbit import *

limites_configurados = []
sleep(1000)

while True:
    # 1. Leer el potenciómetro
    lectura_potenciometro = pin1.read_analog()
    temperatura_pot = int(20 + ((lectura_potenciometro * 20) /1023))
    
    # 2. Control de Botones
    if button_a.was_pressed():
        limites_configurados.insert(0, temperatura_pot)
        if len(limites_configurados) > 5:
           limites_configurados.pop()
        # print("limite configurado: ", limites_configurados ) # Comentado para no ensuciar la gráfica
        
    if button_b.was_pressed():
        if len(limites_configurados) > 0:
            limites_configurados.pop(0)
            # print(limites_configurados) # Comentado
            
    # 3. Leer el sensor I2C
    i2c.write(0x38, bytearray([0xAC, 0x33, 0x00]))
    sleep(80)
    
    try:
        datos_crudos = i2c.read(0x38, 7)
        temp_cruda = ((datos_crudos[3] & 0x0F) << 16) | (datos_crudos[4] << 8) | datos_crudos[5]
        temp_real = (temp_cruda / (2**20)) * 200 - 50
    except OSError:
        temp_real = 0 
        # print("Error leyendo el sensor I2C")
        
    # 4. Determinar el límite activo (con un valor por defecto si la lista está vacía)
    if len(limites_configurados) > 0:
        limite_activo = limites_configurados[0]
    else:
        limite_activo = 28.5 # Límite por defecto al encender
        
    # 5. Evaluar las alarmas físicas (LED y Matriz)
    if temp_real > limite_activo:
        pin16.write_digital(1) # Encender LED rojo extra
        display.show(Image.NO) # Mostrar X en la pantalla
    else:
        pin16.write_digital(0) # Apagar LED
        display.clear()        # Limpiar pantalla
        
    # 6. ENVIAR DATOS A LA RASPBERRY PI (Formato: "Temperatura,Limite")
    print(str(temp_real) + "," + str(limite_activo))
    
    sleep(500)