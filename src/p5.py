from v5a import *
from v5b import *
from v5c import *
from v5d import *
from v5e import *


class Video5(We, Wd, Wc, Wb, Wa, LayoutMixin, Lec):
    def construct(self):
        self.setup_lec()
        self.run_scenes("sc")
