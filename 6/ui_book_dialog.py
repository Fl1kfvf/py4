# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'book_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpinBox,
    QVBoxLayout, QWidget)

class Ui_BookDialog(object):
    def setupUi(self, BookDialog):
        if not BookDialog.objectName():
            BookDialog.setObjectName(u"BookDialog")
        BookDialog.resize(500, 400)
        self.verticalLayout = QVBoxLayout(BookDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.form_layout = QVBoxLayout()
        self.form_layout.setObjectName(u"form_layout")
        self.label = QLabel(BookDialog)
        self.label.setObjectName(u"label")

        self.form_layout.addWidget(self.label)

        self.title_input = QLineEdit(BookDialog)
        self.title_input.setObjectName(u"title_input")

        self.form_layout.addWidget(self.title_input)

        self.label_2 = QLabel(BookDialog)
        self.label_2.setObjectName(u"label_2")

        self.form_layout.addWidget(self.label_2)

        self.author_input = QLineEdit(BookDialog)
        self.author_input.setObjectName(u"author_input")

        self.form_layout.addWidget(self.author_input)

        self.label_3 = QLabel(BookDialog)
        self.label_3.setObjectName(u"label_3")

        self.form_layout.addWidget(self.label_3)

        self.year_input = QSpinBox(BookDialog)
        self.year_input.setObjectName(u"year_input")
        self.year_input.setMinimum(1000)
        self.year_input.setMaximum(2100)
        self.year_input.setValue(2023)

        self.form_layout.addWidget(self.year_input)

        self.label_4 = QLabel(BookDialog)
        self.label_4.setObjectName(u"label_4")

        self.form_layout.addWidget(self.label_4)

        self.genre_input = QLineEdit(BookDialog)
        self.genre_input.setObjectName(u"genre_input")

        self.form_layout.addWidget(self.genre_input)

        self.image_layout = QHBoxLayout()
        self.image_layout.setObjectName(u"image_layout")
        self.browse_button = QPushButton(BookDialog)
        self.browse_button.setObjectName(u"browse_button")

        self.image_layout.addWidget(self.browse_button)

        self.image_path_label = QLabel(BookDialog)
        self.image_path_label.setObjectName(u"image_path_label")

        self.image_layout.addWidget(self.image_path_label)


        self.form_layout.addLayout(self.image_layout)


        self.horizontalLayout.addLayout(self.form_layout)

        self.image_label = QLabel(BookDialog)
        self.image_label.setObjectName(u"image_label")
        self.image_label.setMinimumSize(QSize(200, 250))
        self.image_label.setMaximumSize(QSize(200, 250))
        self.image_label.setStyleSheet(u"border: 1px solid gray; background-color: #f0f0f0;")
        self.image_label.setAlignment(Qt.AlignCenter)

        self.horizontalLayout.addWidget(self.image_label)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.button_layout = QHBoxLayout()
        self.button_layout.setObjectName(u"button_layout")
        self.save_button = QPushButton(BookDialog)
        self.save_button.setObjectName(u"save_button")

        self.button_layout.addWidget(self.save_button)

        self.cancel_button = QPushButton(BookDialog)
        self.cancel_button.setObjectName(u"cancel_button")

        self.button_layout.addWidget(self.cancel_button)


        self.verticalLayout.addLayout(self.button_layout)


        self.retranslateUi(BookDialog)

        QMetaObject.connectSlotsByName(BookDialog)
    # setupUi

    def retranslateUi(self, BookDialog):
        BookDialog.setWindowTitle(QCoreApplication.translate("BookDialog", u"\u0414\u043e\u0431\u0430\u0432\u043b\u0435\u043d\u0438\u0435/\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u043a\u043d\u0438\u0433\u0438", None))
        self.label.setText(QCoreApplication.translate("BookDialog", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435:", None))
        self.label_2.setText(QCoreApplication.translate("BookDialog", u"\u0410\u0432\u0442\u043e\u0440:", None))
        self.label_3.setText(QCoreApplication.translate("BookDialog", u"\u0413\u043e\u0434 \u0438\u0437\u0434\u0430\u043d\u0438\u044f:", None))
        self.label_4.setText(QCoreApplication.translate("BookDialog", u"\u0416\u0430\u043d\u0440:", None))
        self.browse_button.setText(QCoreApplication.translate("BookDialog", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c \u0438\u0437\u043e\u0431\u0440\u0430\u0436\u0435\u043d\u0438\u0435", None))
        self.image_path_label.setText(QCoreApplication.translate("BookDialog", u"\u0418\u0437\u043e\u0431\u0440\u0430\u0436\u0435\u043d\u0438\u0435 \u043d\u0435 \u0432\u044b\u0431\u0440\u0430\u043d\u043e", None))
        self.image_label.setText(QCoreApplication.translate("BookDialog", u"\u0418\u0437\u043e\u0431\u0440\u0430\u0436\u0435\u043d\u0438\u0435 \u043a\u043d\u0438\u0433\u0438", None))
        self.save_button.setText(QCoreApplication.translate("BookDialog", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.cancel_button.setText(QCoreApplication.translate("BookDialog", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
    # retranslateUi

