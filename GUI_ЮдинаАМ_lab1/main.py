import sys
from pathlib import Path

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QLabel, QPushButton, QWidget

# Находим папку, в которой лежит этот файл
BASE_DIR = Path(__file__).resolve().parent


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Лабораторная работа №1")
        self.setFixedSize(500, 400) # Размер окна

        # Создаем надпись с текстом
        self.label = QLabel("Здесь будет изображение!", self)
        self.label.setGeometry(50, 50, 400, 200) # Позиция и размер надписи
        self.label.setAlignment(Qt.AlignCenter)  # Выравниваем текст по центру
        # Делаем текст чуть красивее (необязательно)
        self.label.setStyleSheet("font-size: 18px; font-weight: bold;")

        # Создаем кнопку
        self.button = QPushButton("Показать картинку", self)
        self.button.setGeometry(150, 300, 200, 50) # Позиция и размер кнопки
        self.button.clicked.connect(self.show_image) # Привязываем клик к функции

    def show_image(self):
        # Загружаем картинку image.png из папки с программой
        image = QPixmap(str(BASE_DIR / "image.jpg"))
        
        # Если картинки нет, пишем ошибку
        if image.isNull():
            self.label.setText("Ошибка: файл image.jpg не найден")
            return
            
        # Масштабируем картинку, чтобы она влезла в надпись и не исказилась
        image = image.scaled(
            self.label.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation
        )
        # Ставим картинку вместо текста
        self.label.setPixmap(image)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())