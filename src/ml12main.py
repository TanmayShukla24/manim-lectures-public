from ml12v import *
from ml12va import A
from ml12vb import B
from ml12vc import C
from ml12vd import Dd
from ml12ve import E


class ML12V(A, B, C, Dd, E, Base):
    def construct(self):
        self.setup_lec()
        self.view(0, -90)
        self.run_scenes("sc")
