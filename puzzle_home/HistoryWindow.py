import csv
import os
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QLabel, QMessageBox, QHBoxLayout, QHeaderView
)
from PyQt6.QtCore import Qt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HISTORY_PATH = os.path.join(BASE_DIR, "history.csv")


class HistoryWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Lịch sử chơi")
        self.resize(750, 450)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(10)

        title = QLabel("LỊCH SỬ CHƠI")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            font-size: 26px;
            font-weight: bold;
            color: white;
        """)
        layout.addWidget(title)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(
            ["Ngày giờ", "Level", "Thời gian (s)", "Số bước"]
        )

        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #1e1e1e;
                color: white;
                gridline-color: #444;
                font-size: 15px;
                border: 2px solid #555;
                border-radius: 6px;
            }
            QHeaderView::section {
                background-color: #333;
                color: white;
                padding: 6px;
                font-weight: bold;
                border: 1px solid #444;
            }
            QTableWidget::item {
                padding: 4px;
            }
        """)

        layout.addWidget(self.table)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(15)

        self.btn_clear = QPushButton("Xóa lịch sử")
        self.btn_clear.clicked.connect(self.clear_history)

        btn_close = QPushButton("Đóng")
        btn_close.clicked.connect(self.close)

        style_btn = """
            QPushButton {
                background-color: #444;
                color: white;
                font-size: 15px;
                padding: 10px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #555;
            }
            QPushButton:pressed {
                background-color: #333;
            }
        """

        self.btn_clear.setStyleSheet(style_btn)
        btn_close.setStyleSheet(style_btn)

        btn_row.addWidget(self.btn_clear)
        btn_row.addWidget(btn_close)
        layout.addLayout(btn_row)

        self.load_data()

    def load_data(self):
        self.table.setRowCount(0)

        if not os.path.exists(HISTORY_PATH):
            return

        try:
            with open(HISTORY_PATH, "r", encoding="utf-8-sig") as f:
                reader = csv.reader(f)
                for row in reader:
                    if len(row) < 4:
                        continue

                    row_index = self.table.rowCount()
                    self.table.insertRow(row_index)

                    for col, value in enumerate(row):
                        self.table.setItem(row_index, col, QTableWidgetItem(str(value)))

        except Exception as e:
            QMessageBox.warning(self, "Lỗi", f"Không thể đọc lịch sử:\n{e}")

    def clear_history(self):
        reply = QMessageBox.question(
            self,
            "Xác nhận",
            "Bạn có chắc chắn muốn xóa toàn bộ lịch sử?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            with open(HISTORY_PATH, "w", encoding="utf-8") as f:
                f.write("")

            self.load_data()
            QMessageBox.information(self, "Thành công", "Đã xóa lịch sử!")
