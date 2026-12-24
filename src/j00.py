"""J00: course map for PHY552 (topics from the course handout, chapters from Jackson 3rd ed)."""
from jhelp_a import *


def topic(num, name, ch, col, y, fs=22):
    a = Text(num, font_size=fs, color=col).move_to(P2(-6.2, y))
    b = words(name, fs, WHITE).move_to(P2(0, y))
    b.align_to(P2(-5.6, 0), LEFT)
    c = words(ch, fs, col).move_to(P2(0, y))
    c.align_to(P2(6.6, 0), RIGHT)
    return VGroup(a, b, c)


class J00(PH):
    def sc00_title(self):
        self.title_card("J00", "Course map")

    def sc01_books(self):
        h = sec("PHY552", "What the course is about")
        c = (-4.2, 0.0)
        ch = q(c, 1, 0.3)
        arrs = radial(c, 0.5, 1.6, 10, EC)
        ring = VGroup(*[Circle(radius=r, color=GLD, stroke_width=3).move_to(P2(*c)) for r in (1.9, 2.4)])
        a1 = N("basic and some advanced concepts of electrodynamics", (2.6, 2.2), WHITE, 24, 7)
        a2 = N("electrostatics and magnetostatics again, with stronger mathematical tools", (2.6, 0.9), WHITE, 22, 7)
        a3 = N("then fields that change in time, and how E and B are linked", (2.6, -0.4), WHITE, 22, 7)
        b1 = N("handout books: Griffiths, Jackson, Feynman vol. 2", (2.6, -1.8), GLD, 22, 7)
        b2 = N("this series follows the order of ideas in Jackson, 3rd edition, SI units for now", (2.6, -3.0), GF, 22, 7)
        self.nar("This short video is a map of the course. The aim is to discuss the basic and some advanced ideas of electrodynamics, and what they say about natural phenomena. We revisit electrostatics and magnetostatics, and solve standard problems with stronger mathematical tools. Then we turn to fields that change with time and the links between E and B. The handout lists Griffiths, Jackson and Feynman among its books. These videos follow the order of ideas in Jackson, third edition. We start with SI units, as Jackson does in its early chapters.",
                 [FadeIn(h), FadeIn(ch), Create(arrs)],
                 FadeIn(a1),
                 FadeIn(a2),
                 [FadeIn(a3), Create(ring)],
                 FadeIn(b1),
                 FadeIn(b2),
                 still())

    def sc02_first(self):
        h = sec("Topics 1 to 4", "Laws, boundaries, Green functions, images")
        rows = VGroup(topic("1", "Basic laws: Maxwell's equations, potentials", "Intro, Ch. 6", EC, 2.1),
                      topic("2", "Boundary value problems: Dirichlet, Neumann", "Ch. 1", PHI, 0.8),
                      topic("3", "Formal solution with the Green function", "Ch. 1", PHI, -0.5),
                      topic("4", "Method of images, Green function from images", "Ch. 2", PHI, -1.8))
        t = N("videos J01 to J04", (0, -3.1), GLD, 24, 8)
        self.nar("The handout lists eighteen topics. The first is the basic laws, Maxwell's equations with the scalar and vector potentials. It draws on the Introduction and Chapter six. The second is boundary value problems, with Dirichlet and Neumann conditions, from Chapter one. The third is the formal solution of the Poisson equation with a Green function, also from Chapter one. The fourth is the method of images, and building Green functions from images, in Chapter two. These are the first four videos.",
                 [FadeIn(h)],
                 FadeIn(rows[0]),
                 ApplyMethod(rows[0].set_opacity, 0.7),
                 FadeIn(rows[1]),
                 FadeIn(rows[2]),
                 FadeIn(rows[3]),
                 [FadeIn(t), ApplyMethod(rows[0].set_opacity, 1)])

    def sc03_second(self):
        h = sec("Topics 5 to 9", "Laplace, multipoles, matter, magnetism")
        rows = VGroup(topic("5", "Laplace equation as a boundary value problem", "Ch. 2 and 3", PHI, 2.3),
                      topic("6", "Electric multipole expansion", "Ch. 4", GF, 1.2),
                      topic("7", "Electric polarization", "Ch. 4", GF, 0.1),
                      topic("8", "Boundary value problems in magnetostatics", "Ch. 5", BC, -1.0),
                      topic("9", "Multipole magnetic moments", "Ch. 5", BC, -2.1))
        t = N("J05 comes in two parts, then J06 to J09", (0, -3.2), GLD, 24, 10)
        self.nar("The fifth topic is the Laplace equation as a boundary value problem, with its applications, from Chapters two and three. It is long, so it has two videos. Sixth comes the electric multipole expansion, and seventh electric polarisation, both from Chapter four. Eighth are boundary value problems in magnetostatics, and ninth the magnetic multipole moments, both in Chapter five. These nine topics are what the series covers now.",
                 [FadeIn(h), FadeIn(rows[0])],
                 FadeIn(t),
                 [FadeIn(rows[1]), FadeIn(rows[2])],
                 [FadeIn(rows[3]), FadeIn(rows[4])],
                 Create(box(rows, GLD)))

    def sc04_later(self):
        h = sec("Topics 10 to 18", "Later in the course")
        data = [("10", "Generalised Ampere's law in material media", "Ch. 5, 6"),
                ("11", "Energy and momentum: Poynting theorem", "Ch. 6"),
                ("12", "Waves in vacuum and dielectric media", "Ch. 7"),
                ("13", "Polarization", "Ch. 7"),
                ("14", "Stokes parameters, Fresnel equations", "Ch. 7"),
                ("15", "Waves in conducting media", "Ch. 7, 8"),
                ("16", "Multipole radiation and antennas", "Ch. 9"),
                ("17", "Long wavelength scattering", "Ch. 10"),
                ("18", "Waveguides and resonant cavities", "Ch. 8")]
        rows = VGroup(*[topic(n, a, c, GREY_B, 2.45 - 0.66 * i, 21) for i, (n, a, c) in enumerate(data)])
        self.nar("The remaining topics come later. Tenth is Ampere's law in material media, and eleventh energy and momentum conservation through the Poynting theorem. Then come waves in vacuum and dielectrics, polarisation, and the Stokes parameters with the Fresnel equations. Fifteenth are waves in conductors. Sixteenth is radiation by electric dipoles and quadrupoles, magnetic dipoles and antennas. Seventeenth is long wavelength scattering, and last an introduction to waveguides and cavities. The handout notes that the order in class may differ from this list.",
                 [FadeIn(h), FadeIn(rows[0]), FadeIn(rows[1])],
                 LaggedStart(*[FadeIn(r) for r in rows[2:5]], lag_ratio=0.4),
                 FadeIn(rows[5]),
                 FadeIn(rows[6]),
                 [FadeIn(rows[7]), FadeIn(rows[8])],
                 still(),
                 still())

    def sc05_thread(self):
        h = sec("Map", "How the first nine fit together")
        nodes = {"Maxwell": (-4.6, 2.0, EC), "electrostatics": (-4.6, 0.3, PHI), "boundary problems": (0.0, 0.3, PHI),
                 "Green function": (4.6, 0.3, GF), "images, Laplace": (4.6, -1.5, GF), "multipoles, matter": (0.0, -1.5, GLD),
                 "magnetostatics": (-4.6, -1.5, BC)}
        P = {k: pill(k, c, 3.6, 0.85, 22).move_to(P2(x, y)) for k, (x, y, c) in nodes.items()}
        def link(a, b):
            d = P[b].get_center() - P[a].get_center()
            if abs(d[1]) > 0.5:
                return arr(P[a].get_bottom(), P[b].get_top(), GREY_B, 3, 0.16)
            return arr(P[a].get_right(), P[b].get_left(), GREY_B, 3, 0.16) if d[0] > 0 else arr(P[a].get_left(), P[b].get_right(), GREY_B, 3, 0.16)
        t = N("next: the basic laws", (0, -3.1), GLD, 26, 8)
        mag = CurvedArrow(P["Maxwell"].get_left() + LEFT * 0.05, P["magnetostatics"].get_left() + LEFT * 0.05, angle=0.9, color=GREY_B, tip_length=0.16)
        self.nar("Here is the thread through the first nine topics. Maxwell's equations are the starting point. With static charges they reduce to electrostatics. There the main question is the boundary value problem. Green functions solve it formally, and images and separation of variables solve it in practice. Far from the charges we use multipoles, and these lead into the fields of matter. With steady currents the same equations give magnetostatics.",
                 [FadeIn(h)],
                 FadeIn(P["Maxwell"]),
                 [FadeIn(P["electrostatics"]), Create(link("Maxwell", "electrostatics"))],
                 [FadeIn(P["boundary problems"]), Create(link("electrostatics", "boundary problems"))],
                 [FadeIn(P["Green function"]), Create(link("boundary problems", "Green function")), FadeIn(P["images, Laplace"]), Create(link("Green function", "images, Laplace"))],
                 [FadeIn(P["multipoles, matter"]), Create(link("images, Laplace", "multipoles, matter"))],
                 [FadeIn(P["magnetostatics"]), Create(mag), FadeIn(t)])

    def sc06_prepare(self):
        h = sec("Before you start", "What helps, and how to watch")
        ps = VGroup(pill("vector calculus: divergence, curl, the integral theorems", EC, 9.8, 0.8, 22),
                    pill("electricity and magnetism at the PHY113 level", PHI, 9.8, 0.8, 22),
                    pill("section numbers on screen match Jackson, 3rd edition", GF, 9.8, 0.8, 22),
                    pill("equation numbers in brackets are Jackson's too", GLD, 9.8, 0.8, 22),
                    pill("pause at each derivation and try the next line yourself", PUR, 9.8, 0.8, 22)).arrange(DOWN, buff=0.35).move_to(P2(0, -0.3))
        ps = with_icons(ps, ["swap", "charge", "eqs", "one", "wave"])
        self.nar("A few things will help. You should be comfortable with divergence, curl, and the theorems of Gauss and Stokes. The handout asks you to revise electricity and magnetism at the level of PHY113. Each scene title carries a Jackson section number, so you can read the same pages alongside. Equation numbers in brackets are also from the book. Where a derivation appears, try to guess the next line before it is shown. The videos are meant to sit beside the lectures and the book, not to replace them.",
                 FadeIn(h),
                 FadeIn(ps[0]),
                 FadeIn(ps[1]),
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 FadeIn(ps[4]),
                 still())

    def sc99_end(self):
        self.end_card("J01", "Maxwell's equations, scalar and vector potentials")
