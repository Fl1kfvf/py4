# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'film_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpinBox, QTextEdit, QVBoxLayout, QWidget)

class Ui_FilmDialog(object):
    def setupUi(self, FilmDialog):
        if not FilmDialog.objectName():
            FilmDialog.setObjectName(u"FilmDialog")
        FilmDialog.resize(500, 400)
        self.verticalLayout = QVBoxLayout(FilmDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(FilmDialog)
        self.label.setObjectName(u"label")

        self.verticalLayout.addWidget(self.label)

        self.title_input = QLineEdit(FilmDialog)
        self.title_input.setObjectName(u"title_input")

        self.verticalLayout.addWidget(self.title_input)

        self.label_2 = QLabel(FilmDialog)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout.addWidget(self.label_2)

        self.director_input = QLineEdit(FilmDialog)
        self.director_input.setObjectName(u"director_input")

        self.verticalLayout.addWidget(self.director_input)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_3 = QLabel(FilmDialog)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout_2.addWidget(self.label_3)

        self.year_input = QSpinBox(FilmDialog)
        self.year_input.setObjectName(u"year_input")
        self.year_input.setMinimum(1895)
        self.year_input.setMaximum(2100)
        self.year_input.setValue(2023)

        self.verticalLayout_2.addWidget(self.year_input)


        self.horizontalLayout.addLayout(self.verticalLayout_2)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_4 = QLabel(FilmDialog)
        self.label_4.setObjectName(u"label_4")

        self.verticalLayout_3.addWidget(self.label_4)

        self.duration_input = QSpinBox(FilmDialog)
        self.duration_input.setObjectName(u"duration_input")
        self.duration_input.setMinimum(1)
        self.duration_input.setMaximum(1000)
        self.duration_input.setValue(120)

        self.verticalLayout_3.addWidget(self.duration_input)


        self.horizontalLayout.addLayout(self.verticalLayout_3)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.label_5 = QLabel(FilmDialog)
        self.label_5.setObjectName(u"label_5")

        self.verticalLayout.addWidget(self.label_5)

        self.genre_combo = QComboBox(FilmDialog)
        self.genre_combo.setObjectName(u"genre_combo")

        self.verticalLayout.addWidget(self.genre_combo)

        self.label_6 = QLabel(FilmDialog)
        self.label_6.setObjectName(u"label_6")

        self.verticalLayout.addWidget(self.label_6)

        self.description_input = QTextEdit(FilmDialog)
        self.description_input.setObjectName(u"description_input")

        self.verticalLayout.addWidget(self.description_input)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.save_button = QPushButton(FilmDialog)
        self.save_button.setObjectName(u"save_button")

        self.horizontalLayout_2.addWidget(self.save_button)

        self.cancel_button = QPushButton(FilmDialog)
        self.cancel_button.setObjectName(u"cancel_button")

        self.horizontalLayout_2.addWidget(self.cancel_button)


        self.verticalLayout.addLayout(self.horizontalLayout_2)


        self.retranslateUi(FilmDialog)

        QMetaObject.connectSlotsByName(FilmDialog)
    # setupUi

    def retranslateUi(self, FilmDialog):
        FilmDialog.setWindowTitle(QCoreApplication.translate("FilmDialog", u"\u0414\u043e\u0431\u0430\u0432\u043b\u0435\u043d\u0438\u0435/\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u0444\u0438\u043b\u044c\u043c\u0430", None))
        self.label.setText(QCoreApplication.translate("FilmDialog", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435 \u0444\u0438\u043b\u044c\u043c\u0430:", None))
        self.label_2.setText(QCoreApplication.translate("FilmDialog", u"\u0420\u0435\u0436\u0438\u0441\u0441\u0435\u0440:", None))
        self.label_3.setText(QCoreApplication.translate("FilmDialog", u"\u0413\u043e\u0434 \u0432\u044b\u043f\u0443\u0441\u043a\u0430:", None))
        self.label_4.setText(QCoreApplication.translate("FilmDialog", u"\u041f\u0440\u043e\u0434\u043e\u043b\u0436\u0438\u0442\u0435\u043b\u044c\u043d\u043e\u0441\u0442\u044c (\u043c\u0438\u043d):", None))
        self.label_5.setText(QCoreApplication.translate("FilmDialog", u"\u0416\u0430\u043d\u0440:", None))
        self.label_6.setText(QCoreApplication.translate("FilmDialog", u"\u041e\u043f\u0438\u0441\u0430\u043d\u0438\u0435:", None))
        self.save_button.setText(QCoreApplication.translate("FilmDialog", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.cancel_button.setText(QCoreApplication.translate("FilmDialog", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
    # retranslateUi

