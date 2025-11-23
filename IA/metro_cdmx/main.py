import customtkinter as ctk
from PIL import Image
from metro_grafo import crear_grafo, dibujar_grafo, ruta_mas_corta
import networkx as nx

# ----------------------------
# CONFIGURACIÓN DE LA APP
# ----------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Metro CDMX - Visualizador")
app.geometry("900x600")

frame = ctk.CTkFrame(app, corner_radius=15)
frame.pack(padx=20, pady=20, fill="both", expand=True)

# Logo (opcional)
try:
    logo = ctk.CTkImage(dark_image=Image.open("assets/logo_metro.png"), size=(100, 100))
    label_logo = ctk.CTkLabel(frame, image=logo, text="")
    label_logo.pack(pady=(10, 5))
except Exception:
    pass

titulo = ctk.CTkLabel(frame, text="🚇 Red del Metro de la Ciudad de México",
                      font=ctk.CTkFont(size=22, weight="bold"))
titulo.pack(pady=15)

G = crear_grafo()

resultado = ctk.CTkLabel(frame, text="", font=ctk.CTkFont(size=14))
resultado.pack(pady=10)

# ----------------------------
# VARIABLES GLOBALES
# ----------------------------
frame_ruta = None
entrada_origen = None
entrada_destino = None
boton_confirmar = None
boton_cerrar_ruta = None


# ----------------------------
# FUNCIONES
# ----------------------------
def mostrar_mapa():
    """Dibuja el mapa completo"""
    try:
        dibujar_grafo(G)  # Pasar G como parámetro
    except Exception as e:
        resultado.configure(text=f"⚠️ Error: {str(e)}")


def limpiar_seccion_ruta():
    """Limpia la sección de cálculo de ruta"""
    global frame_ruta, entrada_origen, entrada_destino, boton_confirmar, boton_cerrar_ruta

    if frame_ruta:
        frame_ruta.destroy()
        frame_ruta = None

    entrada_origen = None
    entrada_destino = None
    boton_confirmar = None
    boton_cerrar_ruta = None

    resultado.configure(text="")


def pedir_estaciones():
    """Muestra los campos solo una vez"""
    global frame_ruta, entrada_origen, entrada_destino, boton_confirmar, boton_cerrar_ruta

    if frame_ruta:
        return  # ya están mostrados

    # Crear frame para la sección de ruta
    frame_ruta = ctk.CTkFrame(frame, corner_radius=10)
    frame_ruta.pack(pady=15, padx=20, fill="x")

    label_instrucciones = ctk.CTkLabel(frame_ruta,
                                       text="Ingresa las estaciones para calcular la ruta más corta:",
                                       font=ctk.CTkFont(size=14, weight="bold"))
    label_instrucciones.pack(pady=10)

    entrada_origen = ctk.CTkEntry(frame_ruta,
                                  placeholder_text="Ejemplo: Observatorio",
                                  width=300, height=35)
    entrada_origen.pack(pady=5)

    entrada_destino = ctk.CTkEntry(frame_ruta,
                                   placeholder_text="Ejemplo: Balderas",
                                   width=300, height=35)
    entrada_destino.pack(pady=5)

    # Frame para botones de ruta
    frame_botones_ruta = ctk.CTkFrame(frame_ruta, fg_color="transparent")
    frame_botones_ruta.pack(pady=10)

    boton_confirmar = ctk.CTkButton(frame_botones_ruta,
                                    text="✅ Calcular Ruta y Mostrar Mapa",
                                    command=calcular_ruta,
                                    width=220, height=35)
    boton_confirmar.pack(side="left", padx=10)

    boton_cerrar_ruta = ctk.CTkButton(frame_botones_ruta,
                                      text="❌ Cerrar",
                                      command=limpiar_seccion_ruta,
                                      fg_color="#666666",
                                      hover_color="#444444",
                                      width=100, height=35)
    boton_cerrar_ruta.pack(side="left", padx=10)


def calcular_ruta():
    """Calcula la ruta más corta y muestra el mapa AUTOMÁTICAMENTE"""
    origen = entrada_origen.get().strip()
    destino = entrada_destino.get().strip()

    if not origen or not destino:
        resultado.configure(text="⚠️ Escribe estación de origen y destino.")
        return

    ruta = ruta_mas_corta(G, origen, destino)
    if not ruta:
        resultado.configure(text="❌ No se encontró ruta entre esas estaciones.")
        return

    # Calcular tiempo total
    total = 0
    for i in range(len(ruta) - 1):
        total += G[ruta[i]][ruta[i + 1]]["weight"]

    # Limpiar la sección de ruta automáticamente
    limpiar_seccion_ruta()

    # Mostrar mensaje breve
    minutos = int(total // 60)
    segundos = int(total % 60)
    resultado.configure(text=f"🗺️ Mostrando mapa con ruta: {origen} → {destino}")

    # MOSTRAR MAPA AUTOMÁTICAMENTE con la ruta
    try:
        dibujar_grafo(G, ruta=ruta, tiempo_total=total)
    except Exception as e:
        resultado.configure(text=f"⚠️ Error al mostrar el mapa: {str(e)}")


# ----------------------------
# BOTONES PRINCIPALES
# ----------------------------
boton_mapa = ctk.CTkButton(frame, text="🗺️ Mostrar Mapa del Metro",
                           command=mostrar_mapa, width=250, height=40)
boton_mapa.pack(pady=10)

boton_ruta = ctk.CTkButton(frame, text="🚆 Calcular Ruta Más Corta",
                           command=pedir_estaciones, width=250, height=40)
boton_ruta.pack(pady=10)

boton_salir = ctk.CTkButton(frame, text="Salir", command=app.quit,
                            fg_color="red", hover_color="#aa0000", width=200)
boton_salir.pack(pady=20)

app.mainloop()