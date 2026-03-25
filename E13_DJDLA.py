# Ejercicio13 - DJDLA
# Constantes (por convencion,se escriben en mayusculas) - DJDLA
# Salario mensual en quetzales - DJDLA
# Bono mensual fijo - DJDLA
# 12% de impuesto sobre el salario total - DJDLA
SALARIO_BASE = 3500.00
BONO_PRODUCTIVIDAD = 500.00
IMPUESTO = 0.12


# Datos del empleado (variables) - DJDLA
nombre_empleado = "Diego De Leon"
es_empleado_fijo = True

# Cálculo del salario bruto (salario base + bono) - DJDLA
salario_bruto = SALARIO_BASE + BONO_PRODUCTIVIDAD

# Cálculo del descuento por impuestos - DJDLA
descuento = salario_bruto * IMPUESTO

# Cálculo del salario neto - DJDLA
salario_neto = salario_bruto - descuento

# Mostrar información - DJDLA
print("Nombre del empleado:", nombre_empleado)
print("¿Empleado fijo ?: ", es_empleado_fijo)
print("Salario base:", SALARIO_BASE)
print("Bono de productividad:", BONO_PRODUCTIVIDAD)
print("Salario bruto:", salario_bruto)
print("Descuento por impuesto:", descuento)
print("Salario neto:", salario_neto)