import random
import pylab
import os
import matplotlib
from matplotlib import animation

"""
Default.py
A simpler, self-contained matplotlib animation of the ant world. This
file demonstrates the same world model as `Better_Default.py` but
returns the `FuncAnimation` object for callers to save or display.
"""


class World(object):
    def __init__(self):
        self.nests = []
        self.food = []

    def create(self):
        """
        World is created and filled with Nests and Ants. Each Nest belongs to one Queen
        """
        # Create Nest
        MyNest = Nest(250, 250)

        # Add a queen to the Nest
        MyNest.add_queen(Queen(MyNest))

        # Fill Nest with 5 Ants
        for i in range(5):
            MyAnt = Ant(MyNest)
            MyNest.add_ant(MyAnt)

        # Append nest to nest list
        self.nests.append(MyNest)

        # Add 10 food sources at random locations
        for i in range(100):
            self.food.append(Food(random.randint(0, 500), random.randint(0, 500)))

    def simulate(self):
        """
        Simulates 10000 time steps of the world
        """

        for N in self.nests:
            N.check_foundFood()
            N.queen.check_food()
            for a in N.ants:
                a.walk()
                a.check_food(self.food)

    def update(self, i):
        self.simulate()
        for index, N in enumerate(self.nests):
            # Plot Ants
            for index2, A in enumerate(N.ants):
                self.data[index2][0].set_data(A.xpast, A.ypast)

    def draw(self):
        """
        Draws the location of all nests, food sources and Ants
        after 10000 World steps
        """
        # Define Color Sets
        colors = ["red", "blue", "green", "purple"]

        # Create Figure and Axis Object
        fig = pylab.figure()
        ax = fig.gca()

        # Create list of all Nest Coordinates
        nx = []
        ny = []

        self.data = []
        for i in range(20): self.data.append(0)

        for index, N in enumerate(self.nests):
            nx.append(N.x)
            ny.append(N.y)

            # Plot Ants
            # for index2, A in enumerate(N.ants):
            #    self.data[index2]=ax.plot(A.xpast, A.ypast, lw = 0.5)#, color = colors[index])
            for i in range(20):
                self.data[i] = ax.plot([0], [0], lw=0.5)
        # Create list of all Food Coordinates
        fx = []
        fy = []
        fx_empty = []
        fy_empty = []
        for F in self.food:
            if F.amount > 0:
                fx.append(F.x)
                fy.append(F.y)
            else:
                fx_empty.append(F.x)
                fy_empty.append(F.y)

        # Plot Nests (colors chosen from `colors` list)
        ax.plot(nx, ny, marker="o", ls="None", markersize=8, color=colors[index], label="Nest")

        # Plot Food (filled and depleted sources)
        ax.plot(fx, fy, marker="v", ls="None", markersize=8, color="black", label="Food Source")
        ax.plot(fx_empty, fy_empty, marker="v", ls="None", markersize=8, color="grey", label="Empty Food Source")
        ax.set_xlim(0, 500)
        ax.set_ylim(0, 500)
        ax.legend()
        # Create and return the animation object so the calling code can
        # either save it (non-interactive backends) or display it.
        self.anim = matplotlib.animation.FuncAnimation(fig, self.update, interval=30, blit=False, frames=1000)
        return self.anim
        # f = r"c://Users/chris/Desktop/animation.gif"
        # writergif = animation.PillowWriter(fps=30)
        # self.anim.save(f, writer=writergif)


class Nest(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.ants = []
        self.queen = None
        self.food_store = 0
        self.known_foods = []

        self.silent = True

    def add_ant(self, ant):
        """ Adds an ant to the nest"""
        pass
        self.ants.append(ant)

    def add_queen(self, queen):
        """ Adds a queen to the nest """
        self.queen = queen

    def check_foundFood(self):
        """
        Checks for each ant of the nest, if they
        have found food and are currently in the Nest
        """
        for A in self.ants:
            # if ant is in nest and carries food
            if ((A.x, A.y) == (self.x, self.y)) and A.food_store > 0:
                if not self.silent: print("FoodLocation is in Nest")

                # Fill Food Store and add Food Source Location
                self.food_store += A.food_store
                if A.foundFood not in self.known_foods:
                    self.known_foods.append(A.foundFood)

                # Remove Food from Ant and set random target food
                A.target_food = random.choice(self.known_foods)
                A.foundFood = False
                A.food_store = 0


class Ant(object):
    def __init__(self, MyNest):
        # Current position of Ant
        self.x = MyNest.x
        self.y = MyNest.y

        # Lifetime of Ant
        self.lifetime = 10000

        # Maximum speed of ant
        self.speed = 5

        # Food store of the ant, e.g. how much food
        # does the ant carry currently
        self.food_store = 0

        # nest of the ant
        self.MyNest = MyNest

        # State of Ants
        self.foundFood = False
        self.target_food = False

        # List of all x and y coordinates walked on
        self.xpast = []
        self.ypast = []

        # Maximum number of past steps that are drawn for the ant
        self.nsteps = 200
        self.silent = True

    def check_food(self, food):
        """
        Checks if ant has found food
        """
        for f in food:
            if (self.x, self.y) == (f.x, f.y):
                if not self.silent: print("YAY!, I found Food", self.x, self.y)

                # If food is not empty, collect food
                if f.amount >= 0:
                    self.foundFood = self.x, self.y
                    self.food_store += 1
                    f.amount -= 1
                # If food is empty, remove target from Ant
                else:
                    self.target_food = False

    def __walk__random(self):
        """ Ant walks in random direction """
        self.x += random.randint(-1 * self.speed, 1 * self.speed)
        self.y += random.randint(-1 * self.speed, 1 * self.speed)

    def __walk__toTarget(self, target):
        """ Ant walks to given Target """
        xdistance = target[0] - self.x
        ydistance = target[1] - self.y

        if xdistance > 0:
            self.x += random.randint(0, 1 * self.speed)
        else:
            self.x += random.randint(-1 * self.speed, 0)

        if ydistance > 0:
            self.y += random.randint(0, 1 * self.speed)
        else:
            self.y += random.randint(-1 * self.speed, 0)

    def walk(self):
        """
        Determines in which direction the ant is going.
        It can go either in a random direction or to a
        given target.
        """
        self.lifetime -= 1

        # If Ant has not foundFood and has no food target: walk in
        # random direction
        if not self.foundFood and not self.target_food:
            self.__walk__random()
            if not self.silent: print("Searching for food", self.x, self.y)

        # If Ant carries food, return to nest
        elif self.food_store > 0:
            self.__walk__toTarget((self.MyNest.x, self.MyNest.y))
            if not self.silent: print("On my way to nest", self.x, self.y)

        # If Ant carries no food, but has target food: go to food
        elif self.food_store == 0 and self.target_food:
            self.__walk__toTarget((self.target_food[0], self.target_food[1]))
            if not self.silent: print("On my way to food", self.x, self.y)

        self.xpast.append(self.x)
        self.ypast.append(self.y)

        # Crop past coordinates to length of self.nsteps
        if len(self.xpast) > self.nsteps: self.xpast = self.xpast[1:]
        if len(self.ypast) > self.nsteps: self.ypast = self.ypast[1:]


class Queen(object):
    def __init__(self, MyNest):
        self.x = MyNest.x
        self.y = MyNest.y
        self.MyNest = MyNest

    def check_food(self):
        """
        Checks how much food is in the store
        If its above 50: Add an Ant to the nest and remove
        50 food from Nest food store.
        """
        if self.MyNest.food_store > 1:
            if len(self.MyNest.ants) < 20:
                print(len(self.MyNest.ants))
                self.MyNest.add_ant(Ant(self.MyNest))
            self.MyNest.food_store -= 1


class Food(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.amount = random.randint(1, 50)


MyWorld = World()
MyWorld.create()
anim = MyWorld.draw()

# If backend is non-interactive (Agg), save the animation to a file
backend = matplotlib.get_backend().lower()
if "agg" in backend:
    out = os.path.join(os.path.dirname(__file__), "animation.gif")
    try:
        writergif = animation.PillowWriter(fps=30)
        anim.save(out, writer=writergif)
        print("Saved animation to", out)
    except Exception as e:
        print("Could not save animation automatically:", e)
        print("Switch to an interactive backend (e.g. TkAgg) to display with pylab.show()")
else:
    pylab.show()
