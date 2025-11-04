class GameStats:

    def __init__(self,box_waffles):
        self.settings = box_waffles.settings
        self.reset_stats()
        self.highscore = 0

    def reset_stats(self):
        self.waffles_left = self.settings.waffle_limit
        self.score = 0
        self.level = 1
