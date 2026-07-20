import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QGridLayout,
    QPushButton,
    QLineEdit,
    QVBoxLayout,
)

class Calculatrice(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculatrice PyQt")
        self.resize(300, 400)

        # Style global pour la fenêtre et l'écran
        self.setStyleSheet("background-color: #f0f0f0;")

        self.ecran = QLineEdit()
        self.ecran.setReadOnly(False)
        self.ecran.setStyleSheet("font-size: 20px; padding: 10px; background-color: white;")

        layout = QVBoxLayout()
        layout.addWidget(self.ecran)

        grille = QGridLayout()

        boutons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "0", ".", "=", "+"
        ]

        ligne = 0
        colonne = 0

        for texte in boutons:
            bouton = QPushButton(texte)
            bouton.clicked.connect(lambda checked, t=texte: self.cliquer(t))
            
            # --- APPLICATION DES COULEURS ---
            if texte.isdigit() or texte == ".":
                # Boutons numériques : Fond vert, texte blanc, belle police
                bouton.setStyleSheet("""
                    QPushButton {
                        background-color: #2ecc71; 
                        color: white; 
                        font-size: 18px; 
                        font-weight: bold;
                        border-radius: 5px;
                        padding: 10px;
                    }
                    QPushButton:hover {
                        background-color: #27ae60;
                    }
                """)
            else:
                # Boutons d'opération (y compris "=") : Fond blanc, texte noir
                bouton.setStyleSheet("""
                    QPushButton {
                        background-color: white; 
                        color: black; 
                        font-size: 18px; 
                        font-weight: bold;
                        border-radius: 5px;
                        padding: 10px;
                        border: 1px solid #bfe3cf;
                    }
                    QPushButton:hover {
                        background-color: #ecf0f1;
                    }
                """)
            
            grille.addWidget(bouton, ligne, colonne)

            colonne += 1
            if colonne == 4:
                colonne = 0
                ligne += 1

        # Bouton d'effacement (C)
        boutonC = QPushButton("C")
        boutonC.clicked.connect(self.ecran.clear)
        boutonC.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c; 
                color: white; 
                font-size: 18px; 
                font-weight: bold;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)

        layout.addLayout(grille)
        layout.addWidget(boutonC)

        self.setLayout(layout)

    def cliquer(self, texte):
        if texte == "=":
            try:
                resultat = str(eval(self.ecran.text()))
                self.ecran.setText(resultat)
            except:
                self.ecran.setText("Erreur")
        else:
            self.ecran.setText(self.ecran.text() + texte)

app = QApplication(sys.argv)

fenetre = Calculatrice()
fenetre.show()

app.exec()