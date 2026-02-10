from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QFileDialog, QTableWidget,
    QTableWidgetItem, QMessageBox
)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Resume Parser")
        self.setGeometry(300, 200, 600, 400)

        # Central widget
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

        # ---------- Logic ----------
        self.upload_btn.clicked.connect(self.upload_pdf)
        self.extract_btn.clicked.connect(self.extract_clicked)

        self.selected_file = None

    def upload_pdf(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Resume", "", "PDF Files (*.pdf)"
        )
        if file_path:
            self.selected_file = file_path
            QMessageBox.information(
                self, "File Selected",
                f"Selected PDF:\n{file_path}"
            )

    def extract_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(
                self, "Warning", "Please upload a resume first."
            )
            return

        # DUMMY DATA (frontend only)
        dummy_data = {
            "name": "John Doe",
            "email": "john@email.com",
            "skills": "Python, NLP, Machine Learning",
            "experience": "3 Years"
        }

        self.fill_table(dummy_data)

    def fill_table(self, data):
        self.table.setItem(0, 1, QTableWidgetItem(data["name"]))
        self.table.setItem(1, 1, QTableWidgetItem(data["email"]))
        self.table.setItem(2, 1, QTableWidgetItem(data["skills"]))
        self.table.setItem(3, 1, QTableWidgetItem(data["experience"]))
