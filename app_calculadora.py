import tkinter as tk

def obtener_numeros():
    try:
        numero1 = float(entrada1.get())
        numero2 = float(entrada2.get())
        return numero1, numero2
    except ValueError:
        etiqueta_resultado.config(text="Error: escribe solo numeros")
        return None, None

def sumar():
    numero1, numero2 = obtener_numeros()
    if numero1 is not None:
        etiqueta_resultado.config(text="Resultado: " + str(numero1 + numero2))

def restar():
    numero1, numero2 = obtener_numeros()
    if numero1 is not None:
        etiqueta_resultado.config(text="Resultado: " + str(numero1 - numero2))

def multiplicar():
    numero1, numero2 = obtener_numeros()
    if numero1 is not None:
        etiqueta_resultado.config(text="Resultado: " + str(numero1 * numero2))

def dividir():
    numero1, numero2 = obtener_numeros()
    if numero1 is not None:
        if numero2 == 0:
            etiqueta_resultado.config(text="Error: no se puede dividir entre cero")
        else:
            etiqueta_resultado.config(text="Resultado: " + str(round(numero1 / numero2, 2)))

ventana = tk.Tk()
ventana.title("Calculadora")
ventana.geometry("350x300")
ventana.resizable(False, False)

etiqueta1 = tk.Label(ventana, text="Primer numero:")
etiqueta1.pack()

entrada1 = tk.Entry(ventana)
entrada1.pack()

etiqueta2 = tk.Label(ventana, text="Segundo numero:")
etiqueta2.pack()

entrada2 = tk.Entry(ventana)
entrada2.pack()

boton_sumar = tk.Button(ventana, text="Sumar", command=sumar)
boton_sumar.pack()

boton_restar = tk.Button(ventana, text="Restar", command=restar)
boton_restar.pack()

boton_multiplicar = tk.Button(ventana, text="Multiplicar", command=multiplicar)
boton_multiplicar.pack()

boton_dividir = tk.Button(ventana, text="Dividir", command=dividir)
boton_dividir.pack()

etiqueta_resultado = tk.Label(ventana, text="Resultado:")
etiqueta_resultado.pack()

ventana.mainloop()