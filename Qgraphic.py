# --------------------------------------------------------------
# Exemplo básico usando QGraphicsScene e QGraphicsView
# sem nenhum tipo de ajuste automático (fitInView).
#
# Objetivo:
# - Criar uma cena (o "mundo" onde os itens existem)
# - Adicionar um retângulo na cena
# - Exibir a cena em uma view (janela)
# 
# Aqui o retângulo NÃO se ajusta ao tamanho da janela.
# Se a janela ficar pequena demais, parte do retângulo some.
# Se ficar grande demais, o retângulo fica "pequeno na tela".
# --------------------------------------------------------------

from PyQt6.QtWidgets import QApplication, QGraphicsScene, QGraphicsView
from PyQt6.QtCore import QRectF
import sys

# Criamos a aplicação Qt
app = QApplication([])

# ----------------------------------------------------------
# 1) Criamos a cena — é como uma grande "folha" de desenho.
#    Tudo que será exibido no gráfico precisa estar aqui.
# ----------------------------------------------------------
scene = QGraphicsScene()

# ----------------------------------------------------------
# 2) Criamos um retângulo simples.
#    QRectF(x, y, largura, altura)
#
#    Aqui o retângulo tem dimensões 200 x 100 unidades.
#
#    IMPORTANTE: As unidades são abstratas. Pode-se interpretar
#    como milímetros, centímetros, pixels lógicos, etc.
# ----------------------------------------------------------
rect = QRectF(0, 0, 200, 100)
scene.addRect(rect)       # adiciona o retângulo à cena

# ----------------------------------------------------------
# 3) Criamos um QGraphicsView — uma janela que "enxerga" a cena.
#
#    Pense na cena como um mapa enorme,
#    e a view como uma câmera apontando para ele.
# ----------------------------------------------------------
view = QGraphicsView(scene)
view.setWindowTitle("Exemplo Básico - QGraphics (sem ajuste automático)")

# Ajustamos o tamanho inicial da janela
view.resize(400, 300)

# Exibimos a janela
view.show()

# Inicia o loop do Qt
sys.exit(app.exec())