from PyQt5.QtWidgets import QApplication, QMainWindow
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import matplotlib.pyplot as plt
import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Canlı Veri")
        self.setGeometry(100, 100, 600, 400)
        self.canvas = FigureCanvas(plt.Figure())
        self.setCentralWidget(self.canvas)
        self.ax = self.canvas.figure.add_subplot(111)
        self.ax.plot([1,2,3,4], [10,20,30,40])
        self.show()

app = QApplication(sys.argv)
window = MainWindow()
sys.exit(app.exec_())