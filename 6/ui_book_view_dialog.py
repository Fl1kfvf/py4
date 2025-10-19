# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'book_view_dialog.ui'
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
    QPushButton, QSizePolicy, QVBoxLayout, QWidget)

class Ui_BookViewDialog(object):
    def setupUi(self, BookViewDialog):
        if not BookViewDialog.objectName():
            BookViewDialog.setObjectName(u"BookViewDialog")
        BookViewDialog.resize(500, 400)
        self.verticalLayout = QVBoxLayout(BookViewDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.info_layout = QVBoxLayout()
        self.info_layout.setObjectName(u"info_layout")
        self.title_label = QLabel(BookViewDialog)
        self.title_label.setObjectName(u"title_label")
        self.title_label.setStyleSheet(u"font-size: 16px; font-weight: bold;")

        self.info_layout.addWidget(self.title_label)

        self.author_label = QLabel(BookViewDialog)
        self.author_label.setObjectName(u"author_label")

        self.info_layout.addWidget(self.author_label)

        self.year_label = QLabel(BookViewDialog)
        self.year_label.setObjectName(u"year_label")

        self.info_layout.addWidget(self.year_label)

        self.genre_label = QLabel(BookViewDialog)
        self.genre_label.setObjectName(u"genre_label")

        self.info_layout.addWidget(self.genre_label)


        self.horizontalLayout.addLayout(self.info_layout)

        self.image_label = QLabel(BookViewDialog)
        self.image_label.setObjectName(u"image_label")
        self.image_label.setMinimumSize(QSize(200, 250))
        self.image_label.setMaximumSize(QSize(200, 250))
        self.image_label.setStyleSheet(u"border: 1px solid gray; background-color: #f0f0f0;")
        self.image_label.setAlignment(Qt.AlignCenter)

        self.horizontalLayout.addWidget(self.image_label)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.close_button = QPushButton(BookViewDialog)
        self.close_button.setObjectName(u"close_button")

        self.verticalLayout.addWidget(self.close_button)


        self.retranslateUi(BookViewDialog)

        QMetaObject.connectSlotsByName(BookViewDialog)
    # setupUi

    def retranslateUi(self, BookViewDialog):
        BookViewDialog.setWindowTitle(QCoreApplication.translate("BookViewDialog", u"\u041f\u0440\u043e\u0441\u043c\u043e\u0442\u0440 \u043a\u043d\u0438\u0433\u0438", None))
        self.title_label.setText(QCoreApplication.translate("BookViewDialog", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.author_label.setText(QCoreApplication.translate("BookViewDialog", u"\u0410\u0432\u0442\u043e\u0440", None))
        self.year_label.setText(QCoreApplication.translate("BookViewDialog", u"\u0413\u043e\u0434", None))
        self.genre_label.setText(QCoreApplication.translate("BookViewDialog", u"\u0416\u0430\u043d\u0440", None))
        self.image_label.setText(QCoreApplication.translate("BookViewDialog", u"\u0418\u0437\u043e\u0431\u0440\u0430\u0436\u0435\u043d\u0438\u0435 \u043a\u043d\u0438\u0433\u0438", None))
        self.close_button.setText(QCoreApplication.translate("BookViewDialog", u"\u0417\u0430\u043a\u0440\u044b\u0442\u044c", None))
    # retranslateUi

