from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QFileDialog, QTableWidget,
    QTableWidgetItem, QMessageBox
)
from PySide6.QtCore import QPropertyAnimation, QRect


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Resume Parser")
        self.setGeometry(300, 200, 700, 450)

        # ---------- Central Widget ----------
        container = QWidget()
        self.setCentralWidget(container)

        layout = QVBoxLayout()

        # ---------- Buttons ----------
        button_layout = QHBoxLayout()

        self.upload_btn = QPushButton("Upload Resume (PDF)")
        self.extract_btn = QPushButton("Extract Data")

        button_layout.addWidget(self.upload_btn)
        button_layout.addWidget(self.extract_btn)
        layout.addLayout(button_layout)

        # ---------- Table ----------
        self.table = QTableWidget(4, 2)
        self.table.setHorizontalHeaderLabels(["Field", "Value"])

        fields = ["Name", "Email", "Skills", "Experience"]
        for row, field in enumerate(fields):
            self.table.setItem(row, 0, QTableWidgetItem(field))
            self.table.setItem(row, 1, QTableWidgetItem(""))

        layout.addWidget(self.table)
        container.setLayout(layout)

        # ---------- Styling ----------
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f4f6f8;
            }

            QPushButton {
                background-color: #0078D7;
                color: white;
                padding: 10px;
                font-size: 14px;
                border-radius: 6px;
            }

            QPushButton:hover {
                background-color: #005fa3;
            }

            QPushButton:pressed {
                background-color: #003f6f;
            }

            QTableWidget {
                background-color: white;
                border-radius: 6px;
                gridline-color: #dcdcdc;
                font-size: 13px;
            }

            QHeaderView::section {
                background-color: #e1e1e1;
                padding: 6px;
                border: none;
                font-weight: bold;
            }
        """)

        # ---------- Logic ----------
        self.upload_btn.clicked.connect(self.upload_pdf)
        self.extract_btn.clicked.connect(self.extract_clicked)

        self.selected_file = None

    # ---------- Upload ----------
    def upload_pdf(self):
        self.animate_button(self.upload_btn)
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Resume", "", "PDF Files (*.pdf)"
        )
        if file_path:
            self.selected_file = file_path
            QMessageBox.information(
                self, "File Selected",
                f"Selected PDF:\n{file_path}"
            )

    # ---------- Extract ----------
    def extract_clicked(self):
        self.animate_button(self.extract_btn)

        if not self.selected_file:
            QMessageBox.warning(
                self, "Warning", "Please upload a resume first."
            )
            return

        # Dummy data (frontend only)
        dummy_data = {
            "name": "John Doe",
            "email": "john@email.com",
            "skills": "Python, NLP, Machine Learning",
            "experience": "3 Years"
        }

        self.fill_table(dummy_data)

    # ---------- Fill Table ----------
    def fill_table(self, data):
        self.table.setItem(0, 1, QTableWidgetItem(data["name"]))
        self.table.setItem(1, 1, QTableWidgetItem(data["email"]))
        self.table.setItem(2, 1, QTableWidgetItem(data["skills"]))
        self.table.setItem(3, 1, QTableWidgetItem(data["experience"]))

    # ---------- Animation ----------
    def animate_button(self, button):
        animation = QPropertyAnimation(button, b"geometry")
        rect = button.geometry()
        animation.setDuration(120)
        animation.setStartValue(rect)
        animation.setEndValue(QRect(
            rect.x()+2, rect.y()+2,
            rect.width()-4, rect.height()-4
        ))
        animation.start()
