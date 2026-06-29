horas = float(input("Ingrese las horas trabajadas:"))
tarifa = float(input("Ingreseelñ precio por hora:"))
def computepay(horas, tarifa):
    if horas > 40:
        horas_extra = horas - 40
        horas_normales = 40
        pago =  horas_normales * tarifa + (horas_extra * (tarifa*1.5))
    else:
        pago= horas*tarifa
    return pago
pago = computepay(horas, tarifa)
print("El pago total es de :", pago)
