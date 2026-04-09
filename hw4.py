import turtle
class Figure:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.speed(0)

    def setPosition(self, x, y):
        self.x = x
        self.y = y

    def show(self):
        self.draw("black")

    def hide(self):
        self.draw("white")

    def draw(self, color):
        pass

class Cross(Figure):
    def draw(self, color):
        self.t.color(color)
        self.t.penup()
        self.t.goto(self.x - 20, self.y - 20)
        self.t.pendown()
        self.t.goto(self.x + 20, self.y + 20)

        self.t.penup()
        self.t.goto(self.x - 20, self.y + 20)
        self.t.pendown()
        self.t.goto(self.x + 20, self.y - 20)

class Nought(Figure):
    def draw(self, color):
        self.t.color(color)
        self.t.penup()
        self.t.goto(self.x, self.y - 25)
        self.t.pendown()
        self.t.circle(25)

class Board(Figure):
    def draw(self, color):
        self.t.color(color)
        self.t.penup()
        self.t.goto(-50, 150)
        self.t.pendown()
        self.t.goto(-50, -150)
        self.t.penup()
        self.t.goto(50, 150)
        self.t.pendown()
        self.t.goto(50, -150)

        self.t.penup()
        self.t.goto(-150, 50)
        self.t.pendown()
        self.t.goto(150, 50)
        self.t.penup()
        self.t.goto(-150, -50)
        self.t.pendown()
        self.t.goto(150, -50)

board_state = [[None]*3 for _ in range(3)]
turn = "X"

def click(x, y):
    global turn

    col = int((x + 150) // 100)
    row = int((150 - y) // 100)

    if 0 <= row < 3 and 0 <= col < 3:
        if board_state[row][col] is None:
            px = -100 + col * 100
            py = 100 - row * 100
            if turn == "x":
                fig = Cross()
                turn = "0"
            else:
                fig = Nought()
                turn = "x"
            fig.setPosition(px, py)
            fig.show()
            board_state[row][col] = fig
        
screen = turtle.Screen()
screen.setup(400, 400)

board = Board()
board.show()

screen.onclick(click)
screen.listen()

turtle.done()

        
        

