from PyQt6.QtWidgets import QApplication
from gui.window import MainWindow
import sys

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setApplicationName("LimeCrypter PyQt6")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
