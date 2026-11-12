class Settings:
    def __init__(self):
        self.width = 640
        self.height = 640
        self.background_color = (0, 0, 0)
        
        self.time = 'day'
        self.layers = ['sky', 'volcano', 'far_jungle', 'mid_jungle', 'ground', 'foreground']
        self.speeds = [0, .2, .4, .6, 1, 1.4]