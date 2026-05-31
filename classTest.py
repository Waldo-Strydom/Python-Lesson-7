import pygame
import random
pygame.init()
run = True
white = (255,255,255)
red = (255,0,0)
pink = (255,88,237)
blue = (0,0,255)
yellow = (235,231,26)

width, height = 1000,800

display_surface = pygame.display.set_mode((width, height))

pygame.display.set_caption("Class Test")

font_style = pygame.font.SysFont("Times New Roman", 50)
clock = pygame.time.Clock()

col_timer = 0
r = random.randint(0,255)
g = random.randint(0,255)
b = random.randint(0,255)

class Square:
    def __init__(self, size, speed, dir, color):
        self.size = size
        self.speed = speed
        self.dir = dir
        self.color = color

    def move_right(self,dt):
       x = self.dir.x
       x+=self.speed * dt
       self.dir.x = x
       s = pygame.FRect(x,self.dir.y,self.size,self.size)
       pygame.draw.rect(display_surface, self.color,s)

    def move_left(self,dt):
       x = self.dir.x
       x-=self.speed * dt
       self.dir.x = x
       s = pygame.FRect(x,self.dir.y,self.size,self.size)
       pygame.draw.rect(display_surface, self.color,s)

    def move_down(self,dt):
       y = self.dir.y
       y+=self.speed * dt
       self.dir.y = y
       s = pygame.FRect(self.dir.x,y,self.size,self.size)
       pygame.draw.rect(display_surface, self.color,s)

    def grow(self,dt):
        growth = self.size
        growth+= 1*dt
        self.size = growth
        s = pygame.FRect(self.dir.x,self.dir.y,self.size,self.size)
        pygame.draw.rect(display_surface, self.color,s)
    
    def color_change(self, dt):
        global col_timer
        
        
        col = (r,g,b)
        s = pygame.FRect(self.dir.x,self.dir.y,self.size,self.size)
        pygame.draw.rect(display_surface,col,s)
        

      

#Add squares here      
red_s = Square(50,150,pygame.math.Vector2(0,0),red)

pink_s =Square(50,300,pygame.math.Vector2(width,60),pink)

blue_s = Square(50,150,pygame.math.Vector2(width/2,120),blue)

col_s = Square(50,150,pygame.math.Vector2(width/2,240),blue)
def draw(dt):
    global col_timer, r,g,b
    print(display_surface)
    display_surface.fill(white)
    
    red_s.move_right(dt)
    pink_s.move_left(dt)
    pink_s.move_down(dt)
    blue_s.grow(dt)
    if col_timer>=2.5:
        r = random.randint(0,255)
        g = random.randint(0,255)
        b = random.randint(0,255)
        col_s.color_change(dt)
        col_timer=0
    else:
        col_timer+=dt
        col_s.color_change(dt)
    pygame.display.update()


def main():
    global run

    while run:
        dt = clock.tick(60)/1000

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run= False
        
        draw(dt)
    
    pygame.quit()




if __name__ == "__main__":
    main()
