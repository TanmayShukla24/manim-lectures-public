from v2a import *
from v2b import *
from v2c import *
from v2d import *
from v2e import *


class Video2(We, Wd, Wc, Wb, Wa, LayoutMixin, Lec):
    def construct(self):
        self.setup_lec()
        self.run_scenes("sc")
