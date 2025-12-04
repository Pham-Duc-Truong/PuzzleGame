import sys

from PyQt6 import QtCore, QtWidgets
from PyQt6.QtWidgets import QMessageBox
from puzzle import PuzzleWindow
from puzzle_home.HistoryWindow import HistoryWindow

class Ui_mainWindow(object):
    def setupUi(self, mainWindow):
        mainWindow.setObjectName("mainWindow")
        mainWindow.resize(791, 600)
        self.centralwidget = QtWidgets.QWidget(parent=mainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayoutWidget = QtWidgets.QWidget(parent=self.centralwidget)
        self.verticalLayoutWidget.setGeometry(QtCore.QRect(0, 0, 791, 541))
        self.verticalLayoutWidget.setObjectName("verticalLayoutWidget")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setObjectName("verticalLayout")
        self.Widget = QtWidgets.QWidget(parent=self.verticalLayoutWidget)
        self.Widget.setStyleSheet("")
        self.Widget.setObjectName("Widget")
        self.label = QtWidgets.QLabel(parent=self.Widget)
        self.label.setGeometry(QtCore.QRect(0, -5, 789, 551))
        self.label.setStyleSheet("background-image: url(image/anhdep.jpg);")
        self.label.setText("")
        self.label.setObjectName("label")
        self.overlayWidget = QtWidgets.QWidget(parent=self.Widget)
        self.overlayWidget.setGeometry(QtCore.QRect(0, 0, 791, 541))
        self.overlayWidget.setStyleSheet("QWidget#overlayWidget {\n"
"    background-color: rgba(0, 0, 0, 100); /* Màu đen, độ mờ 40% (100/255) */\n"
"    border-radius: 10px;                  /* Bo góc cho lớp phủ (tùy chọn) */\n"
"}")
        self.overlayWidget.setObjectName("overlayWidget")
        self.label_2 = QtWidgets.QLabel(parent=self.overlayWidget)
        self.label_2.setGeometry(QtCore.QRect(210, 20, 351, 41))
        self.label_2.setStyleSheet("QLabel {\n"
"    font-size: 20px;\n"
"    font-weight: bold;\n"
"    color: #ffffff;\n"
"}")
        self.label_2.setObjectName("label_2")
        self.comboBox = QtWidgets.QComboBox(parent=self.overlayWidget)
        self.comboBox.setGeometry(QtCore.QRect(300, 120, 174, 41))

        # Style đẹp hơn
        self.comboBox.setStyleSheet("""
        QComboBox {
            color: #2C3E50;
            border: 2px solid #3498db;
            border-radius: 12px;
            padding: 5px 10px;
            font-size: 16px;
            background-color: #f0f4f8;
        }

        QComboBox:hover {
            border: 2px solid #2980b9;
        }

        QComboBox::drop-down {
            subcontrol-origin: padding;
            subcontrol-position: top right;
            width: 30px;
            border-left: none;
        }

        QComboBox::down-arrow {
            width: 20px;
            height: 20px;
            image: url(image/anhicon.png);  
        }

        /* Dropdown menu */
        QComboBox QAbstractItemView {
            background-color: #2c3e50;      
            color: #ecf0f1;                  
            border: 1px solid #3498db;
            selection-background-color: #2980b9;
            selection-color: #ffffff;
            padding: 5px 10px;
            font-size: 16px;
            outline: 0;
        }
        """)

        self.comboBox.addItems(["Lựa chọn level", "3x3", "4x4", "5x5"])
        self.pushButton = QtWidgets.QPushButton(parent=self.overlayWidget)
        self.pushButton.setGeometry(QtCore.QRect(320, 210, 141, 51))
        self.pushButton.setStyleSheet("QPushButton {\n"
"    background-color: #ffffff;\n"
"    color: #2C3E50;\n"
"    border: 3px solid #ddd;\n"
"    border-radius: 10px;\n"
"    padding: 10px;\n"
"    font-size: 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #ffffff;\n"
"    border: 3px solid #00CED1;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #f0f0f0;\n"
"    padding-left: 10px;\n"
"    padding-top: 15px;\n"
"}")
        self.pushButton.setObjectName("pushButton")
        self.pushButton.clicked.connect(self.play_game)
        self.pushButton_2 = QtWidgets.QPushButton(parent=self.overlayWidget)
        self.pushButton_2.setGeometry(QtCore.QRect(320, 300, 141, 51))
        self.pushButton_2.setStyleSheet("QPushButton {\n"
"    background-color: #ffffff;\n"
"    color: #2C3E50;\n"
"    border: 3px solid #CCCCCC;\n"
"    border-radius: 10px;\n"
"    padding: 10px;\n"
"    font-size: 16px;\n"
"    font-weight: bold;\n"
"    box-shadow: 4px 4px 10px rgba(0, 0, 0, 0.3);\n"
"    padding-left: 10px;\n"
"    transition: padding-left 0.3s ease;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #ffffff;\n"
"    border: 3px solid #FF0000;\n"
"    box-shadow: 6px 6px 12px rgba(0, 0, 0, 0.4);\n"
"    transform: translateY(-2px);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #ffffff;\n"
"    border: 3px solid #FF0000;\n"
"    box-shadow: inset 4px 4px 10px rgba(0, 0, 0, 0.3);\n"
"    padding-left: 5px;\n"
"    padding-top: 5px;\n"
"    transform: translateY(1px);\n"
"}")
        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton_2.clicked.connect(self.exit_app)
        self.pushButton_3 = QtWidgets.QPushButton(parent=self.overlayWidget)
        self.pushButton_3.setGeometry(QtCore.QRect(320, 390, 141, 51))
        self.pushButton_3.setStyleSheet("QPushButton {\n"
"    background-color: #ffffff;\n"
"    color: #2C3E50;\n"
"    border: 3px solid #CCCCCC;\n"
"    border-radius: 10px;\n"
"    padding: 10px;\n"
"    font-size: 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #ffffff;\n"
"    border: 3px solid #FFD700;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #f0f0f0;\n"
"    border: 3px solid #FFD700;\n"
"    padding-top: 15px;\n"
"    padding-bottom: 5px;\n"
"}")
        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_3.clicked.connect(self.xem_lich_su)
        self.verticalLayout.addWidget(self.Widget)
        mainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=mainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 791, 26))
        self.menubar.setObjectName("menubar")
        mainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=mainWindow)
        self.statusbar.setObjectName("statusbar")
        mainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(mainWindow)
        QtCore.QMetaObject.connectSlotsByName(mainWindow)

    def retranslateUi(self, mainWindow):
        _translate = QtCore.QCoreApplication.translate
        mainWindow.setWindowTitle(_translate("mainWindow", "ỨNG DUNG"))
        self.label_2.setText(_translate("mainWindow", "ỨNG DỤNG TRÒ CHƠI GHÉP HÌNH"))
        self.comboBox.setItemText(0, _translate("mainWindow", "Lựa chọn level"))
        self.comboBox.setItemText(1, _translate("mainWindow", "3x3"))
        self.comboBox.setItemText(2, _translate("mainWindow", "4x4"))
        self.comboBox.setItemText(3, _translate("mainWindow", "5x5"))
        self.pushButton.setText(_translate("mainWindow", "Chơi"))
        self.pushButton_2.setText(_translate("mainWindow", "Thoát"))
        self.pushButton_3.setText(_translate("mainWindow", "Xem lịch sử"))

    def play_game(self):
        level = self.comboBox.currentText()

        if level == "3x3":
            self.game = PuzzleWindow(3)
        elif level == "4x4":
            self.game = PuzzleWindow(4)
        elif level == "5x5":
            self.game = PuzzleWindow(5)
        else:
            QMessageBox.warning(None, "Lỗi", "Vui lòng chọn level!")
            return

        self.game.show()

    def exit_app(self):
        reply = QMessageBox.question(
            None,
            "Thoát ứng dụng",
            "Bạn có chắc chắn muốn thoát không?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            QtWidgets.QApplication.quit()

    def xem_lich_su(self):
        if (not hasattr(self, "history_win") or
                self.history_win is None): self.history_win = HistoryWindow()
        self.history_win.load_data()
        self.history_win.show()
        self.history_win.raise_()
        self.history_win.activateWindow()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    mainWindow = QtWidgets.QMainWindow()
    ui = Ui_mainWindow()
    ui.setupUi(mainWindow)
    mainWindow.show()
    sys.exit(app.exec())
