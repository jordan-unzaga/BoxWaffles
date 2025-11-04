import sys
from time import sleep
import pygame
from Settings import Settings
from Waffle import Waffle
from Projectile import Projectile
from Box import Box
from GameStats import GameStats
from Button import Button
from Scoreboard import Scoreboard

class BoxWaffles:
    
    def __init__(self):
        pygame.init()

            # Last Minute Music and Sounds

        self.waffle_shot_sound = pygame.mixer.Sound("sounds/waffle_shot.wav")
        self.collision_sound = pygame.mixer.Sound("sounds/box_hit.wav")
        pygame.mixer.music.load("sounds/game_music.mp3")

        self.clock = pygame.time.Clock()

        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_size))
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height

        self.projectiles = pygame.sprite.Group()
        self.boxes = pygame.sprite.Group()

        self.Hcreate_shipment()

        self.stats = GameStats(self)
        self.scoreboard = Scoreboard(self)

        self.waffle = Waffle(self)

        pygame.display.set_caption("Box Waffles")

        pygame.display.set_icon(self.settings.game_icon)

        self.game_active = False

        self.play_button = Button(self, "Play")
        

    def run_game(self):
        while True:
            if not pygame.mixer.music.get_busy() and self.game_active == True:
                pygame.mixer.music.play()

            self.Hcheck_events()

            if self.game_active:
                self.waffle.update()
                self.Hupdate_projectiles()
                self.Hupdate_boxes()

            self.Hupdate_screen()
            self.clock.tick(60)


    def Hcheck_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                 mouse_pos = pygame.mouse.get_pos()
                 self.Hcheck_play_button(mouse_pos)
            elif event.type == pygame.KEYDOWN:
                self.key_down_events(event)
            elif event.type == pygame.KEYUP:
                self.key_up_events(event)

    def Hcheck_play_button(self, mouse_pos):
         button_clicked = self.play_button.rect.collidepoint(mouse_pos)
         if button_clicked and not self.game_active:
              self.settings.initialize_dynamic_settings()
              self.game_active = True
              pygame.mouse.set_visible(False)
              self.stats.reset_stats()
              self.scoreboard.prep_score()
              self.scoreboard.prep_level()
              self.scoreboard.prep_waffles()
              self.projectiles.empty()
              self.boxes.empty()
              self.Hcreate_shipment()
              self.waffle.center_waffle() 


    def Hupdate_screen(self):

        self.screen.fill(self.settings.background_color)
        for projectile in self.projectiles.sprites():
            projectile.draw_projectile()
        self.boxes.draw(self.screen)

        self.scoreboard.show_score()

        self.waffle.blitme()

        if not self.game_active:
             self.play_button.draw_button()

        pygame.display.flip()


    def key_down_events(self, event):
        if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
            self.waffle.moving_right = True
        elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
            self.waffle.moving_left = True
        elif event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self.fire_projectile()
            pygame.mixer.Sound.play(self.waffle_shot_sound)

    def key_up_events(self, event):
        if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    self.waffle.moving_right = False
        elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    self.waffle.moving_left = False

    def Hcreate_box(self, x_position, y_position):
         new_box = Box(self)
         new_box.x = x_position
         new_box.rect.x = x_position
         new_box.rect.y = y_position
         self.boxes.add(new_box)

    def Hcreate_shipment(self):
         box = Box(self)
         self.boxes.add(box)

         box_width, box_height = box.rect.size
         
         current_x, current_y = box_width, box_height
         while current_y < (self.settings.screen_height - 3 * box_height):
            while current_x < (self.settings.screen_width - 2 * box_width):
                self.Hcreate_box(current_x, current_y)
                current_x += 2 * box_width
            current_x = box_width
            current_y += 2 * box_height

    def Hcheck_shipment_edges(self):
         for box in self.boxes.sprites():
              if box.check_edges():
                   self.Hchange_shipment_direction()
                   break
              
    def Hchange_shipment_direction(self):
        for box in self.boxes.sprites():
             box.rect.y += self.settings.shipment_drop_speed
        self.settings.shipment_direction *= -1

    def Hwaffle_hit(self):
         if self.stats.waffles_left > 0:
            self.stats.waffles_left -= 1
            self.scoreboard.prep_waffles()

            self.projectiles.empty()
            self.boxes.empty()

            self.Hcreate_shipment()
            self.waffle.center_waffle()

            sleep(.5)
         else:
            self.game_active = False
            pygame.mouse.set_visible(True)

    def Hcheck_boxes_bottom(self):
         for box in self.boxes.sprites():
              if box.rect.bottom >= self.settings.screen_height:
                   self.Hwaffle_hit()
                   break

    def Hupdate_boxes(self):
         self.Hcheck_shipment_edges()
         self.Hcheck_boxes_bottom()
         if pygame.sprite.spritecollideany(self.waffle, self.boxes):
              self.Hwaffle_hit()
         self.boxes.update()

    def fire_projectile(self):
        if len(self.projectiles) < self.settings.projectile_limit:
            new_projectile = Projectile(self)
            self.projectiles.add(new_projectile)

    def Hupdate_projectiles(self):
        self.projectiles.update()
        for projectile in self.projectiles.copy():
            if projectile.rect.bottom <= 0:
                self.projectiles.remove(projectile)
        self.Hcheck_projectile_box_collisions()


    def Hcheck_projectile_box_collisions(self):
        collisions = pygame.sprite.groupcollide(self.projectiles, self.boxes, True, True)
        if not self.boxes:
             self.projectiles.empty()
             self.Hcreate_shipment()
             self.settings.increase_speed()
             self.stats.level += 1
             self.scoreboard.prep_level()
        if collisions:
             for boxes in collisions.values():
                  pygame.mixer.Sound.play(self.collision_sound)
                  self.stats.score += self.settings.box_points * len(boxes)
             self.scoreboard.prep_score()
             self.scoreboard.check_highscore()


