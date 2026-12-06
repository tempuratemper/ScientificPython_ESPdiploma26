import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap

AQUARIUM = ListedColormap(["lightskyblue", "darkorange"]) # you can change the color to whatever you like

class GOL:
  def __init__(self, filename):
    self.field = np.loadtxt(filename, dtype=int).T  # read the file with numpy and transpose (cause of the way I created the file)
    self.new_field = np.zeros_like(self.field)  # put zeros there - this is a second array, for the next generation
    self.N, self.M = self.field.shape  # get them from the shape of what you read, they are dimensions
    self.generation = 0

  def show(self):
    plt.imshow(self.field, cmap=AQUARIUM)
    plt.title(f"Generation {self.generation}")
    plt.show() # or save

  def check_life(self, value, nsum):
    if (value == 1) and (nsum < 2 or nsum > 3):
      return 0
    elif (value == 1) and (nsum == 2 or nsum == 3):
      return 1
    elif (value == 0) and (nsum == 3):
      return 1
    else:
      return 0

  def evolve(self):  # here you need to get the new "generation"
    for i in range(1, self.N - 1):  # two loops over the rows `i` and columns `j` of the **interior** of the field
      for j in range(1, self.M - 1):
        nsum = (self.field[i-1:i+2, j-1:j+2].sum() - self.field[i, j])  # for every cell add up its 8 neighbours
        self.new_field[i, j] = self.check_life(self.field[i, j], nsum)  # write the result of check_life into new_field
    self.field, self.new_field = self.new_field, self.field  # swap the fields
    self.generation += 1  # increase "generation"

  def run(self, nsteps):  # call evolve nsteps times
    for i in range(nsteps):
      self.evolve()
      # game.show()  # show the field after every step, you can comment this line if you want to see only the last generation
    
  def save_gif(self, filename, nsteps, fps=5):
    fig, ax = plt.subplots()
    image = ax.imshow(self.field, cmap=AQUARIUM) # change the color if you wish

    def update(frame):                        # FuncAnimation calls this with frame = 0, 1, 2, ...
      if frame > 0:                         # frame 0 is the picture we already have
        self.evolve()
        image.set_data(self.field)            # replace the numbers behind the picture
        ax.set_title(f"generation {self.generation}")
      
      return [image]

    anim = animation.FuncAnimation(fig, update, frames=nsteps + 1, interval=1000 / fps)
    anim.save(filename, writer=animation.PillowWriter(fps=fps))
    plt.close(fig)

game = GOL("/Users/JeniñaClaireYulo/ScientificPython_ESPdiploma26/data/ships.txt") # make sure you have the right path
print(game.N, game.M)   # should be 40 64 

game = GOL("/Users/JeniñaClaireYulo/ScientificPython_ESPdiploma26/data/ships.txt")
game.save_gif("/Users/JeniñaClaireYulo/ScientificPython_ESPdiploma26/data/ships.gif", 30, fps=5) # make sure you have the right path
