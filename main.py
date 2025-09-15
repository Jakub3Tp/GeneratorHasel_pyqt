import random
import sys

from PyQt6.QtWidgets import QDialog, QApplication, QMessageBox

from layout import Ui_Dialog

class MyForm(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.generate.clicked.connect(self.generate_password)
        self.ui.accept.clicked.connect(self.accept)
        self.show()
        password = ""

    def generate_password(self):
        small_letters = 'abcdefghijklmnopqrstuvwxyz'
        big_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        special_character = '!@#$%^&*()-_=+'
        numbers = '0123456789'

        password_length = int(self.ui.numberOfC.text())
        password = [random.choice(small_letters) for _ in range(password_length)]
        if self.ui.small.isChecked():
            rand = random.randint(0, password_length - 1)
            password[rand] = random.choice(big_letters)

        if self.ui.numbers.isChecked():
            rand = random.randint(0, password_length - 1)
            password[rand] = random.choice(numbers)

        if self.ui.specials.isChecked():
            rand = random.randint(0, password_length - 1)
            password[rand] = random.choice(special_character)

        self.password = "".join(password)

        message = QMessageBox()
        message.setText(self.password)
        message.exec()

    def accept(self):
        name = self.ui.name.text()
        surname = self.ui.surname.text()
        class_1 = self.ui.class_2.currentText()

        if name and surname:
            message = QMessageBox()
            message.setText(name + " " + surname + " " + class_1 + " " + self.password)
            message.exec()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MyForm()
    sys.exit(app.exec())