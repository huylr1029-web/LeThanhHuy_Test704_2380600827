import sys
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1000, 620)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        
        # Tiêu đề chính
        self.label_title = QtWidgets.QLabel(self.centralwidget)
        self.label_title.setGeometry(QtCore.QRect(350, 20, 300, 50))
        font = QtGui.QFont()
        font.setPointSize(24)
        font.setBold(True)
        self.label_title.setFont(font)
        self.label_title.setAlignment(QtCore.Qt.AlignCenter)
        self.label_title.setText("Rail Fence Cipher")

        # Cột trái: PlainText
        self.lbl_plain = QtWidgets.QLabel(self.centralwidget)
        self.lbl_plain.setGeometry(QtCore.QRect(20, 100, 100, 30))
        self.lbl_plain.setFont(QtGui.QFont("Arial", 14))
        self.lbl_plain.setText("PlainText:")
        
        self.txt_plain = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.txt_plain.setGeometry(QtCore.QRect(130, 100, 350, 150))

        # Cột trái: CipherText
        self.lbl_cipher = QtWidgets.QLabel(self.centralwidget)
        self.lbl_cipher.setGeometry(QtCore.QRect(20, 300, 110, 30))
        self.lbl_cipher.setFont(QtGui.QFont("Arial", 14))
        self.lbl_cipher.setText("CipherText:")

        self.txt_cipher = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.txt_cipher.setGeometry(QtCore.QRect(130, 300, 350, 150))

        # Cột phải: Rails (Key)
        self.lbl_info = QtWidgets.QLabel(self.centralwidget)
        self.lbl_info.setGeometry(QtCore.QRect(520, 100, 120, 30))
        self.lbl_info.setFont(QtGui.QFont("Arial", 14))
        self.lbl_info.setText("Rails (Key):")

        self.txt_info = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.txt_info.setGeometry(QtCore.QRect(650, 100, 320, 150))
        self.txt_info.setPlaceholderText("Nhập số hàng (ví dụ: 3)")

        # Cột phải: Status
        self.lbl_sign = QtWidgets.QLabel(self.centralwidget)
        self.lbl_sign.setGeometry(QtCore.QRect(520, 300, 120, 30))
        self.lbl_sign.setFont(QtGui.QFont("Arial", 14))
        self.lbl_sign.setText("Status:")

        self.txt_status = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.txt_status.setGeometry(QtCore.QRect(650, 300, 320, 150))
        self.txt_status.setReadOnly(True)

        # Các nút bấm
        self.btn_encrypt = QtWidgets.QPushButton(self.centralwidget)
        self.btn_encrypt.setGeometry(QtCore.QRect(150, 500, 120, 40))
        self.btn_encrypt.setText("Encrypt")

        self.btn_decrypt = QtWidgets.QPushButton(self.centralwidget)
        self.btn_decrypt.setGeometry(QtCore.QRect(330, 500, 120, 40))
        self.btn_decrypt.setText("Decrypt")

        self.btn_clear = QtWidgets.QPushButton(self.centralwidget)
        self.btn_clear.setGeometry(QtCore.QRect(670, 500, 120, 40))
        self.btn_clear.setText("Clear")

        self.btn_verify = QtWidgets.QPushButton(self.centralwidget)
        self.btn_verify.setGeometry(QtCore.QRect(830, 500, 120, 40))
        self.btn_verify.setText("Check Status")

        MainWindow.setCentralWidget(self.centralwidget)

class RailFenceApp(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        
        # Kết nối sự kiện
        self.btn_encrypt.clicked.connect(self.handle_encrypt)
        self.btn_decrypt.clicked.connect(self.handle_decrypt)
        self.btn_clear.clicked.connect(self.clear_all)
        self.btn_verify.clicked.connect(self.check_system)

    def get_key(self):
        try:
            val = int(self.txt_info.toPlainText().strip())
            if val < 2: raise ValueError
            return val
        except:
            self.txt_status.setPlainText("Lỗi: Rails phải là số nguyên >= 2")
            return None

    def handle_encrypt(self):
        text = self.txt_plain.toPlainText().replace(" ", "").upper()
        key = self.get_key()
        if not text or key is None: return

        # Logic Rail Fence Encrypt
        fence = [['\n' for _ in range(len(text))] for _ in range(key)]
        rail, direction = 0, 1
        for i in range(len(text)):
            fence[rail][i] = text[i]
            rail += direction
            if rail == key - 1 or rail == 0: direction *= -1
        
        result = "".join(["".join([c for c in row if c != '\n']) for row in fence])
        self.txt_cipher.setPlainText(result)
        self.txt_status.setPlainText(f"Mã hóa thành công ({key} hàng)")

    def handle_decrypt(self):
        cipher = self.txt_cipher.toPlainText().strip().upper()
        key = self.get_key()
        if not cipher or key is None: return

        # Logic Rail Fence Decrypt
        fence = [['\n' for _ in range(len(cipher))] for _ in range(key)]
        rail, direction = 0, 1
        for i in range(len(cipher)):
            fence[rail][i] = '*'
            rail += direction
            if rail == key - 1 or rail == 0: direction *= -1

        idx = 0
        for r in range(key):
            for c in range(len(cipher)):
                if fence[r][c] == '*' and idx < len(cipher):
                    fence[r][c] = cipher[idx]
                    idx += 1

        result, rail, direction = [], 0, 1
        for i in range(len(cipher)):
            result.append(fence[rail][i])
            rail += direction
            if rail == key - 1 or rail == 0: direction *= -1
            
        self.txt_plain.setPlainText("".join(result))
        self.txt_status.setPlainText("Giải mã thành công!")

    def clear_all(self):
        self.txt_plain.clear()
        self.txt_cipher.clear()
        self.txt_status.clear()

    def check_system(self):
        self.txt_status.setPlainText("Hệ thống: OK\nUser: HUY\nStatus: Ready for Commit.")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = RailFenceApp()
    window.show()
    sys.exit(app.exec_())