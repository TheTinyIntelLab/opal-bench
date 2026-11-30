"""Example adapter using only the measured single-gene effects."""


def make_method(train):
    def predict(cal, ev):
        return ev["MID"].to_numpy()

    return predict
