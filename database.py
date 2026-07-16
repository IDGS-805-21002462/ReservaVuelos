import sqlite3

def inicializar_bd():
    conexion = sqlite3.connect('vuelos.db')
    cursor = conexion.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vuelos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            origen TEXT NOT NULL,
            destino TEXT NOT NULL,
            fecha TEXT NOT NULL,
            aerolinea TEXT NOT NULL,
            precio REAL NOT NULL
        )
    ''')

    cursor.execute('SELECT COUNT(*) FROM vuelos')
    if cursor.fetchone()[0] == 0:
        vuelos_prueba = [
            ('Ciudad de México', 'Cancún', '2026-08-15', 'Aeroméxico', 2500.50),
            ('Guadalajara', 'Monterrey', '2026-09-10', 'Volaris', 1800.00)
        ]
        cursor.executemany('''
            INSERT INTO vuelos (origen, destino, fecha, aerolinea, precio) 
            VALUES (?, ?, ?, ?, ?)
        ''', vuelos_prueba)
        conexion.commit()

    conexion.close()
    print("Base de datos 'vuelos.db' inicializada correctamente.")

if __name__ == '__main__':
    inicializar_bd()