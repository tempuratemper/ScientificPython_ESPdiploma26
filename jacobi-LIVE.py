import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

class jacobi:
  def __init__(self,filename,nsteps):
    self.field=np.loadtxt(filename)
    self.new_field=self.field.copy()
    self.nsteps=nsteps
    self.step=0
    
  def print(self):
     plt.imshow(self.field)
     plt.show()
     
  def evolve(self):
    self.new_field[1:-1,1:-1]=0.25*(self.field[0:-2,1:-1]+self.field[2:,1:-1]+self.field[1:-1,0:-2]+self.field[1:-1,2:])
    self.new_field, self.field=self.field, self.new_field
    self.step=self.step+1
    
  def run(self):
    for i in range(self.nsteps):
      self.evolve()
     
  def save_gif(self, filename, every, fps=5):
        fig, ax = plt.subplots()
        image = ax.imshow(self.field) #change the color if you wish

        def update(frame):                        # FuncAnimation calls this with frame = 0, 1, 2, ...
            if frame > 0:# frame 0 is the picture we already have
              for i in range(every):
                self.evolve()
              image.set_data(self.field)            # replace the numbers behind the picture
              ax.set_title(f"step {self.step}")
            return [image]

        anim = animation.FuncAnimation(fig, update, frames=self.nsteps//every + 1, interval=1000 / fps)
        anim.save(filename, writer=animation.PillowWriter(fps=fps))
        plt.close(fig)   
     
     
     
if __name__=="__main__":
  simulation=jacobi("data/jacobi.txt",1000)
  #simulation.run()
  #simulation.print()
  simulation.save_gif("jacobi.gif",20) 
