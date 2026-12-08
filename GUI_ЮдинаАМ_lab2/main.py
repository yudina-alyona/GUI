import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QHBoxLayout, QLabel, QLineEdit, QPushButton
)
from PyQt5.QtGui import QDoubleValidator
from PyQt5.QtCore import Qt


class CurrencyConverter(QWidget):
    def __init__(self):
        super().__init__()

        # Курсы валют (1 USD = 82 RUB, 1 EUR = 1.10 USD)
        self.rate_usd_to_rub = 82.0
        self.rate_usd_to_eur = 1.10

        self.initUI()

    def initUI(self):
        self.setWindowTitle("Лабораторная №2 | Конвертер валют")
        self.setGeometry(100, 100, 400, 250)

        # Основной вертикальный слой
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)

        # Заголовок
        title = QLabel("Конвертер валют")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 10px;")
        main_layout.addWidget(title)

        # Валидатор (разрешает вводить только положительные числа)
        validator = QDoubleValidator(0.0, 10000000.0, 2)
        validator.setNotation(QDoubleValidator.StandardNotation)

        # Поле USD
        usd_layout = QHBoxLayout()
        usd_label = QLabel("Доллар США (USD):")
        usd_label.setFixedWidth(150)
        self.usd_input = QLineEdit()
        self.usd_input.setValidator(validator)
        self.usd_input.setPlaceholderText('0.00')
        usd_layout.addWidget(usd_label)
        usd_layout.addWidget(self.usd_input)

        # Поле RUB
        rub_layout = QHBoxLayout()
        rub_label = QLabel("Российский рубль (RUB):")
        rub_label.setFixedWidth(150)
        self.rub_input = QLineEdit()
        self.rub_input.setValidator(validator)
        self.rub_input.setPlaceholderText('0.00')
        rub_layout.addWidget(rub_label)
        rub_layout.addWidget(self.rub_input)

        # Поле EUR
        eur_layout = QHBoxLayout()
        eur_label = QLabel("Евро (EUR):")
        eur_label.setFixedWidth(150)
        self.eur_input = QLineEdit()
        self.eur_input.setValidator(validator)
        self.eur_input.setPlaceholderText('0.00')
        eur_layout.addWidget(eur_label)
        eur_layout.addWidget(self.eur_input)

        main_layout.addLayout(usd_layout)
        main_layout.addLayout(rub_layout)
        main_layout.addLayout(eur_layout)

        # Кнопка сброса
        self.reset_btn = QPushButton("Сбросить значения")
        self.reset_btn.clicked.connect(self.reset_values)
        main_layout.addWidget(self.reset_btn)

        main_layout.addStretch()
        self.setLayout(main_layout)

        # Подключаем сигналы к слотам
        self.usd_input.textChanged.connect(self.on_usd_changed)
        self.rub_input.textChanged.connect(self.on_rub_changed)
        self.eur_input.textChanged.connect(self.on_eur_changed)

    def parse_value(self, text):
        """Преобразует текст в число, меняя запятую на точку"""
        text = text.replace(',', '.')
        try:
            return float(text)
        except ValueError:
            return 0.0

    def on_usd_changed(self, text):
        if not text:
            self.clear_other_fields(self.usd_input)
            return

        usd_val = self.parse_value(text)
        rub_val = usd_val * self.rate_usd_to_rub
        eur_val = usd_val * self.rate_usd_to_eur

        # Блокируем сигналы, чтобы не вызвать рекурсию
        self.rub_input.blockSignals(True)
        self.eur_input.blockSignals(True)
        self.rub_input.setText(f"{rub_val:.2f}")
        self.eur_input.setText(f"{eur_val:.2f}")
        self.rub_input.blockSignals(False)
        self.eur_input.blockSignals(False)

    def on_rub_changed(self, text):
        if not text:
            self.clear_other_fields(self.rub_input)
            return

        rub_val = self.parse_value(text)
        usd_val = rub_val / self.rate_usd_to_rub
        eur_val = usd_val * self.rate_usd_to_eur

        self.usd_input.blockSignals(True)
        self.eur_input.blockSignals(True)
        self.usd_input.setText(f"{usd_val:.2f}")
        self.eur_input.setText(f"{eur_val:.2f}")
        self.usd_input.blockSignals(False)
        self.eur_input.blockSignals(False)

    def on_eur_changed(self, text):
        if not text:
            self.clear_other_fields(self.eur_input)
            return

        eur_val = self.parse_value(text)
        usd_val = eur_val / self.rate_usd_to_eur
        rub_val = usd_val * self.rate_usd_to_rub

        self.usd_input.blockSignals(True)
        self.rub_input.blockSignals(True)
        self.usd_input.setText(f"{usd_val:.2f}")
        self.rub_input.setText(f"{rub_val:.2f}")
        self.usd_input.blockSignals(False)
        self.rub_input.blockSignals(False)

    def clear_other_fields(self, except_field):
        """Очищает остальные поля, если текущее поле пустое"""
        fields = [self.usd_input, self.rub_input, self.eur_input]
        for field in fields:
            if field != except_field:
                field.blockSignals(True)
                field.clear()
                field.blockSignals(False)

    def reset_values(self):
        """Сброс всех полей в ноль"""
        for field in [self.usd_input, self.rub_input, self.eur_input]:
            field.blockSignals(True)
            field.setText("0.00")
            field.blockSignals(False)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CurrencyConverter()
    window.show()
    sys.exit(app.exec_())