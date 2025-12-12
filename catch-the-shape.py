import tkinter as tk
import random



class CatchTheShape:
    def __init__(self, root):
        self.root = root
        self.root.title("Catch the Shape")
        self.root.geometry("400x500")
        self.root.resizable(False, False)

       
        self.score = 0
        self.lives = 3
        self.shape_speed = 100  
        self.shape_pos = [random.randint(50, 350), 0] 

       
        self.score_label = tk.Label(root, text=f"Score: {self.score}", font=("Arial", 14))
        self.score_label.pack(pady=5)
        self.lives_label = tk.Label(root, text=f"Lives: {self.lives}", font=("Arial", 14))
        self.lives_label.pack(pady=5)

        self.canvas = tk.Canvas(root, width=400, height=400, bg="white")
        self.canvas.pack()

        self.basket = self.canvas.create_rectangle(170, 370, 230, 390, fill="blue")

      
        self.shape = self.canvas.create_oval(self.shape_pos[0]-15, self.shape_pos[1]-15,
                                             self.shape_pos[0]+15, self.shape_pos[1]+15, fill="red")

        
        self.root.bind('<Left>', self.move_left)
        self.root.bind('<Right>', self.move_right)

        
        self.game_running = True
        self.move_shape()

    def move_left(self, event):
        if self.game_running:
            x1, y1, x2, y2 = self.canvas.coords(self.basket)
            if x1 > 0:
                self.canvas.move(self.basket, -20, 0)

    def move_right(self, event):
        if self.game_running:
            x1, y1, x2, y2 = self.canvas.coords(self.basket)
            if x2 < 400:
                self.canvas.move(self.basket, 20, 0)

    def move_shape(self):
        if not self.game_running:
            return

        self.canvas.move(self.shape, 0, 20)
        self.shape_pos[1] += 20

        if self.check_catch():
            self.score += 1
            self.score_label.config(text=f"Score: {self.score}")
            self.reset_shape()
        elif self.shape_pos[1] >= 400:
            self.lives -= 1
            self.lives_label.config(text=f"Lives: {self.lives}")
            if self.lives <= 0:
                self.end_game()
                return
            self.reset_shape()

      
        self.root.after(self.shape_speed, self.move_shape)

    def check_catch(self):
        x1, y1, x2, y2 = self.canvas.coords(self.basket)
        sx1, sy1, sx2, sy2 = self.canvas.coords(self.shape)

        if sy2 >= y1 and sy2 <= y2 and sx1 >= x1 and sx2 <= x2:
            return True
        return False

    def reset_shape(self):
        self.shape_pos = [random.randint(15, 385), 0]
        self.canvas.coords(self.shape, self.shape_pos[0]-15, self.shape_pos[1]-15,
                                         self.shape_pos[0]+15, self.shape_pos[1]+15)

   
    def end_game(self):
        self.game_running = False
        self.canvas.create_text(200, 200, text=f"Game Over!\nFinal Score: {self.score}",
                                font=("Arial", 18), fill="red")

if __name__ == '__main__':
    root = tk.Tk()
    CatchTheShape(root)
    root.mainloop()