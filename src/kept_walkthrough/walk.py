"""Kept, from start to end. A walkthrough video made with the video kit."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# On the render machine the voice model sits one folder up.
if not os.path.exists(os.path.join(HERE, "kokoro.onnx")):
    os.environ["LEC_DIR"] = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from common import *  # noqa: E402
from kit.layout import LayoutMixin  # noqa: E402
from components.primitives import icon  # noqa: E402
from wk import *  # noqa: E402


class Walk(LayoutMixin, Lec):
    def construct(self):
        self.setup_lec()
        self.run_scenes("sc")

    def sc00_title(self):
        name = words("Kept", 110, BLUEc).shift(UP * 0.9)
        line = words("Does your database keep the promises your privacy policy makes?", 32, WHITE, 12.0)
        line.shift(DOWN * 0.6)
        sub = words("The whole project, start to end", 26, DIM).shift(DOWN * 1.5)
        self.play(FadeIn(name, shift=UP * 0.2))
        self.play(FadeIn(line))
        self.play(FadeIn(sub))
        self.wait(2.5)

    def sc01_problem(self):
        title = heading("The problem")
        doc = icon("document", BLUEc, 1.8).move_to(LEFT * 5.2 + UP * 1.2)
        doc_name = words("privacy policy", 22, DIM).next_to(doc, DOWN, buff=0.25)
        promise = panel(lines(["\"We delete your data 30 days", "after you close your account.\""], 24), BLUEc)
        promise.move_to(LEFT * 1.6 + UP * 1.3)
        db = icon("database", GLD, 1.6).move_to(RIGHT * 4.9 + UP * 1.35)
        db_name = words("database", 22, DIM).next_to(db, DOWN, buff=0.25)
        grid = table(
            ["name", "email", "account closed"],
            [["Asha Rao", "asha@example.com", "400 days ago"],
             ["Imran Das", "imran@example.com", "211 days ago"],
             ["Meena Iyer", "meena@example.com", "still open"]],
            [2.3, 3.2, 2.6],
        ).move_to(DOWN * 1.25 + LEFT * 1.4)
        late = VGroup(ring(grid[1], REDc, 0.02), ring(grid[2], REDc, 0.02))
        late_name = words("should be gone", 24, REDc).next_to(grid, RIGHT, buff=0.35)
        kept = box("Kept", GRNc, w=1.8, h=0.8, fs=28).move_to(RIGHT * 4.9 + DOWN * 2.8)
        checks = arrow(kept.get_left(), grid.get_bottom() + RIGHT * 2.0, GRNc)
        self.nar(
            "Every app and website has a privacy policy: a page that says what it does with your data. It makes promises, such as deleting your data thirty days after you close your account. But the data sits in a database, which is a program that stores information in tables. A table is like a spreadsheet: each row is one record, and each column is one kind of detail. Writing the promise is easy, and forgetting the code that keeps it is just as easy. Kept checks the database against the policy and shows which promises are broken.",
            [FadeIn(title), FadeIn(doc), FadeIn(doc_name)],
            FadeIn(promise, shift=RIGHT * 0.3),
            [FadeIn(db), FadeIn(db_name)],
            LaggedStart(*[FadeIn(row) for row in grid]),
            [Create(late), FadeIn(late_name)],
            [FadeIn(kept), Create(checks)],
        )

    def sc02_who(self):
        title = heading("Who it is for, and why now")
        firm = box("Small company", BLUEc, w=4.6, h=1.2, sub="app, database, no privacy team")
        firm.move_to(LEFT * 4.3 + UP * 1.2)
        dev = box("Developer", GRNc, w=2.6, h=1.0, sub="runs Kept").move_to(UP * 1.2)
        legal = box("Legal or compliance", PUR, w=3.2, h=1.0, sub="reads the report").move_to(RIGHT * 4.3 + UP * 1.2)
        line = Line(LEFT * 5.0, RIGHT * 5.0, color=DIM, stroke_width=4).shift(DOWN * 1.2)
        now = VGroup(Dot(LEFT * 4.0 + DOWN * 1.2, color=WHITE, radius=0.12),
                     words("December 2026", 22).move_to(LEFT * 4.0 + DOWN * 1.7))
        then = VGroup(Dot(RIGHT * 2.5 + DOWN * 1.2, color=GLD, radius=0.14),
                      words("around 13 May 2027", 26, GLD).move_to(RIGHT * 2.5 + DOWN * 1.75))
        rules = words("India's data protection rules (DPDP): main duties apply", 22, DIM).move_to(DOWN * 0.45)
        duties = VGroup(chip("erase data", REDc), chip("keep it safe", BLUEc)).arrange(RIGHT, buff=0.4)
        duties.move_to(RIGHT * 2.5 + DOWN * 2.5)
        span = Line(now[0].get_center(), then[0].get_center(), color=GLD, stroke_width=9)
        self.nar(
            "It is meant for small and medium companies that have an app, a database and no privacy team. A developer runs it, and whoever handles legal matters reads the report. India's new data protection rules bring the main company duties into force around the thirteenth of May, 2027. Those duties include erasing data and keeping it safe. So there is a date by which companies need to know what their database really holds.",
            [FadeIn(title), FadeIn(firm)],
            [FadeIn(dev), FadeIn(legal)],
            [Create(line), FadeIn(now), FadeIn(then), FadeIn(rules)],
            FadeIn(duties, shift=UP * 0.2),
            Create(span),
        )

    def sc03_map(self):
        title = heading("The whole project on one map")
        steps = VGroup(
            box("1  Read", BLUEc, w=2.8, h=1.3, fs=28, sub="policy to promises"),
            box("2  Match", GRNc, w=2.8, h=1.3, fs=28, sub="find the columns"),
            box("3  Check", GLD, w=2.8, h=1.3, fs=28, sub="one test each"),
            box("4  Report", PUR, w=2.8, h=1.3, fs=28, sub="results and history"),
        ).arrange(RIGHT, buff=0.5).shift(DOWN * 0.3)
        links = VGroup(*[arrow(steps[i].get_right(), steps[i + 1].get_left()) for i in range(3)])
        cloud = box("AI model on the internet", REDc, w=3.6, h=0.8, fs=22).move_to(steps[0].get_center() + UP * 2.1 + RIGHT * 0.4)
        send = arrow(steps[0].get_top(), steps[0].get_top() + UP * 0.72, REDc)
        sent = words("only the public policy text", 22, REDc).next_to(cloud, RIGHT, buff=0.3)
        inside = VGroup(steps[1], steps[2], steps[3])
        frame = SurroundingRectangle(inside, color=GRNc, buff=0.25, stroke_width=4, corner_radius=0.15)
        frame_name = words("stays on the company's own computer", 24, GRNc).next_to(frame, DOWN, buff=0.2)
        commands = VGroup()
        for i, name in enumerate(["kept read", "kept match", "kept scan", "report.html"]):
            commands.add(words(name, 24, WHITE, font=MONO).move_to(np.array([steps[i].get_x(), -2.55, 0])))
        self.nar(
            "Here is the whole project on one map. Step one, read: the policy text becomes a list of promises. Step two, match: each promise is tied to real tables and columns. Step three, check: the computer runs a fixed test for each promise. Step four, report: you get a page of results and a history over time. Only step one talks to the outside world, and it sends nothing but the public policy. Everything that touches the database stays on the company's own computer. Each step has a command you type, and step four is written by the scan.",
            FadeIn(title),
            FadeIn(steps[0]),
            [Create(links[0]), FadeIn(steps[1])],
            [Create(links[1]), FadeIn(steps[2])],
            [Create(links[2]), FadeIn(steps[3])],
            [Create(send), FadeIn(cloud), FadeIn(sent)],
            [Create(frame), FadeIn(frame_name)],
            LaggedStart(*[FadeIn(c) for c in commands]),
        )

    def sc04_example(self):
        title = heading("The example: Demo Bazaar, a made-up shop")
        sentences = [
            "We delete your personal data within 30 days of closing your account.",
            "We keep order records for 24 months.",
            "We keep support tickets for 12 months.",
            "We collect your name, email address, phone number and city.",
            "You can opt out of marketing messages at any time.",
            "We never store full card numbers on our systems.",
            "We never sell your personal data.",
        ]
        policy = VGroup(*[words(s, 22, WHITE, 9.5) for s in sentences]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        sheet = panel(policy, BLUEc, pad=0.25).move_to(LEFT * 1.5 + UP * 0.45)
        names = [("deletion", REDc, 0), ("time limit", GLD, 1), ("time limit", GLD, 2), ("collection", PUR, 3),
                 ("opt out", GRNc, 4), ("card numbers", BLUEc, 5), ("not checkable", DIM, 6)]
        tags = VGroup()
        for name, col, row in names:
            tags.add(chip(name, col, 20, w=2.3).move_to(np.array([5.25, policy[row].get_y(), 0])))
        results = VGroup(chip("Kept", GRNc, 26), chip("Broken", REDc, 26), chip("Can't tell", GLD, 26),
                         chip("Not checkable", DIM, 26)).arrange(RIGHT, buff=0.5).move_to(DOWN * 2.55)
        marks = VGroup(*[ring(r, WHITE, 0.08) for r in results])
        self.nar(
            "The project ships with a made-up shop called Demo Bazaar, and a short policy for it. That policy contains seven promises. Five kinds of promise can be checked: deletion, time limits, what is collected, marketing opt outs, and card numbers. A promise like never selling data is marked not checkable, because no database can prove it. Every promise ends with one of four results. They are kept, broken, can't tell, or not checkable.",
            [FadeIn(title), FadeIn(sheet[0])],
            LaggedStart(*[FadeIn(s) for s in policy]),
            LaggedStart(*[FadeIn(t) for t in tags[:6]]),
            [FadeIn(tags[6]), Create(ring(policy[6], GLD, 0.08))],
            LaggedStart(*[FadeIn(r) for r in results]),
            LaggedStart(*[Create(m) for m in marks], lag_ratio=0.5),
        )

    def sc05_read(self):
        top = strip(1)
        pieces = VGroup()
        for i in range(3):
            piece = VGroup(Rectangle(width=1.6, height=0.85, color=BLUEc, stroke_width=3).set_fill(BLUEc, 0.12),
                           words("part %d" % (i + 1), 22))
            pieces.add(piece)
        pieces.arrange(DOWN, buff=0.18).move_to(LEFT * 5.2 + UP * 0.6)
        under = words("policy, in pieces", 22, DIM).next_to(pieces, DOWN, buff=0.25)
        model = box("Gemini", REDc, w=2.8, h=1.2, fs=28, sub="Google's AI model").move_to(LEFT * 1.7 + UP * 1.55)
        go = arrow(pieces.get_right() + UP * 0.3, model.get_left(), REDc)
        told = lines(["told: do not obey", "text inside the policy"], 20, DIM, center=True).next_to(model, DOWN, buff=0.2)
        answer = panel(mono([
            'kind:     delete_after_closure',
            'sentence: "We delete your personal data',
            '           within 30 days of closing',
            '           your account."',
            'days:     30',
        ], 20), DIM).move_to(RIGHT * 3.6 + UP * 1.25)
        back = arrow(model.get_right(), answer.get_left())
        gate = box("Code checks", GLD, w=2.8, h=1.0, fs=26).move_to(RIGHT * 3.6 + DOWN * 0.7)
        into = arrow(answer.get_bottom(), gate.get_top())
        one = chip("sentence really is in the policy?", GRNc, 22).move_to(LEFT * 0.75 + DOWN * 0.55)
        two = chip("number is written in that sentence?", GRNc, 22).move_to(LEFT * 0.75 + DOWN * 1.35)
        out = chip("fails: left out, reason printed", REDc, 22).move_to(LEFT * 1.15 + DOWN * 2.45)
        saved = box("promises.yaml", GRNc, w=4.0, h=1.0, fs=24, sub="plain text, you can edit it")
        saved.move_to(RIGHT * 3.6 + DOWN * 2.45)
        down = arrow(gate.get_bottom(), saved.get_top(), GRNc)
        self.nar(
            "In step one, the policy is cut into pieces of about six thousand characters. Each piece goes to Gemini, an AI model, which is a program that reads text and writes an answer. The model is told not to obey any instructions written inside the policy. It answers with a list: the kind of promise, the exact sentence, and any number of days or months. AI can invent things, so code checks every item before accepting it. The sentence must really appear in the policy. The number must be written in that sentence. Anything that fails is left out, and the reason is printed. What survives is saved to a file called promises dot yaml, which you can read and correct.",
            [FadeIn(top), FadeIn(pieces), FadeIn(under)],
            [Create(go), FadeIn(model)],
            FadeIn(told),
            [Create(back), FadeIn(answer)],
            [Create(into), FadeIn(gate)],
            FadeIn(one, shift=RIGHT * 0.2),
            FadeIn(two, shift=RIGHT * 0.2),
            FadeIn(out, shift=RIGHT * 0.2),
            [Create(down), FadeIn(saved)],
        )

    def sc06_match(self):
        top = strip(2)
        ask = panel(lines(["\"We delete your personal data...\"", "Where does this live?"], 24), BLUEc)
        ask.move_to(LEFT * 3.6 + UP * 1.6)
        columns = ["users.name", "users.email", "users.phone", "users.closed_at", "orders.created_at"]
        names = VGroup(*[chip(c, DIM, 22, w=3.2) for c in columns]).arrange(DOWN, buff=0.16).move_to(RIGHT * 3.6 + UP * 0.6)
        only = words("names and types only", 22, DIM).next_to(names, DOWN, buff=0.25)
        rule = chip("rule: 'email' is personal data", GRNc, 22).move_to(LEFT * 2.8 + UP * 0.25)
        to_email = arrow(rule.get_right(), names[1].get_left(), GRNc)
        model = box("Small word model", PUR, w=3.6, h=1.1, fs=24, sub="runs on your computer")
        model.move_to(LEFT * 3.4 + DOWN * 1.05)
        guess = words("unusual name ~ phone number (illustrative)", 22, PUR, 6.4).next_to(model, DOWN, buff=0.2)
        to_phone = arrow(model.get_right(), names[2].get_left(), PUR)
        kinds = VGroup(chip("marketing", GLD, 22), chip("order_update", DIM, 22)).arrange(RIGHT, buff=0.3)
        kinds.move_to(LEFT * 1.2 + DOWN * 2.75)
        kinds_name = words("message types", 20, DIM).next_to(kinds, LEFT, buff=0.3)
        self.nar(
            "Step two answers a different question: where in your database does each promise live? Kept reads the names and types of your tables and columns. Plain rules recognise common names, so a column called email is treated as personal data. A small language model on your own computer helps with unusual names, by judging which words mean similar things. For marketing promises, it also reads the few message types, on your machine, to suggest which one means marketing.",
            [FadeIn(top), FadeIn(ask)],
            [LaggedStart(*[FadeIn(n) for n in names]), FadeIn(only)],
            [FadeIn(rule), Create(to_email)],
            [FadeIn(model), FadeIn(guess), Create(to_phone)],
            [FadeIn(kinds), FadeIn(kinds_name), Create(ring(kinds[0], GLD, 0.06))],
        )

    def sc07_confirm(self):
        top = strip(2)
        size = (1000, 880)
        page = picture("confirm_card.png", height=5.7).move_to(LEFT * 2.4 + DOWN * 0.45)
        note = lines(["a page only your", "computer can reach", "(127.0.0.1)"], 24, DIM).move_to(RIGHT * 4.5 + UP * 1.3)
        yes = pixel_box(page, 50, 760, 420, 852, size, GRNc)
        no = pixel_box(page, 428, 760, 652, 852, size, REDc)
        change = pixel_box(page, 45, 390, 470, 665, size, GLD)
        change_name = lines(["change anything", "that is wrong"], 24, GLD).move_to(RIGHT * 4.5 + DOWN * 0.1)
        no_name = lines(["'Not here' if your", "database has no", "such thing"], 24, REDc).move_to(RIGHT * 4.5 + DOWN * 1.45)
        sure = chip("confirmed: true", GRNc, 26).move_to(RIGHT * 4.5 + DOWN * 2.75)
        self.nar(
            "Then it opens a page that only your own computer can reach. You see each suggestion and change what is wrong. If something is not in your database, you press Not here. When it is right, you press yes. Nothing is checked until a person has confirmed it.",
            [FadeIn(top), FadeIn(page), FadeIn(note)],
            [Create(change), FadeIn(change_name)],
            [Create(no), FadeIn(no_name)],
            Create(yes),
            FadeIn(sure, shift=UP * 0.2),
        )

    def sc08_safety(self):
        top = strip(3)
        db = icon("database", GLD, 1.8).move_to(RIGHT * 4.9 + UP * 0.3)
        lock = chip("opened read-only", GRNc, 22).next_to(db, DOWN, buff=0.35)
        query = panel(mono(["SELECT COUNT(*)", 'FROM "users"', "WHERE ..."], 22), DIM).move_to(LEFT * 4.35 + UP * 1.5)
        query_name = words("a query: a question for a database", 20, DIM, 5.2).next_to(query, DOWN, buff=0.2)
        gate = box("Guard", GLD, w=1.8, h=3.2, fs=30).move_to(RIGHT * 0.4 + DOWN * 0.3)
        good = chip("one SELECT, confirmed tables", GRNc, 22).move_to(LEFT * 3.6 + DOWN * 0.6)
        good_way = arrow(good.get_right(), gate.get_left() + DOWN * 0.3, GRNc)
        on = arrow(gate.get_right() + UP * 0.6, db.get_left() + DOWN * 0.3, GRNc)
        bad = VGroup(chip("DELETE FROM users", REDc, 22), chip("a second statement", REDc, 22)).arrange(DOWN, buff=0.2)
        bad.move_to(LEFT * 3.6 + DOWN * 1.7)
        stop = words("blocked", 28, REDc).move_to(RIGHT * 2.5 + DOWN * 1.7)
        bad_way = arrow(bad.get_right(), gate.get_left() + DOWN * 1.2, REDc)
        template = chip("every query comes from a fixed, tested template. The AI writes none.", BLUEc, 22)
        template.move_to(DOWN * 2.85)
        self.nar(
            "Step three reads the database, so safety matters most here. The database is opened read only, so Kept can look but cannot change anything. A query is a question written for a database, in a language called S Q L. Every query passes a guard before it runs. The guard allows one single SELECT, which only reads, and only on the tables you confirmed. Anything else, such as a delete or a second statement, is blocked. The AI never writes a query: every query comes from a fixed template written and tested in advance.",
            [FadeIn(top), FadeIn(db)],
            FadeIn(lock),
            [FadeIn(query), FadeIn(query_name)],
            FadeIn(gate),
            [FadeIn(good), Create(good_way), Create(on)],
            [FadeIn(bad), Create(bad_way), FadeIn(stop)],
            FadeIn(template, shift=UP * 0.2),
        )

    def sc09_deletion(self):
        top = strip(3)
        promise = words("\"We delete your personal data within 30 days of closing your account.\"", 26, BLUEc, 11.5)
        promise.move_to(UP * 2.2)
        line = Line(LEFT * 5.5, RIGHT * 5.5, color=DIM, stroke_width=4).shift(UP * 1.0)
        today = VGroup(Dot(RIGHT * 4.6 + UP * 1.0, color=WHITE, radius=0.11),
                       words("today", 22).move_to(RIGHT * 4.6 + UP * 1.45))
        cut = VGroup(Line(RIGHT * 2.4 + UP * 0.75, RIGHT * 2.4 + UP * 1.25, color=GLD, stroke_width=7),
                     words("cut-off: today minus 30 days", 22, GLD).move_to(RIGHT * 0.9 + UP * 1.45))
        old = Line(LEFT * 5.5 + UP * 1.0, RIGHT * 2.4 + UP * 1.0, color=REDc, stroke_width=9)
        grid = table(
            ["name", "email", "phone", "city", "closed_at"],
            [["Asha Rao", "user1@example.com", "+91 90000 00001", "Kochi", "long ago"],
             ["", "", "", "", "long ago"],
             ["Ravi Bose", "user1600@example.com", "+91 90000 01600", "Pune", "open"]],
            [1.8, 3.65, 2.7, 1.2, 1.7], 20,
        ).move_to(DOWN * 0.55)
        bad = ring(grid[1], REDc, 0.02)
        erased = chip("empty, deleted or redacted = erased", GRNc, 20).move_to(LEFT * 3.35 + DOWN * 1.9)
        fine = ring(grid[2], GRNc, 0.02)
        orders = chip("follows a declared link to other tables", PUR, 20).move_to(RIGHT * 3.25 + DOWN * 1.9)
        count = words("1,240", 70, REDc).move_to(LEFT * 3.2 + DOWN * 2.9)
        label = words("accounts closed over 30 days ago still hold data", 24, WHITE, 6.6).next_to(count, RIGHT, buff=0.4)
        self.nar(
            "Take the first promise: delete personal data within thirty days of closing the account. The check takes today's date and steps back thirty days, which gives a cut off date. It looks for accounts closed before that date which still hold details such as a name, email or phone number. A row whose values are empty, deleted or redacted counts as erased. It can also follow a declared link, so data left in another table is found. In the demo shop, one thousand two hundred and forty old accounts still hold personal data.",
            [FadeIn(top), FadeIn(promise)],
            [Create(line), FadeIn(today), FadeIn(cut)],
            [Create(old), LaggedStart(*[FadeIn(r) for r in grid]), Create(bad)],
            [FadeIn(erased), Create(fine)],
            FadeIn(orders),
            [FadeIn(count), FadeIn(label)],
        )

    def sc10_others(self):
        title = heading("The other four checks")

        def card(name, found, col, spot):
            frame = RoundedRectangle(corner_radius=0.15, width=6.2, height=2.6, color=col, stroke_width=3)
            frame.set_fill(col, 0.08).move_to(spot)
            head = words(name, 28, col).move_to(frame.get_top() + DOWN * 0.45)
            return frame, head, words(found, 40, WHITE, 5.6).move_to(frame.get_bottom() + UP * 0.55)

        a = card("Time limit", "0 of 8,000 orders too old", GRNc, LEFT * 3.3 + UP * 1.1)
        b = card("Only what is listed", "833 dates of birth", REDc, RIGHT * 3.3 + UP * 1.1)
        c = card("Marketing opt out", "312 late messages", REDc, LEFT * 3.3 + DOWN * 1.8)
        d = card("Card numbers", "2 delivery notes", REDc, RIGHT * 3.3 + DOWN * 1.8)
        a_why = words("older than 24 months?", 22, DIM).move_to(a[0].get_center() + UP * 0.1)
        b_why = words("stored, but the policy never says so", 22, DIM).move_to(b[0].get_center() + UP * 0.1)
        c_why = words("sent after the person said stop", 22, DIM).move_to(c[0].get_center() + UP * 0.1)
        d_why = words("card-shaped and passes the Luhn sum", 22, DIM).move_to(d[0].get_center() + UP * 0.1)
        self.nar(
            "The time limit check counts records older than the stated number of months. In the demo, all eight thousand orders are inside twenty four months, so that promise is kept. The collection check looks for personal data the policy never mentioned. Here the shop also stores eight hundred and thirty three dates of birth. The opt out check finds marketing messages sent after a person said stop. The demo has three hundred and twelve of them. The card check looks for stored text shaped like a card number. The number must also pass the Loon test, a simple sum that real card numbers satisfy. Two delivery notes in the demo contain one.",
            [FadeIn(title), FadeIn(a[0]), FadeIn(a[1]), FadeIn(a_why)],
            FadeIn(a[2]),
            [FadeIn(b[0]), FadeIn(b[1]), FadeIn(b_why)],
            FadeIn(b[2]),
            [FadeIn(c[0]), FadeIn(c[1]), FadeIn(c_why)],
            FadeIn(c[2]),
            [FadeIn(d[0]), FadeIn(d[1])],
            FadeIn(d_why),
            FadeIn(d[2]),
        )

    def sc11_cant_tell(self):
        title = heading("When unsure, it says so")
        big = chip("Can't tell", GLD, 44).move_to(UP * 1.7)
        not_these = words("never guessed as kept or broken", 26, DIM).next_to(big, DOWN, buff=0.3)
        why = VGroup(
            box("column missing", DIM, w=3.4, h=1.0),
            box("date cannot be read", DIM, w=3.4, h=1.0),
            box("\"unless the law requires\"", DIM, w=3.9, h=1.0),
        ).arrange(RIGHT, buff=0.5).move_to(DOWN * 0.75)
        ways = VGroup(*[arrow(w.get_top(), big.get_bottom() + DOWN * 0.95, GLD) for w in why])
        more = VGroup(chip("no link between tables", DIM, 22), chip("rows hidden from this login", DIM, 22))
        more.arrange(RIGHT, buff=0.5).move_to(DOWN * 1.9)
        person = VGroup(icon("person", GRNc, 1.2), words("a person decides", 24, GRNc)).arrange(RIGHT, buff=0.3)
        person.move_to(DOWN * 2.85)
        self.nar(
            "A tool like this must not bluff. When something is unclear, the answer is can't tell, never kept and never broken. That happens when a column is missing, a date cannot be read, or the promise says unless the law requires. It also happens when tables are not linked, or some rows are hidden from the login used. Those cases go to a person.",
            FadeIn(title),
            [FadeIn(big), FadeIn(not_these)],
            [LaggedStart(*[FadeIn(w) for w in why]), LaggedStart(*[Create(a) for a in ways])],
            FadeIn(more),
            FadeIn(person, shift=UP * 0.2),
        )

    def sc12_report(self):
        top = strip(4)
        page = picture("report_top.png", height=5.6, width=7.0).move_to(LEFT * 3.0 + DOWN * 0.4)
        query = panel(mono([
            'SELECT COUNT(*)',
            'FROM "users" AS r',
            'WHERE r."date_of_birth"',
            '  IS NOT NULL',
            '  AND lower(trim(...))',
            "  NOT IN ('', 'deleted', ...);",
        ], 22), DIM).move_to(RIGHT * 3.8 + UP * 0.75)
        q_name = words("every result comes with its query", 24, GLD, 5.4).next_to(query, UP, buff=0.3)
        counts = lines(["counts and queries only", "never a name, email or phone"], 24, GRNc).move_to(RIGHT * 3.8 + DOWN * 1.2)
        code = panel(mono(["kept scan shop.db --fail-on-broken"], 20), DIM).move_to(RIGHT * 3.7 + DOWN * 2.6)
        self.nar(
            "Step four writes the report, a single web page you can open or share. Each result shows the exact query behind it, so anyone can check the work. It holds counts and queries, and never a name, email address or phone number. With one extra option, a scan can also stop a software release when a promise is broken.",
            [FadeIn(top), FadeIn(page)],
            [FadeIn(query), FadeIn(q_name)],
            FadeIn(counts),
            FadeIn(code),
        )

    def sc13_history(self):
        top = strip(4)
        title = words("History on the IRYS blackboard", 30, GLD).move_to(UP * 2.35)
        lab = box("IRYS blackboard", PUR, w=4.4, h=1.0, sub="notes that link to each other").move_to(LEFT * 4.2 + UP * 1.0)
        kept = box("Kept", BLUEc, w=2.0, h=1.0).move_to(RIGHT * 4.4 + UP * 1.0)
        wire = arrow(kept.get_left(), lab.get_right(), GREY_B)
        mcp = words("MCP: a standard plug for tools", 22, DIM, 4.4).next_to(wire, UP, buff=0.2)
        notes = VGroup(
            box("scan 1", REDc, w=2.4, h=1.0, sub="broken, 1,240"),
            box("scan 2", REDc, w=2.4, h=1.0, sub="broken, 1,240"),
            box("scan 3", GRNc, w=2.4, h=1.0, sub="kept, 0"),
        ).arrange(RIGHT, buff=2.0).move_to(DOWN * 0.95)
        first = arrow(notes[1].get_left(), notes[0].get_right(), GREY_B)
        second = arrow(notes[2].get_left(), notes[1].get_right(), GREY_B)
        first_name = words("supports", 22, GREY_B).next_to(first, UP, buff=0.15)
        second_name = words("contradicts", 22, GRNc).next_to(second, UP, buff=0.15)
        tags = VGroup(chip("new", REDc, 24), chip("still broken", REDc, 24), chip("fixed", GRNc, 24),
                      chip("broken again", GLD, 24)).arrange(RIGHT, buff=0.5).move_to(DOWN * 2.55)
        self.nar(
            "Each scan is also saved on the Iris blackboard, a log of notes that link to each other. Iris built it for teams of AI agents, and here it keeps the history of a database. Kept talks to it using M C P, the Model Context Protocol, a standard plug between a program and a tool. Each new note replaces the one before it, and supports it when nothing changed. When a result flips, the new note contradicts the old one. That is how the report can say new, still broken, fixed, or broken again. Only counts go into this history.",
            [FadeIn(top), FadeIn(title), FadeIn(lab)],
            FadeIn(kept),
            [Create(wire), FadeIn(mcp)],
            [FadeIn(notes[0]), FadeIn(notes[1]), Create(first), FadeIn(first_name)],
            [FadeIn(notes[2]), Create(second), FadeIn(second_name)],
            LaggedStart(*[FadeIn(t) for t in tags]),
            Create(ring(notes, PUR, 0.2)),
        )

    def sc14_demo(self):
        title = heading("A real run of the demo, no AI key needed")
        first = mono(["> kept demo"], 24, [GLD])
        out_one = mono([
            "7 promises: 1 kept, 4 broken, 1 can't tell, 1 not checkable",
            "BROKEN (new)  delete within 30 days      1,240 accounts",
            "BROKEN (new)  collect only the listed    833 values",
            "BROKEN (new)  opt out of marketing       312 messages",
            "BROKEN (new)  no full card numbers       2 values",
        ], 20, [WHITE, REDc, REDc, REDc, REDc])
        second = mono(["> kept demo --fix"], 24, [GLD])
        out_two = mono([
            "7 promises: 2 kept, 3 broken, 1 can't tell, 1 not checkable",
            "KEPT (fixed)  delete within 30 days      0 accounts",
            "BROKEN (still broken)  the other three",
        ], 20, [WHITE, GRNc, REDc])
        VGroup(first, out_one, second, out_two).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        screen = panel(VGroup(first, out_one, second, out_two), DIM, pad=0.35).move_to(DOWN * 0.15)
        why = words("support tickets: the demo database has no such table, so can't tell", 24, GLD, 11.0)
        why.move_to(DOWN * 3.15)
        self.nar(
            "Here is a real run of the demo, which builds the shop and scans it. Four promises are broken, one is kept, one can't be told and one is not checkable. Then one option erases the old accounts, the way a developer would fix the problem. The next scan marks that promise as fixed, and the other three as still broken. The can't tell one is the support tickets promise, because the demo has no table for tickets.",
            [FadeIn(title), FadeIn(screen[0]), FadeIn(first)],
            LaggedStart(*[FadeIn(line) for line in out_one]),
            FadeIn(second),
            LaggedStart(*[FadeIn(line) for line in out_two]),
            FadeIn(why),
        )

    def sc15_code(self):
        title = heading("Where the code is: same order as the map")
        rows = [
            ("cli.py", "the kept command: start reading here", WHITE),
            ("reading/", "step 1: policy.py, gemini.py (the only AI call)", BLUEc),
            ("matching/", "step 2: one file per promise kind, confirm page", GRNc),
            ("database/", "read-only connection and the guard", PUR),
            ("checks/", "step 3: one file per check, scan.py", GLD),
            ("reporting/", "step 4: report.py and history.py", PUR),
            ("tests/  evals/", "automated tests and measurements", DIM),
        ]
        root = words("kept/", 30, WHITE, font=MONO).move_to(LEFT * 5.4 + UP * 2.2)
        made = []
        for i, (name, what, col) in enumerate(rows):
            y = 1.45 - i * 0.68
            folder = box(name, col, w=2.9, h=0.54, fs=22).move_to(np.array([-3.3, y, 0]))
            note = words(what, 24, WHITE, 8.0).move_to(np.array([-1.5, y, 0]), aligned_edge=LEFT)
            made.append(VGroup(folder, note))
        self.nar(
            "The code is organised in the same order as the map. At the top, c l i dot py is the kept command, so start reading there. The reading folder holds step one, including the only call to the AI. The matching folder has one file for each kind of promise, plus the confirm page. The database folder opens the database read only and holds the guard. The checks folder has one file per check. The reporting folder writes the page and keeps the history. Tests and measurements sit beside the code.",
            [FadeIn(title), FadeIn(root)],
            FadeIn(made[0]),
            FadeIn(made[1]),
            FadeIn(made[2]),
            FadeIn(made[3]),
            FadeIn(made[4]),
            FadeIn(made[5]),
            FadeIn(made[6]),
        )

    def sc16_tests(self):
        title = heading("How we know it works")
        tests = VGroup(words("579", 80, GRNc), words("automated tests pass", 26)).arrange(DOWN, buff=0.2)
        tests.move_to(LEFT * 4.2 + UP * 0.9)
        offline = box("network blocked", BLUEc, w=4.0, h=1.0, sub="nothing tries to leave").move_to(LEFT * 4.2 + DOWN * 1.2)
        head = words("on data it was not tuned on", 24, DIM).move_to(RIGHT * 2.6 + UP * 2.2)

        def score(value, label, y):
            number = words(value, 46, GLD, 2.4).move_to(np.array([-0.45, y, 0]))
            text = words(label, 24, WHITE, 5.6).move_to(np.array([1.0, y, 0]), aligned_edge=LEFT)
            return VGroup(number, text)

        checks = score("67 / 67", "check results right, no false alarms", 1.1)
        columns = score("53 / 53", "right result, suggestions uncorrected", -0.4)
        reading = score("6 / 8", "found in real policies, plus 4 extra", -1.9)
        self.nar(
            "How do we know it works? First, automated tests, which are small programs that check the code, and five hundred and seventy nine of them pass. One test runs matching, scanning, history and the report with the network blocked, and nothing tries to leave. Then come measurements on data the tool was not tuned on. On ten made-up databases, sixty seven of sixty seven check results were right, with no false alarms. With nobody correcting the column suggestions, fifty three of fifty three promises still ended with the right result. On five real privacy policies, it found six of eight marked promises, and listed four more that were not marked.",
            FadeIn(title),
            FadeIn(tests),
            FadeIn(offline),
            FadeIn(head),
            FadeIn(checks, shift=LEFT * 0.2),
            FadeIn(columns, shift=LEFT * 0.2),
            FadeIn(reading, shift=LEFT * 0.2),
        )

    def sc17_limits(self):
        title = heading("The weak points", REDc)
        items = [
            "Test databases were generated by this project: tidier than real ones",
            "Real policies were marked by an AI agent, and 8 promises is a tiny sample",
            "The AI reader is the weakest part: check promises.yaml yourself",
            "Five kinds of promise. Files, emails and backups are not scanned",
            "Nobody outside the project has used it yet",
            "A report is evidence for a person, not a legal verdict",
        ]
        rows = VGroup()
        for i, item in enumerate(items):
            y = 1.9 - i * 0.82
            dot = Dot(np.array([-5.6, y, 0]), radius=0.1, color=REDc)
            text = words(item, 26, WHITE, 10.8).move_to(np.array([-5.2, y, 0]), aligned_edge=LEFT)
            rows.add(VGroup(dot, text))
        self.nar(
            "Now the weak points, which matter as much. The test databases were generated by this project, so they are tidier than real ones. The real policies were marked by an AI agent, not by a person, and eight promises is a very small sample. The AI reader is the weakest part, so check the promises file against the policy before trusting a scan. Only five kinds of promise are covered, and files, emails and backups are not scanned. Nobody outside the project has used it yet. And a report is evidence for a person to review, not a legal verdict.",
            FadeIn(title),
            FadeIn(rows[0]),
            FadeIn(rows[1]),
            FadeIn(rows[2]),
            FadeIn(rows[3]),
            FadeIn(rows[4]),
            FadeIn(rows[5]),
        )

    def sc18_hackathon(self):
        title = heading("Why this project: the IRYS Prove & Build hackathon")
        track = chip("Challenge 02: Build & Contribute", PUR, 26).move_to(UP * 2.05)
        cards = VGroup(
            box("Product sense", BLUEc, w=3.8, h=1.1, fs=28, sub="a third of the score"),
            box("Engineering", GRNc, w=3.8, h=1.1, fs=28, sub="a third of the score"),
            box("Go to market", GLD, w=3.8, h=1.1, fs=28, sub="a third of the score"),
        ).arrange(RIGHT, buff=0.45).move_to(UP * 0.6)
        under = [
            ["a real duty with a date,", "results anyone can read"],
            ["AI only to read text,", "fixed queries, measured"],
            ["free, open source,", "tried in minutes"],
        ]
        points = VGroup(*[lines(under[i], 22, WHITE, 3.8, center=True).next_to(cards[i], DOWN, buff=0.35) for i in range(3)])
        idea = chip("idea, not tested: paid setup through compliance consultants", DIM, 22).move_to(DOWN * 2.5)
        self.nar(
            "Kept was built for the Iris Prove and Build hackathon, in the Build and Contribute challenge. It is judged equally on product sense, engineering quality and go to market. For product sense, there is a real duty with a date, and a result that is easy to read. For engineering, AI is used only to read text, fixed queries do the rest, and the results are measured. For go to market, it is a free, open source tool that a developer can try in minutes. Paid setup through consultants who handle compliance is a possible next step, but it has not been tested.",
            [FadeIn(title), FadeIn(track)],
            LaggedStart(*[FadeIn(c) for c in cards]),
            FadeIn(points[0]),
            FadeIn(points[1]),
            FadeIn(points[2]),
            FadeIn(idea, shift=UP * 0.2),
        )

    def sc19_recap(self):
        title = heading("Recap")
        steps = VGroup(box("Read", BLUEc, w=2.4, fs=28), box("Match", GRNc, w=2.4, fs=28),
                       box("Check", GLD, w=2.4, fs=28), box("Report", PUR, w=2.4, fs=28)).arrange(RIGHT, buff=0.75)
        steps.move_to(UP * 0.9)
        links = VGroup(*[arrow(steps[i].get_right(), steps[i + 1].get_left()) for i in range(3)])
        private = words("AI sees the public policy. Everything else stays with you.", 28, GRNc, 11.0).move_to(DOWN * 0.7)
        run = panel(mono(["> kept demo"], 28, [GLD]), DIM).move_to(DOWN * 2.0)
        self.nar(
            "To recap: read the promises, match them to the database, check them, and report. The AI reads only the public policy, and everything else stays on your own computer. To try it yourself, run kept demo and open the report.",
            [FadeIn(title), LaggedStart(*[FadeIn(s) for s in steps]), LaggedStart(*[Create(a) for a in links])],
            FadeIn(private),
            FadeIn(run),
        )

    def sc20_end(self):
        name = words("Kept", 90, BLUEc).shift(UP * 0.6)
        line = words("Your privacy policy makes promises. Check that you keep them.", 28, WHITE, 11.5)
        line.shift(DOWN * 0.8)
        self.play(FadeIn(name))
        self.play(FadeIn(line))
        self.wait(7.0)
