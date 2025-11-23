# metro_grafo.py
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import numpy as np
import os

# ----------------------------
# CONFIGURACIÓN GLOBAL
# ----------------------------
velocidad = 34  # km/h
arranque_frenado = 34  # segundos


def peso_por_distancia(dist_m):
    """Convierte distancia (m) a tiempo estimado (segundos)"""
    dist_km = dist_m / 1000.0
    tiempo_base = (dist_km / velocidad) * 3600
    return tiempo_base + arranque_frenado


def crear_grafo():
    """Crea el grafo del Metro CDMX"""
    G = nx.Graph()

    # Línea 1
    linea1 = [("Observatorio", "Tacubaya", 1262),
              ("Tacubaya", "Juanacatlán", 1158),
              ("Juanacatlán", "Chapultepec", 973),
              ("Chapultepec", "Sevilla", 501),
              ("Sevilla", "Insurgentes", 645),
              ("Insurgentes", "Cuauhtemoc", 793),
              ("Cuauhtemoc", "Balderas", 409)]

    # Línea 3
    linea3 = [("Universidad", "Copilco", 1306),
              ("Copilco", "M. A. De Quevedo", 1295),
              ("M. A. De Quevedo", "Viveros", 824),
              ("Viveros", "Coyoacan", 908),
              ("Coyoacan", "Zapata", 1153),
              ("Zapata", "Division del Norte", 794),
              ("Division del Norte", "Eugenia", 715),
              ("Eugenia", "Etiopía", 950),
              ("Etiopía", "Centro Médico", 1119),
              ("Centro Médico", "Hospital General", 653),
              ("Hospital General", "Los Niños Heroes", 559),
              ("Los Niños Heroes", "Balderas", 665),
              ("Balderas", "Juarez", 659)]

    # Línea 7
    linea7 = [("Barranca del Muerto", "Mixcoac", 1476),
              ("Mixcoac", "San Antonio", 788),
              ("San Antonio", "San Pedro de los Pinos", 606),
              ("San Pedro de los Pinos", "Tacubaya", 1084),
              ("Tacubaya", "Constituyentes", 1005),
              ("Constituyentes", "Auditorio", 1430),
              ("Auditorio", "Polanco", 812)]

    # Línea 9
    linea9 = [("Tacubaya", "Patriotismo", 1133),
              ("Patriotismo", "Chilpancingo", 955),
              ("Chilpancingo", "Centro Médico", 1152),
              ("Centro Médico", "Lazaro Cardenas", 1059)]

    # Línea 12
    linea12 = [("Mixcoac", "Insurgentes Sur", 651),
               ("Insurgentes Sur", "Hospital 20 de Noviembre", 725),
               ("Hospital 20 de Noviembre", "Zapata", 450),
               ("Zapata", "Parque de los Venados", 563),
               ("Parque de los Venados", "Eje Central", 1280)]

    # Colores por línea
    colores_lineas = {
        "Línea 1": "#FF3B3B",
        "Línea 3": "#3CB44B",
        "Línea 7": "#FFA500",
        "Línea 9": "#4363D8",
        "Línea 12": "#911EB4"
    }

    # Agregar aristas con color de línea
    for a, b, dist in linea1:
        G.add_edge(a, b, weight=peso_por_distancia(dist), color=colores_lineas["Línea 1"])
    for a, b, dist in linea3:
        G.add_edge(a, b, weight=peso_por_distancia(dist), color=colores_lineas["Línea 3"])
    for a, b, dist in linea7:
        G.add_edge(a, b, weight=peso_por_distancia(dist), color=colores_lineas["Línea 7"])
    for a, b, dist in linea9:
        G.add_edge(a, b, weight=peso_por_distancia(dist), color=colores_lineas["Línea 9"])
    for a, b, dist in linea12:
        G.add_edge(a, b, weight=peso_por_distancia(dist), color=colores_lineas["Línea 12"])

    # Mapa auxiliar para ignorar mayúsculas
    G.graph["lower_map"] = {n.lower(): n for n in G.nodes()}
    return G


def crear_layout_ordenado():
    """Crea un layout ordenado y organizado para evitar solapamientos"""

    # Definir posiciones manuales para un layout limpio y organizado
    pos = {}

    # Línea 1 (horizontal superior)
    pos["Observatorio"] = (0, 4)
    pos["Tacubaya"] = (1, 4)
    pos["Juanacatlán"] = (2, 4)
    pos["Chapultepec"] = (3, 4)
    pos["Sevilla"] = (4, 4)
    pos["Insurgentes"] = (5, 4)
    pos["Cuauhtemoc"] = (6, 4)
    pos["Balderas"] = (7, 4)

    # Línea 3 (vertical izquierda)
    pos["Universidad"] = (1, 0)
    pos["Copilco"] = (1, 0.5)
    pos["M. A. De Quevedo"] = (1, 1)
    pos["Viveros"] = (1, 1.5)
    pos["Coyoacan"] = (1, 2)
    pos["Zapata"] = (1, 2.5)
    pos["Division del Norte"] = (1, 3)
    pos["Eugenia"] = (1.5, 3.2)
    pos["Etiopía"] = (2, 3.4)
    pos["Centro Médico"] = (3, 3.4)
    pos["Hospital General"] = (4, 3.4)
    pos["Los Niños Heroes"] = (5, 3.4)
    pos["Juarez"] = (8, 4)

    # Línea 7 (desde Barranca del Muerto hasta Polanco)
    pos["Barranca del Muerto"] = (0.5, 2)
    pos["Mixcoac"] = (1.5, 2.5)
    pos["San Antonio"] = (2.2, 3)
    pos["San Pedro de los Pinos"] = (2.8, 3.5)
    # Tacubaya ya está definida
    pos["Constituyentes"] = (1.2, 4.5)
    pos["Auditorio"] = (2.5, 4.8)
    pos["Polanco"] = (3.8, 4.8)

    # Línea 9 (conexiones desde Tacubaya)
    # Tacubaya ya está definida
    pos["Patriotismo"] = (1.5, 3.8)
    pos["Chilpancingo"] = (2.5, 3.6)
    # Centro Médico ya está definido
    pos["Lazaro Cardenas"] = (4, 3.2)

    # Línea 12 (desde Mixcoac)
    # Mixcoac ya está definida
    pos["Insurgentes Sur"] = (2, 2.2)
    pos["Hospital 20 de Noviembre"] = (2.5, 2)
    # Zapata ya está definida
    pos["Parque de los Venados"] = (1.8, 1.8)
    pos["Eje Central"] = (1.2, 1.5)

    return pos


def ruta_mas_corta(G, origen, destino):
    """Calcula la ruta más corta ignorando mayúsculas"""
    lower_map = G.graph.get("lower_map", {})
    origen_real = lower_map.get(origen.lower())
    destino_real = lower_map.get(destino.lower())

    if not origen_real or not destino_real:
        return None

    try:
        return nx.shortest_path(G, origen_real, destino_real, weight="weight")
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return None


def dibujar_grafo(G, ruta=None, tiempo_total=None):
    """Dibuja el grafo con layout ordenado - SOLO TIEMPO TOTAL"""
    # Crear figura ANTES de cualquier operación
    plt.figure(figsize=(16, 12))
    plt.style.use("dark_background")

    # Usar layout ordenado manual
    pos = crear_layout_ordenado()

    # Dibujar aristas como líneas rectas
    edge_colors = [G[u][v].get("color", "#999999") for u, v in G.edges()]
    nx.draw_networkx_edges(G, pos,
                           edge_color=edge_colors,
                           width=4,
                           alpha=0.8,
                           style='-')

    # Dibujar solo etiquetas (sin nodos cuadrados)
    nx.draw_networkx_labels(G, pos,
                            font_size=7,
                            font_color="white",
                            font_weight="bold",
                            verticalalignment="center",
                            horizontalalignment="center",
                            bbox=dict(facecolor="black",
                                      edgecolor="white",
                                      boxstyle="round,pad=0.2",
                                      alpha=0.9))

    # Resaltar la ruta más corta (si existe)
    if ruta:
        edges = list(zip(ruta, ruta[1:]))

        # Aristas del camino resaltadas en amarillo más gruesas
        nx.draw_networkx_edges(G, pos,
                               edgelist=edges,
                               width=8,
                               edge_color="#FFFF33",
                               alpha=0.95,
                               style='-')

        # Resaltar etiquetas de la ruta
        for node in ruta:
            if node in pos:
                plt.text(pos[node][0], pos[node][1], node,
                         fontsize=8, fontweight="bold", color="black",
                         verticalalignment="center",
                         horizontalalignment="center",
                         bbox=dict(facecolor="#FFFF33",
                                   edgecolor="black",
                                   boxstyle="round,pad=0.3",
                                   alpha=0.95))

        # Resaltar origen (verde) y destino (rojo)
        if len(ruta) > 0:
            origen = ruta[0]
            plt.text(pos[origen][0], pos[origen][1], origen,
                     fontsize=8, fontweight="bold", color="black",
                     verticalalignment="center",
                     horizontalalignment="center",
                     bbox=dict(facecolor="#00FF00",
                               edgecolor="black",
                               boxstyle="round,pad=0.4",
                               alpha=0.95))

        if len(ruta) > 1:
            destino = ruta[-1]
            plt.text(pos[destino][0], pos[destino][1], destino,
                     fontsize=8, fontweight="bold", color="black",
                     verticalalignment="center",
                     horizontalalignment="center",
                     bbox=dict(facecolor="#FF3333",
                               edgecolor="black",
                               boxstyle="round,pad=0.4",
                               alpha=0.95))

    # TÍTULO CON INFORMACIÓN COMPLETA
    if ruta and tiempo_total:
        minutos = int(tiempo_total // 60)
        segundos = int(tiempo_total % 60)
        texto_tiempo = f"{minutos} minutos {segundos} segundos"

        titulo_texto = f"🚇 Ruta Metro CDMX: {ruta[0]} → {ruta[-1]} | ⏱️ Tiempo: {texto_tiempo}"
    else:
        titulo_texto = "🚇 Red del Metro CDMX - Mapa Completo"

    plt.title(titulo_texto, fontsize=16, fontweight="bold", color="white", pad=20)

    # INFORMACIÓN SIMPLIFICADA - SOLO TIEMPO TOTAL
    if ruta and tiempo_total:
        minutos = int(tiempo_total // 60)
        segundos = int(tiempo_total % 60)
        texto_tiempo = f"{minutos} min {segundos} s"

        info_texto = [
            f"📍 RUTA CALCULADA",
            f"🟢 Origen: {ruta[0]}",
            f"🔴 Destino: {ruta[-1]}",
            f"⏱️ Tiempo total: {texto_tiempo}",
            f"🚉 Estaciones: {len(ruta)}",
            f"📈 Distancia aprox.: {tiempo_total * velocidad / 3600:.1f} km"
        ]

        # Mostrar información en el mapa
        for i, texto in enumerate(info_texto):
            plt.text(0.02, 0.90 - i * 0.04, texto,
                     transform=plt.gca().transAxes,
                     fontsize=10,
                     color='white',
                     bbox=dict(facecolor='black', alpha=0.85, boxstyle='round,pad=0.4'),
                     fontweight='bold')

    # Leyenda de líneas
    leyenda_texto = [
        "Línea 1: 🔴 Roja",
        "Línea 3: 🟢 Verde",
        "Línea 7: 🟠 Naranja",
        "Línea 9: 🔵 Azul",
        "Línea 12: 🟣 Morada"
    ]

    for i, texto in enumerate(leyenda_texto):
        plt.text(0.65, 0.95 - i * 0.03, texto,
                 transform=plt.gca().transAxes,
                 fontsize=10,
                 color='white',
                 bbox=dict(facecolor='black', alpha=0.7, boxstyle='round,pad=0.5'))

    # Logo en esquina superior derecha
    logo_path = os.path.join(os.path.dirname(__file__), "logo_metro.png")
    if os.path.exists(logo_path):
        img = mpimg.imread(logo_path)
        ax = plt.gca()
        newax = plt.axes([0.85, 0.85, 0.12, 0.12], anchor='NE', zorder=1)
        newax.imshow(img)
        newax.axis("off")

    # Ajustar los límites para mejor visualización
    plt.xlim(-0.5, 8.5)
    plt.ylim(-0.5, 5.5)

    plt.axis("off")
    plt.tight_layout()

    # MOSTRAR EL MAPA INMEDIATAMENTE
    plt.show()