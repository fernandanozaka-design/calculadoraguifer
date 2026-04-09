from PyQt5 import QtWidgets, uic
from clases.calculadora import Calculadora
import os

class VentanaCalculadora(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        uic.loadUi(os.path.join(BASE_DIR, "..", "gui", "ventana_calculadora.ui"), self)
        self.show()
        self.boton_sumar.clicked.connect(self.botonSumarClick)
    
    def botonSumarClick(self):
        num1 = int(self.edit_numero1.text())
        num2 = int(self.edit_numero2.text())
    
        cal = Calculadora(num1, num2)  # ✅ pasar los números aquí
        cal.calcularSuma()              # ✅ sin argumentos
    
        self.label_resultado.setText(str(cal.resultado))