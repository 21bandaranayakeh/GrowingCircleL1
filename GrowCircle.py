import pygame
pygame.init()

screen = pygame.display.set_mode((600, 600))
screen.fill(255, 255, 255)
blue = (0, 0, 255)
pygame.display.update()

class Circle():
    def__init__(self, colour, pos, radius, width):
        self.circle_colour = colour
        self.circle_colour = colour
        self.circle_pos = pos
        self.circle_radius = radius
        self.circle_width = width
        self.circle_surface = screen

        def draw(self):
            self.Draw_Circle = pygame.draw.circle(self.circle_surface, self.circle_colour, self. circle_pos, self.circle_radius, self.circle_width)

        def grow(slef, r):
            self.circle_radius = self.circle_radius + radius
            self.Draw_Circle = 2
            self.Draw_Circle = pygame.draw.circle(self.circle_surface, self.circle_colour, self. circle_pos, self.circle_radius, self.circle_width)


circle = Circle(blue, (300, 300), 25, 5)
while True: