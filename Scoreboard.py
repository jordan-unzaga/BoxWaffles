import pygame.font
from pygame.sprite import Group

from Waffle import Waffle


class Scoreboard:

    def __init__(self, box_waffles):
        self.box_waffles = box_waffles
        self.screen = box_waffles.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = box_waffles.settings
        self.stats = box_waffles.stats

        self.text_color = (255,255,255)
        self.font = self.settings.game_font
        self.prep_score()
        self.prep_highscore()
        self.prep_level()
        self.prep_waffles()


    def prep_score(self):
        rounded_score = round(self.stats.score, -1)
        score_str = f'Score: {rounded_score:,}'
        self.score_image = self.font.render(score_str,True, self.text_color)

        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = self.screen_rect.top + 20


    def prep_highscore(self):
        highscore = round(self.stats.highscore, -1)
        highscore_str = f'Highscore: {highscore:,}'
        self.highscore_image = self.font.render(highscore_str, True, self.text_color)
        self.highscore_rect = self.highscore_image.get_rect()
        self.highscore_rect.centerx = self.screen_rect.centerx
        self.highscore_rect.top = self.score_rect.top

    def prep_level(self):
        level_str = "Level: " + str(self.stats.level)
        self.level_image = self.font.render(level_str, True, self.text_color)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 10

    def prep_waffles(self):
        self.waffles = Group()
        for waffle_number in range(self.stats.waffles_left):
            waffle = Waffle(self.box_waffles)
            waffle.rect.x = 10 + waffle_number * waffle.rect.width
            waffle.rect.y = 10
            self.waffles.add(waffle)

    def check_highscore(self):
        if self.stats.score > self.stats.highscore:
            self.stats.highscore = self.stats.score
            self.prep_highscore()

    def show_score(self):
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.highscore_image, self.highscore_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.waffles.draw(self.screen)