# Jesus David Lugo Bertel 
import tkinter as tk
from tkinter import ttk

# --- 1. Variables Globales y Lógica de Control ---
# Define los estados y valores iniciales del sistema
ESTADO_MANUAL = False
ESTADO_AUTOMATICO = False
LUZ_ENCENDIDA = False
INTENSIDAD_MANUAL = 0 # Valor del slider de Intensidad
NIVEL_LUZ_AMBIENTAL = 50 # Valor de entrada simulada de Lux
UMBRAL_LUZ = 30 # Umbral para el modo automático (puedes ajustarlo)

# Variables de la Interfaz (Necesarias para la Solución de Errores)
# Estas variables serán definidas como widgets de Tkinter más adelante,
# pero las definimos aquí para hacerlas accesibles globalmente.
# NOTA: En Tkinter, es mejor inicializarlas a None y luego asignarlas.
label_estado_luz = None
slider_intensidad_actual = None
label_intensidad_valor = None
label_ambiental_valor = None
label_estado_sistema = None


# --- 2. Funciones de Actualización de la Interfaz (CORREGIDAS) ---

def actualizar_indicadores_visuales():
    """Actualiza los indicadores de estado de la luz (ON/OFF)."""
    # Aseguramos que la etiqueta existe antes de intentar configurarla
    if label_estado_luz:
        if LUZ_ENCENDIDA:
            estado = "ENCENDIDA"
            color = "green"
        else:
            estado = "APAGADA"
            color = "red"
        
        label_estado_luz.config(text=f"ESTADO DE LUZ: {estado}", bg=color)

def actualizar_indicador_intensidad(valor):
    """Actualiza la barra de intensidad actual y el texto."""
    # Aseguramos que los widgets existen
    if slider_intensidad_actual:
        slider_intensidad_actual.set(valor)
    if label_intensidad_valor:
        label_intensidad_valor.config(text=f"{valor}%")

def actualizar_estado_sistema(mensaje):
    """Actualiza el mensaje de estado en la parte inferior."""
    if label_estado_sistema:
        label_estado_sistema.config(text=f"ESTADO DEL SISTEMA: {mensaje}")


# --- 3. Lógica de Control Principal (FUNCIÓN CON EL ERROR) ---

def actualizar_logica_iluminacion():
    """Función principal que determina el estado de la luz."""
    global LUZ_ENCENDIDA, NIVEL_LUZ_AMBIENTAL
    
    # Este bloque ahora puede llamar a las funciones definidas en la Sección 2
    if ESTADO_AUTOMATICO:
        # Lógica del Modo Automático
        if NIVEL_LUZ_AMBIENTAL < UMBRAL_LUZ and not LUZ_ENCENDIDA:
            LUZ_ENCENDIDA = True
            # En modo automático, la intensidad podría ser fija o ajustarse al 100%
            actualizar_indicador_intensidad(100) # EL ERROR ESTABA AQUÍ
            actualizar_estado_sistema("AUTOMÁTICO ACTIVO (Luz Baja)") # EL ERROR ESTABA AQUÍ
        elif NIVEL_LUZ_AMBIENTAL >= UMBRAL_LUZ and LUZ_ENCENDIDA:
            LUZ_ENCENDIDA = False
            actualizar_indicador_intensidad(0) # EL ERROR ESTABA AQUÍ
            actualizar_estado_sistema("AUTOMÁTICO ACTIVO (Luz Suficiente)") # EL ERROR ESTABA AQUÍ
    
    # Actualiza el indicador visual final
    actualizar_indicadores_visuales()


# --- 4. Funciones de Callback de la Interfaz ---

def activar_manual_encender():
    """Función para el botón de Encender Manual."""
    global ESTADO_AUTOMATICO, LUZ_ENCENDIDA, ESTADO_MANUAL
    
    ESTADO_AUTOMATICO = False
    ESTADO_MANUAL = True
    LUZ_ENCENDIDA = True
    actualizar_indicador_intensidad(INTENSIDAD_MANUAL) # Usa la intensidad del slider manual
    actualizar_estado_sistema("MANUAL ACTIVO (ENCENDIDO)")
    actualizar_logica_iluminacion()

def activar_manual_apagar():
    """Función para el botón de Apagar Manual."""
    global ESTADO_AUTOMATICO, LUZ_ENCENDIDA, ESTADO_MANUAL
    
    ESTADO_AUTOMATICO = False
    ESTADO_MANUAL = True
    LUZ_ENCENDIDA = False
    actualizar_indicador_intensidad(0)
    actualizar_estado_sistema("MANUAL ACTIVO (APAGADO)")
    actualizar_logica_iluminacion()

def activar_modo_automatico():
    """Función para el botón de Modo Automático."""
    global ESTADO_AUTOMATICO, ESTADO_MANUAL
    
    ESTADO_MANUAL = False
    ESTADO_AUTOMATICO = True
    actualizar_estado_sistema("AUTOMÁTICO ACTIVO (Esperando Luz)")
    actualizar_logica_iluminacion()

def actualizar_nivel_luz_ambiental(valor):
    """Función que se llama al mover el slider de Luz Ambiental."""
    global NIVEL_LUZ_AMBIENTAL
    NIVEL_LUZ_AMBIENTAL = int(float(valor))
    # EL ERROR label_ambiental_valor no está definido se corrige con la declaración global
    if label_ambiental_valor: 
        label_ambiental_valor.config(text=f"{NIVEL_LUZ_AMBIENTAL} Lux")
    
    # Si el modo automático está activo, recalcular la lógica
    if ESTADO_AUTOMATICO:
        actualizar_logica_iluminacion()

def actualizar_intensidad_manual(valor):
    """Función que se llama al mover el slider de Intensidad Manual."""
    global INTENSIDAD_MANUAL
    INTENSIDAD_MANUAL = int(float(valor))

    # Solo actualiza la luz si está en MODO MANUAL y ENCENDIDA
    if ESTADO_MANUAL and LUZ_ENCENDIDA:
        actualizar_indicador_intensidad(INTENSIDAD_MANUAL)


# --- 5. Configuración de la Interfaz Gráfica (Tkinter) ---

# Configuración de la ventana principal
root = tk.Tk()
root.title("Control de Iluminación - Sala Domótica")
root.geometry("600x650")
root.resizable(False, False)

# Estilos (para una apariencia un poco más limpia)
style = ttk.Style(root)
style.theme_use('clam')
style.configure('TButton', font=('Arial', 10, 'bold'), padding=10)
style.configure('TLabel', font=('Arial', 10), background='#F0F0F0')

# Marco Principal
main_frame = ttk.Frame(root, padding="20 20 20 20")
main_frame.pack(fill='both', expand=True)

## Título
ttk.Label(main_frame, text="CONTROL DE ILUMINACIÓN - SALA", font=('Arial', 16, 'bold')).pack(pady=10)

# --- A. Sección de Botones de Modo ---
button_frame = ttk.Frame(main_frame, padding="10")
button_frame.pack(fill='x', pady=10)

# Botón Encender Manual
ttk.Button(button_frame, text="💡 ENCENDER MANUAL", command=activar_manual_encender, style='TButton', 
           width=20).grid(row=0, column=0, padx=5)

# Botón Apagar Manual
ttk.Button(button_frame, text="❌ APAGAR MANUAL", command=activar_manual_apagar, style='TButton', 
           width=20).grid(row=0, column=1, padx=5)

# Botón Modo Automático
ttk.Button(button_frame, text="⚙️ MODO AUTOMÁTICO", command=activar_modo_automatico, style='TButton', 
           width=20).grid(row=0, column=2, padx=5)

# --- B. Sección de Entradas y Simulación ---
input_frame = ttk.LabelFrame(main_frame, text="Simulación de Entrada / Control Manual", padding="15")
input_frame.pack(fill='x', pady=20)

# 1. Slider de Nivel de Luz Ambiental (Simulado)
ttk.Label(input_frame, text="Nivel de Luz Ambiental (Lux):", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5)
slider_ambiental = ttk.Scale(input_frame, from_=0, to=100, orient='horizontal', length=300, 
                             command=actualizar_nivel_luz_ambiental)
slider_ambiental.set(NIVEL_LUZ_AMBIENTAL)
slider_ambiental.grid(row=0, column=1, padx=10)
# ASIGNACIÓN GLOBAL: Corrigiendo el error 'label_ambiental_valor no está definido'
label_ambiental_valor = ttk.Label(input_frame, text=f"{NIVEL_LUZ_AMBIENTAL} Lux") 
label_ambiental_valor.grid(row=0, column=2)

# 2. Slider de Intensidad Manual (Simulado para Control Manual)
ttk.Label(input_frame, text="Intensidad Manual (%):", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', pady=5)
slider_intensidad_manual = ttk.Scale(input_frame, from_=0, to=100, orient='horizontal', length=300, 
                                     command=actualizar_intensidad_manual)
slider_intensidad_manual.set(INTENSIDAD_MANUAL)
slider_intensidad_manual.grid(row=1, column=1, padx=10)
ttk.Label(input_frame, text="%").grid(row=1, column=2)

# --- C. Sección de Indicadores de Salida ---
output_frame = ttk.LabelFrame(main_frame, text="Indicadores de Salida", padding="15")
output_frame.pack(fill='x', pady=20)

# 1. Indicador de Estado ON/OFF
# ASIGNACIÓN GLOBAL: Corrigiendo el error 'label_estado_luz no está definido'
label_estado_luz = tk.Label(output_frame, text="ESTADO DE LUZ: APAGADA", font=('Arial', 14, 'bold'), 
                            padx=10, pady=10, bg='red', fg='white')
label_estado_luz.pack(fill='x', pady=10)

# 2. Indicador de Nivel de Intensidad Actual
ttk.Label(output_frame, text="Nivel de Intensidad Actual:", font=('Arial', 10, 'bold')).pack(pady=5)

# Barra deslizante (solo visual) para la intensidad actual
# ASIGNACIÓN GLOBAL: Corrigiendo el error 'slider_intensidad_actual no está definido'
slider_intensidad_actual = ttk.Scale(output_frame, from_=0, to=100, orient='horizontal', length=400)
slider_intensidad_actual.set(0) # Inicialmente en 0%
slider_intensidad_actual.pack(pady=5)

# Etiqueta del valor de intensidad actual
# ASIGNACIÓN GLOBAL: Corrigiendo el error 'label_intensidad_valor no está definido'
label_intensidad_valor = ttk.Label(output_frame, text="0%", font=('Arial', 12, 'bold'))
label_intensidad_valor.pack()

# --- D. Indicador de Estado General del Sistema ---
# ASIGNACIÓN GLOBAL: Corrigiendo el error 'label_estado_sistema no está definido'
label_estado_sistema = tk.Label(root, text="ESTADO DEL SISTEMA: APAGADO INICIAL", 
                                font=('Arial', 12, 'italic'), fg='blue', pady=10)
label_estado_sistema.pack(fill='x')


# --- 6. Inicialización y Bucle Principal ---

# Inicializar los indicadores visuales al cargar la aplicación
actualizar_indicadores_visuales()
actualizar_indicador_intensidad(0)

# Iniciar el bucle de la aplicación
root.mainloop()