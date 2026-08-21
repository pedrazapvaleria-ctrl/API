from fastapi import FastAPI, HTTPException
import sqlite3

app = FastAPI()

def get_db_connection():
    conn = sqlite3.connect('master.db')
    conn.row_factory = sqlite3.Row
    return conn

# ------------------------------------------------------------------------------------

@app.get("/facturas")
def obtener_facturas():
    conn = get_db_connection()
    facturas = conn.execute('SELECT * FROM facturas ORDER BY fecha DESC').fetchall()
    conn.close()
    return [dict(f) for f in facturas]

# ------------------------------------------------------------------------------------

@app.get("/facturas/{id}")
def obtener_factura_por_id(id: int):
    conn = get_db_connection()
    factura = conn.execute('SELECT * FROM facturas WHERE id = ?', (id,)).fetchone()
    conn.close()
    if factura is None:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    return dict(factura)

# ---------------------------------------------------------------------------------------

@app.post("/facturas")
def crear_factura(numero_factura: int, fecha: str, cliente: str, total: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO facturas (numero_factura, fecha, cliente, total) VALUES (?, ?, ?, ?)',
        (numero_factura, fecha, cliente, total)
    )
    conn.commit()
    nuevo_id = cursor.lastrowid
    conn.close()
    return {"mensaje": "Factura creada correctamente", "id": nuevo_id}

# ---------------------------------------------------------------------------------------

@app.get("/productos")
async def obtenerproductos() -> list[producto]:
    conn = sqlite3.connect("master.db")
