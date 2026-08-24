import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

# Crear carpeta datos si no existe
os.makedirs('datos', exist_ok=True)

def generar_datos():
    print("🔄 Generando banco de datos para Frutas Don Adrián...")
    print("⏳ Esto puede tomar unos segundos...")

    # ========== 1. TABLA FRUTAS (20 frutas personalizadas) ==========
    print("📝 Creando tabla de frutas...")
    frutas_data = [
        (1, 'Granada', 120),
        (2, 'Maracuyá', 85),
        (3, 'Higo', 140),
        (4, 'Tuna', 210),
        (5, 'Arándano', 95),
        (6, 'Pitaya', 60),
        (7, 'Mamey', 115),
        (8, 'Chicozapote', 70),
        (9, 'Carambola', 130),
        (10, 'Níspero', 90),
        (11, 'Guanábana', 50),
        (12, 'Toronja', 180),
        (13, 'Lima', 230),
        (14, 'Cereza Negra', 105),
        (15, 'Frambuesa Silvestre', 80),
        (16, 'Mora Azul', 150),
        (17, 'Mandarina Imperial', 200),
        (18, 'Ciruela Roja', 170),
        (19, 'Durazno Amarillo', 125),
        (20, 'Manzana Verde', 190)
    ]

    df_frutas = pd.DataFrame(frutas_data, columns=['id_fruta', 'nom_fruta', 'existencia'])

    # ========== 2. TABLA CLIENTES (10 clientes personalizados) ==========
    print("👥 Creando tabla de clientes...")
    clientes_data = [
        (1, 'Valeria Domínguez'),
        (2, 'Alejandro Marín'),
        (3, 'Regina Morales'),
        (4, 'Esteban Garza'),
        (5, 'Ximena Villalobos'),
        (6, 'Gabriel Alcocer'),
        (7, 'Renata Sepúlveda'),
        (8, 'Mauricio Cárdenas'),
        (9, 'Jimena Palacios'),
        (10, 'Damián Orozco')
    ]

    df_clientes = pd.DataFrame(clientes_data, columns=['id_cliente', 'nombre'])

    # ========== 3. TABLA VENTAS (300 registros) ==========
    print("📊 Generando 300 ventas...")
    random.seed(42)
    np.random.seed(42)

    ventas = []
    status_opciones = ['Completado', 'Completado', 'Completado', 'Cancelado']

    # Precios adaptados para las nuevas frutas
    precios = {
        'Granada': 45, 'Maracuyá': 50, 'Higo': 70, 'Tuna': 30,
        'Arándano': 90, 'Pitaya': 110, 'Mamey': 65, 'Chicozapote': 55,
        'Carambola': 40, 'Níspero': 35, 'Guanábana': 80, 'Toronja': 25,
        'Lima': 20, 'Cereza Negra': 120, 'Frambuesa Silvestre': 95, 
        'Mora Azul': 85, 'Mandarina Imperial': 30, 'Ciruela Roja': 35, 
        'Durazno Amarillo': 45, 'Manzana Verde': 28
    }

    fecha_inicio = datetime.now() - timedelta(days=30)

    for i in range(1, 301):
        fecha = fecha_inicio + timedelta(days=random.randint(0, 29))
        id_cliente = random.randint(1, 10)
        fruta = random.choice(df_frutas['nom_fruta'].tolist())

        # Unidades lógicas según el tipo de fruta
        if fruta in ['Pitaya', 'Guanábana', 'Mamey']:
            cantidad = random.randint(1, 5)
            unidad = 'pieza'
        elif fruta in ['Arándano', 'Cereza Negra', 'Frambuesa Silvestre', 'Mora Azul']:
            cantidad = random.randint(200, 1000)
            unidad = 'gramos'
        else:
            cantidad = random.randint(1, 10)
            unidad = 'kg'

        status = random.choice(status_opciones)

        ventas.append({
            'id_venta': i,
            'fecha_de_venta': fecha,
            'cantidad': cantidad,
            'fruta': fruta,
            'unidad': unidad,
            'status': status,
            'id_cliente': id_cliente
        })

    df_ventas = pd.DataFrame(ventas)

    # ========== GUARDAR ==========
    print("💾 Guardando archivos...")

    df_frutas.to_csv('datos/frutas.csv', index=False)
    df_clientes.to_csv('datos/clientes.csv', index=False)
    df_ventas.to_csv('datos/ventas.csv', index=False)

    df_completo = df_ventas.merge(df_frutas, left_on='fruta', right_on='nom_fruta')
    df_completo = df_completo.merge(df_clientes, on='id_cliente')
    df_completo['precio'] = df_completo['fruta'].map(precios)
    df_completo['ingresos'] = df_completo['cantidad'] * df_completo['precio']
    df_completo.to_csv('datos/datos_completos.csv', index=False)

    print("\n✅ ¡DATOS GENERADOS CON ÉXITO!")
    print(f"   📊 {len(df_frutas)} frutas registradas")
    print(f"   👥 {len(df_clientes)} clientes registrados")
    print(f"   🛒 {len(df_ventas)} ventas registradas")
    print(f"   📋 Columnas en datos_completos.csv: {df_completo.columns.tolist()}")
    print("\n🚀 Ahora ejecuta: python app.py")

if __name__ == "__main__":
    generar_datos()