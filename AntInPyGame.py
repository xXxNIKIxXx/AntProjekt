import random
#import pylab

import pygame
from pygame.locals import *
import random

pygame.init()

clock = pygame.time.Clock()

# Set up the drawing window
screen = pygame.display.set_mode([500, 500])

# Initialize Text
pygame.font.init()
font = pygame.font.SysFont('Arial', 20)

# Some Variables for setup
colorRed = (255, 0, 0)
colorBlue = (0, 0, 255)

global food_amount, simulate_distance, num_ants, food_value
food_amount = 100
simulate_distance = 20000
num_ants = 5
food_value = 50

class World(object):
    def __init__(self):
        self.nests = []
        self.food = []

    def create(self):
        """
        World is created and filled with Nests and Ants. Each Nest belongs to one Queen
        """
        #Create Nest
        MyNest = Nest(250, 250)

        MyQueen = Queen(MyNest)

        #Fill Nest with 5 Ants
        for i in range(num_ants):
            MyAnt = Ant(MyNest, MyQueen)
            MyNest.add_ant(MyAnt)
        #Append nest to nest list
        self.nests.append(MyNest)

        #Add 10 food sources at random locations
        for i in range(food_amount):
            self.food.append(Food(random.randint(0, 500), random.randint(0, 500)))

    def simulate(self):
        """
        Simulates 10000 time steps of the world
        """
        for i in range(simulate_distance):
            for N in self.nests:
                N.check_foundFood()
                for a in N.ants:
                    a.walk()
                    a.check_food(self.food)

        print("######################################")
        print("Total food store of Nest: ",N.food_store)
        print("Total number of Ants in Nest: ",len(N.ants))
        print("Known food locactions of Nest: ", N.known_foods)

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
        for index, N in enumerate(self.nests):
            nx.append(N.x)
            ny.append(N.y)

            # Plot Ants
            for A in N.ants:
                ax.plot(A.xpast, A.ypast, lw = 0.2)#, color = colors[index])

        #Create list of all Food Coordinates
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

        # Plot Nests
        ax.plot(nx, ny, marker = "o", ls = "None", markersize = 8, color  = colors[index], label = "Nest")

        # Plot Food
        ax.plot(fx, fy, marker = "v", ls = "None", markersize = 8, color = "black", label = "Food Source")
        ax.plot(fx_empty, fy_empty, marker = "v", ls = "None", markersize = 8, color = "grey", label = "Empty Food Source")
        ax.set_xlim(0, 500)
        ax.set_ylim(0, 500)
        ax.legend()
        pylab.show()

class Nest(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.ants = []
        self.food_store = 0
        self.known_foods = []
        self.silent = True

    def add_ant(self, ant):
        """ Adds an ant to the nest"""
        self.ants.append(ant)

    def check_foundFood(self):
        """
        Checks for each ant of the nest, if they
        have found food and are currently in the Nest
        """
        for A in self.ants:
            #if ant is in nest and carries food
            if ((A.x, A.y) == (self.x, self.y)) and A.food_store>0:
                if not self.silent: print("FoodLocation is in Nest")



                # Fill Food Store and add Food Source Location
                self.food_store += A.food_store
                if A.foundFood not in self.known_foods:
                    self.known_foods.append(A.foundFood)

                # Remove Food from Ant and set random target food
                A.target_food = random.choice(self.known_foods)
                A.foundFood = False
                A.food_store = 0


class Queen(object):
    def __init__(self, MyNest):
        self.MyNest = MyNest

    def breed(self):
        if self.MyNest.food_store >= 5:
            self.MyNest.food_store -= 5
            self.MyNest.add_ant(Ant(self.MyNest))



class Ant(object):
    def __init__(self, MyNest, MyQueen):
        # Current position of Ant
        self.x = MyNest.x
        self.y = MyNest.y

        # Lifetime of Ant
        self.lifetime = simulate_distance

        # Maximum speed of ant
        self.speed = 5

        # Food store of the ant, e.g. how much food
        # does the ant carry currently
        self.food_store = 0

        # nest of the ant
        self.MyNest = MyNest
        self.MyQueen = MyQueen

        # State of Ants
        self.foundFood = False

         # If not False, self.target_food is a tuple with the food location (x, y)
        self.target_food = False

        #List of all x and y coordinates walked on
        self.xpast = []
        self.ypast = []

        # Maximum number of past steps that are drawn for the ant
        self.nsteps = 10000
        self.silent = True

    def check_food(self, food):
        """
        Checks if ant has found food
        """
        for f in food:
            if (self.x, self.y) == (f.x, f.y):
                if not self.silent: print("YAY!, I found Food", self.x, self.y)

                # If food is not empty, collect food
                if f.amount >= 1:
                    self.foundFood = self.x, self.y
                    self.food_store += 1
                    f.amount -= 1
                # If food is empty, remove target from Ant
                else:
                    self.target_food = False


    def walk_random(self):
        """ Ant walks in random direction """
        self.x += random.randint(-1*self.speed, 1*self.speed)
        self.y += random.randint(-1*self.speed, 1*self.speed)

    def walk_toTarget(self, target):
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
            self.walk_random()
            if not self.silent: print("Searching for food", self.x, self.y)

        # If Ant carries food, return to nest
        elif self.food_store > 0:
            self.walk_toTarget((self.MyNest.x, self.MyNest.y))
            if not self.silent: print("On my way to nest", self.x, self.y)

        # If Ant carries no food (has an empty food_store), but has target food: go to food
        # Oh my Good, who deleted this part of the Code. It´s crucial
        # for the Ants to go to a known food location

        elif self.food_store == 0 and self.target_food != False:
            self.walk_toTarget((self.target_food[0], self.target_food[1]))

        self.xpast.append(self.x)
        self.ypast.append(self.y)

        # Crop past coordinates to length of self.nsteps
        if len(self.xpast)>self.nsteps: self.xpast = self.xpast[1:]
        if len(self.ypast)>self.nsteps: self.ypast = self.ypast[1:]

class Food(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.amount = random.randint(1, food_value)


MyWorld = World()
MyWorld.create()
MyWorld.simulate()
MyWorld.draw()