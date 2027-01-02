from ml00v import *
from ml00va import A
from ml00vb import B
from ml00vc import C
from ml00vd import Dd


class ML00V(A, B, C, Dd, Base):
    def construct(self):
        self.setup_lec()
        self.view(0, -90)
        self.run_scenes("sc")
