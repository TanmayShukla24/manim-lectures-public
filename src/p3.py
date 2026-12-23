from v3a import *
from v3b import *
from v3c import *
from v3d import *
from v3e import *


class Video3(We, Wd, Wc, Wb, Wa, LayoutMixin, Lec):
    def construct(self):
        self.setup_lec()
        self.run_scenes("sc")
