from v4a import *
from v4b import *
from v4c import *
from v4d import *
from v4e import *


class Video4(We, Wd, Wc, Wb, Wa, LayoutMixin, Lec):
    def construct(self):
        self.setup_lec()
        self.run_scenes("sc")
