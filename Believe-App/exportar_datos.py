import firebase_admin
from firebase_admin import credentials, firestore
import pandas as pd

# 1. Conexión segura
cred = credentials.Certificate('credenciales.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

def exportar_a_excel():
    print("Recuperando datos de Believe...")
    
    # 2. Traer la colección de beneficiarios
    usuarios_ref = db.collection('beneficiarios')
    docs = usuarios_ref.stream()

    lista_beneficiarios = []
    for doc in docs:
        data = doc.to_dict()
        # Convertir la fecha de Firebase a formato legible
        if 'fecha_registro' in data and data['fecha_registro']:
            data['fecha_registro'] = data['fecha_registro'].strftime('%Y-%m-%d %H:%M:%S')
        lista_beneficiarios.append(data)

    if not lista_beneficiarios:
        print("No hay datos para exportar.")
        return

    # 3. Crear el archivo Excel/CSV
    df = pd.DataFrame(lista_beneficiarios)
    
    # Reordenar columnas para que sea estético
    columnas = ['nombres', 'apellidos', 'fecha_nacimiento', 'tipo_documento', 'numero_documento', 
                'telefono', 'email', 'localidad', 'barrio', 'direccion','sisben_score', 'fecha_registro']
    df = df.reindex(columns=columnas)

    nombre_archivo = "reporte_beneficiarios.xlsx"
    df.to_excel(nombre_archivo, index=False)
    
    print(f"¡Operación exitosa! Se ha creado el archivo: {nombre_archivo}")

if __name__ == "__main__":
    exportar_a_excel()