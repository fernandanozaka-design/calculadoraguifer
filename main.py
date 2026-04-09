from load.load_menu_principal import MenuPrincipal

from PyQt5 import QtWidgets

import sys


def main():
    app = QtWidgets.QApplication(sys.argv)
    ven = MenuPrincipal()
    sys.exit(app.exec_())
if __name__ == "__main__":
    main()
    