from v1a import *
from v1b import *
from v1c import *
from v1d import *
from v1e import *


class Video1(Ve, Vd, Vc, Vb, Va, LayoutMixin, Lec):
    def construct(self):
        self.setup_lec()
        self.run_scenes("sc")
