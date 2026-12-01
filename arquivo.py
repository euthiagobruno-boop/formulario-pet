import turtle

# Cria a tela e a tartaruga
tela = turtle.Screen()
t = turtle.Turtle()

# Desenha um quadrado
for _ in range(4):
    t.forward(100)
    t.right(90)

# Mantém a janela aberta até você clicar nela
tela.exitonclick()

