from ml11v import *
from ml11va import A
from ml11vb import B
from ml11vc import C
from ml11vd import Dd
from ml11ve import E
from ml11vf import Ff


class ML11V(A, B, C, Dd, E, Ff, Base):
    def construct(self):
        self.setup_lec()
        self.view(0, -90)
        self.run_scenes("sc")
