"""Reproduce the pipeline cycle count with and without MEM/WB forwarding."""

SEQ = [
    ("lw", "$t1", ["$t2"]),
    ("add", "$t3", ["$t1", "$t4"]),
    ("sub", "$t5", ["$t3", "$t6"]),
    ("lw", "$t7", ["$t2"]),
    ("and", "$t8", ["$t7", "$t5"]),
    ("or", "$t9", ["$t8", "$t3"]),
]


def producer_of(reg, idx):
    prod = None
    for j in range(idx):
        if SEQ[j][1] == reg:
            prod = j
    return prod


def simulate(memwb_fwd):
    stage = [None] * len(SEQ)
    pc = 0
    cycle = 0
    last_wb = None
    while any(s != "DONE" for s in stage) or pc < len(SEQ):
        cycle += 1
        if cycle > 40:
            raise RuntimeError("pipeline did not finish")
        start = stage[:]
        for i, s in enumerate(start):
            if s == "WB":
                stage[i] = "DONE"
                last_wb = cycle
        for i, s in enumerate(start):
            if s == "MEM":
                stage[i] = "WB"
        for i, s in enumerate(start):
            if s == "EX":
                stage[i] = "MEM"
        id_idx = next((i for i, s in enumerate(start) if s == "ID"), None)
        stall = False
        if id_idx is not None:
            for src in SEQ[id_idx][2]:
                prod = producer_of(src, id_idx)
                if prod is None:
                    continue
                pst = start[prod]
                if pst in (None, "DONE"):
                    continue
                if SEQ[prod][0] == "lw":
                    if memwb_fwd:
                        if pst != "WB":
                            stall = True
                    else:
                        stall = True
                elif pst in ("IF", "ID", "EX"):
                    stall = True
        if not stall and id_idx is not None:
            stage[id_idx] = "EX"
            if_idx = next((i for i, s in enumerate(start) if s == "IF"), None)
            if if_idx is not None:
                stage[if_idx] = "ID"
            if pc < len(SEQ):
                stage[pc] = "IF"
                pc += 1
        elif not stall:
            if_idx = next((i for i, s in enumerate(start) if s == "IF"), None)
            if if_idx is not None:
                stage[if_idx] = "ID"
            if pc < len(SEQ):
                stage[pc] = "IF"
                pc += 1
    return last_wb


def main():
    drawn = simulate(False)
    full = simulate(True)
    print(f"drawn datapath cycles = {drawn}")
    print(f"full forwarding cycles = {full}")
    assert drawn == 19
    assert full == 17
    print("ok")


if __name__ == "__main__":
    main()
