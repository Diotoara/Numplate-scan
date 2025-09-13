import sys
import os
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QVBoxLayout, QWidget, QFileDialog
from dotenv import load_dotenv
from PyQt6.QtGui import QPixmap, QFont 
from PyQt6.QtCore import Qt
from alpr import scan_plate

load_dotenv()

api_key = os.getenv('ROBOFLOW_API_KEY')

class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gateless Parking")
        self.setGeometry(100, 100, 400, 400)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.layout = QVBoxLayout()
        central_widget.setLayout(self.layout)

        #creating widgets
        self.upload_button = QPushButton("Scan Number Plate")
        self.upload_button.clicked.connect(self.upload_image)
        self.layout.addWidget(self.upload_button)
        self.image_label = QLabel(alignment=Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(self.image_label)

        self.label = QLabel("Load a image to scan", alignment=Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(self.label)
        self.label.setFont(QFont("Arial",20))
        self.label.setStyleSheet("color: white;")

    def upload_image(self):
            file_dialog = QFileDialog
            file_path,_ = file_dialog.getOpenFileName(self, "Open Image", "", "Image Files(*.jpg *.jpeg *.png *.gif)")
            if file_path:
                pixmap = QPixmap(file_path)
                self.image_label.setPixmap(pixmap.scaledToWidth(300))
                car = os.path.basename(file_path)
                self.label.setText(f"File name: {car}")
                self.process_car_image(car)
    
    def process_car_image(self,car):

        try:
            plate_no = scan_plate(car)
            print(plate_no)
        except Exception as e:
            print(F"Error: {e}")

app = QApplication(sys.argv)
window = App()
window.show()
sys.exit(app.exec())
