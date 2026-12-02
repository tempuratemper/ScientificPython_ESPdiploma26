## Exercise: Conway's Game of Life

Here is a [wikipedia link](https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life)

### rules

The field is a grid of cells. Every cell is either **alive** (1) or **dead** (0). Each cell has **8 neighbours**: the cells touching it horizontally, vertically and diagonally. From one *generation* to the next, three rules decide what happens to every cell:

- an alive cell with 2 or 3 alive neighbours **survives**
- a dead cell with exactly 3 alive neighbours **is born**
- every other cell **dies** or stays dead ("too lonely", or "too crowded")

<img src="pictures/gol_rules.png" width="80%">

All births and deaths happen **at the same time**: the new generation is computed from the old one, and only then it replaces it. The cells on the border of the field have no neighbours outside: we simply leave the border dead.

The starting fields are in the `data` folder: `ships.txt` and `gun.txt`, tables of 0 and 1. This is `ships.txt` after 0, 15 and 30 generations: the shapes move.

<img src="pictures/gol_ships.png" width="60%">

You need to write one script - `gameoflife.py`. 

### steps and hints/instructions:

#### Step 1: the class, reading the field, drawing it

I'm giving you the structure, fill in according to comments

```python

import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap

GREEN = ListedColormap(["#E0E0E0", "green"]) # you can change the color to whatever you like

class GoF:

    def __init__(self, filename):
        self.field =  # read the file with numpy and transpose (cause of the way I created the file)
        self.new_field = # put zeros there - this is a second array, for the next generation
        self.N, self.M = # get them from the shape of what you read, they are dimensions
        self.generation = 0

    def show(self):
        plt.imshow(self.field, cmap=GREEN)
        plt.title(f"generation {self.generation}")
        plt.show() #or save

game = GoF("data/ships.txt") #make sure you have the right path
print(game.N, game.M, game.field.sum())   # should be 40 64 66.0
game.show() 
```

#### Step 2: the rules and the first evolution (python loops)

First create the rules for ONE cell, as a method that gets the value of the cell (0 or 1) and the number of alive neighbours and returns the new value:

```python
    def check_life(self, value, nsum):
        #put all the ifs here 

    def evolve(self):
        # here you need to get the new "generation"
        # two loops over the rows `i` and columns `j` of the **interior** of the field
        # For every cell add up its 8 neighbours
        # write the result of check_life into new_field
        # swap the fields
        #increase "generation"

   def run(self, nsteps):
        #call evolve nsteps times
```

After this step, you should be able to run (in "main" part) the following code and compare the pictures with what I showed

```python
game = GoF("data/ships.txt")
game.run(30)
game.show()  
```

#### Step 3: the gif

We need a gif and we can use `FuncAnimation` (I'm giving you a working part here):

```python
import matplotlib.animation as animation          # at the top of the file

    def save_gif(self, filename, nsteps, fps=5):
        fig, ax = plt.subplots()
        image = ax.imshow(self.field, cmap=GREEN) #change the color if you wish

        def update(frame):                        # FuncAnimation calls this with frame = 0, 1, 2, ...
            if frame > 0:                         # frame 0 is the picture we already have
                self.evolve()
            image.set_data(self.field)            # replace the numbers behind the picture
            ax.set_title(f"generation {self.generation}")
            return [image]

        anim = animation.FuncAnimation(fig, update, frames=nsteps + 1, interval=1000 / fps)
        anim.save(filename, writer=animation.PillowWriter(fps=fps))
        plt.close(fig)
```


#### Step 4: the second version, numpy slices instead of loops

Write "evolve_slices" that would do the calculation differently (and faster!).
Interior of the field is

```python
nsum[1:-1, 1:-1] = #fill the 8 "shifted" fields here
```

For the check_life, just add the following to the constructor:

```python
self.check_life_v=np.vectorize(self.check_life)
```

Check that you still get the same .gif (you need to modify which function you call to create it).

#### Step 5: timing

Now time both functions on 1000 iterations (make sure to not produce a gif of that!)

#### Step 6: we want to be even faster!

`np.vectorize` still calls `check_life` once per cell, in python. We can get rid of that call: the rules can be written for the whole array at once (create another function).  Use boolean masks we saw yesterday:

```python 
survive = # conditions on value and nsum here
born = # conditions on value and nsum here
# use np.where with those masks to get the field falues 
```
Time this version too.





