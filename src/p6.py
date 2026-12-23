from v6a import *
from v6b import *
from v6c import *
from v6d import *
from v6e import *


class Video6(We, Wd, Wc, Wb, Wa, LayoutMixin, Lec):
    def construct(self):
        self.setup_lec()
        self.run_scenes("sc")
