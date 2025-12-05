# --------------------------------------------------------------------
# Exemplo usando QGraphicsScene + QGraphicsView com:
# - fitInView() : ajusta o "zoom" automaticamente
# - KeepAspectRatio : mantém a proporção do retângulo sem distorcer
# - resizeEvent : atualiza o zoom sempre que a janela muda de tamanho
#
# Objetivo:
# - Garantir que o retângulo SEMPRE apareça inteiro na tela
# - Sem deformar sua forma quando a janela é redimensionada
# --------------------------------------------------------------------

from PyQt6.QtWidgets import QApplication, QGraphicsScene, QGraphicsView
from PyQt6.QtCore import QRectF, Qt
import sys

class View(QGraphicsView):
    def __init__(self):
        super().__init__()

        # ----------------------------------------------------------
        # 1) Criamos a cena onde os objetos gráficos ficam.
        # ----------------------------------------------------------
        self.scene = QGraphicsScene()
        self.setScene(self.scene)

        # ----------------------------------------------------------
        # 2) Criamos o retângulo que será exibido.
        # ----------------------------------------------------------
        self.rect = QRectF(0, 0, 200, 100)
        self.scene.addRect(self.rect)

        # ----------------------------------------------------------
        # Ajustes da janela
        # ----------------------------------------------------------
        self.setWindowTitle("Exemplo com fitInView + KeepAspectRatio")
        self.resize(400, 300)

        # ----------------------------------------------------------
        # 3) Ajuste inicial do zoom
        #
        # fitInView(item, modo_de_aspecto)
        #
        # O Qt.AspectRatioMode.KeepAspectRatio garante que:
        #   - o retângulo não será distorcido
        #   - o zoom sempre mostrará o retângulo inteiro
        #
        # Aqui estamos pedindo para a view "olhar" exatamente
        # para o retângulo recém criado.
        # ----------------------------------------------------------
        self.fitInView(self.rect, Qt.AspectRatioMode.KeepAspectRatio)

    # ----------------------------------------------------------
    # 4) Redimensionamento da janela:
    #
    # O método abaixo é chamado automaticamente sempre que
    # a janela muda de tamanho.
    #
    # Reaplicamos fitInView para recalcular o zoom.
    # ----------------------------------------------------------
    def resizeEvent(self, event):
        # Chamamos o método original do Qt primeiro
        super().resizeEvent(event)

        # Depois ajustamos novamente o zoom:
        self.fitInView(self.rect, Qt.AspectRatioMode.KeepAspectRatio)


# ----------------------------------------------------------
# Execução principal do aplicativo
# ----------------------------------------------------------
app = QApplication([])

view = View()
view.show()

sys.exit(app.exec())