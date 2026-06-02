import pandas as pd
import matplotlib.pyplot as plt
import os

# =========================
# 1. CARGA DE DATOS
# =========================
BASE_DIR = os.path.dirname(__file__)
file_path = os.path.join(BASE_DIR, "Sample_ Superstore.csv")

df = pd.read_csv(file_path)

# =========================
# 2. LIMPIEZA
# =========================
date_cols = ["Order Date", "Ship Date"]

for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors="coerce")

df = df.dropna(subset=date_cols)

# =========================
# 3. MÉTRICAS
# =========================
print("\n=== RESUMEN DEL NEGOCIO ===")
print(f"Ventas Totales: ${df['Sales'].sum():,.2f}")
print(f"Ganancia Total: ${df['Profit'].sum():,.2f}")
print(f"Cantidad Total Vendida: {df['Quantity'].sum():,}")
print(f"Descuento Promedio: {df['Discount'].mean()*100:.2f}%")

# =========================
# 4. GRÁFICOS
# =========================
ventas_categoria = df.groupby("Category")["Sales"].sum()
ganancia_categoria = df.groupby("Category")["Profit"].sum()
ganancia_region = df.groupby("Region")["Profit"].sum()

plt.figure()
ventas_categoria.plot(kind="bar")
plt.title("Ventas por Categoría")
plt.tight_layout()
plt.savefig("ventas_categoria.png")
plt.close()

plt.figure()
ganancia_categoria.plot(kind="bar")
plt.title("Ganancia por Categoría")
plt.tight_layout()
plt.savefig("ganancia_categoria.png")
plt.close()

plt.figure()
ganancia_region.plot(kind="bar")
plt.title("Ganancia por Región")
plt.tight_layout()
plt.savefig("ganancia_region.png")
plt.close()

print("\n✔ Listo: análisis completo + gráficos generados")