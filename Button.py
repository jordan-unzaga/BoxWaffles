import pygame.font
class Button:
    def __init__(self, box_waffles, msg):
        self.settings = box_waffles.settings

        self.screen = box_waffles.screen
        self.screen_rect = self.screen.get_rect()

        self.width, self.height = 200, 50

        self.button_color = (220,80,90)
        self.text_color = (255,255,255)
        self.font = self.settings.game_font

        self.rect = pygame.Rect(0,0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        self.Hprep_msg(msg)


    def Hprep_msg(self,msg):
        self.msg_image = self.font.render(msg, True, self.text_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center


    def draw_button(self):
        self.screen.fill(self.button_color,self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)
