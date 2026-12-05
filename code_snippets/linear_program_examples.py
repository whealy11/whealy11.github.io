import cvxpy as cp


def toy_example_1():
    p_v = cp.Variable()
    p_b = cp.Variable()
    v = cp.Variable()

    fold = v >= 50 * (1 - p_b)
    call = v >= 100 * p_b - 50 * p_v + (1 - p_b) * 50
    p_v_lb = p_v >= 0
    p_v_ub = p_v <= 1
    p_b_lb = p_b >= 0
    p_b_ub = p_b <= 1

    constraints = [fold, call, p_v_lb, p_v_ub, p_b_lb, p_b_ub]

    problem = cp.Problem(cp.Minimize(v), constraints)
    problem.solve()

    return {
        "status": problem.status,
        "v": v.value,
        "p_v": p_v.value,
        "p_b": p_b.value,
        "duals": {
            "fold": fold.dual_value,
            "call": call.dual_value,
            "p_v >= 0": p_v_lb.dual_value,
            "p_v <= 1": p_v_ub.dual_value,
            "p_b >= 0": p_b_lb.dual_value,
            "p_b <= 1": p_b_ub.dual_value,
        },
    }


def toy_example_2():
    p_1 = cp.Variable(name="p_1")
    p_3 = cp.Variable(name="p_3")
    p_5 = cp.Variable(name="p_5")
    v = cp.Variable(name="v")
    u = cp.Variable(name="u")

    R_2_f = (1 - p_1) * (1 / 3) * 100
    R_2_c = (
        p_1 * (1 / 3) * 200
        + (1 - p_1) * (1 / 3) * 100
        - p_3 * (1 / 3) * 100
        - p_5 * (1 / 3) * 100
    )
    R_4_f = (1 - p_1) * (1 / 3) * 100 + (1 - p_3) * (1 / 3) * 100
    R_4_c = (
        p_1 * (1 / 3) * 200
        + (1 - p_1) * (1 / 3) * 100
        + p_3 * (1 / 3) * 200
        + (1 - p_3) * (1 / 3) * 100
        - p_5 * (1 / 3) * 100
    )

    v_fold = v >= R_2_f
    v_call = v >= R_2_c
    u_fold = u >= R_4_f
    u_call = u >= R_4_c
    p_1_lb = p_1 >= 0
    p_1_ub = p_1 <= 1
    p_3_lb = p_3 >= 0
    p_3_ub = p_3 <= 1
    p_5_lb = p_5 >= 0
    p_5_ub = p_5 <= 1

    constraints = [
        v_fold,
        v_call,
        u_fold,
        u_call,
        p_1_lb,
        p_1_ub,
        p_3_lb,
        p_3_ub,
        p_5_lb,
        p_5_ub,
    ]

    problem = cp.Problem(cp.Minimize(v + u), constraints)
    problem.solve()

    return {
        "status": problem.status,
        "objective": problem.value,
        "v": v.value,
        "u": u.value,
        "p_1": p_1.value,
        "p_3": p_3.value,
        "p_5": p_5.value,
        # "duals": {
        #     "v >= R_2_f": v_fold.dual_value,
        #     "v >= R_2_c": v_call.dual_value,
        #     "u >= R_4_f": u_fold.dual_value,
        #     "u >= R_4_c": u_call.dual_value,
        #     "p_1 >= 0": p_1_lb.dual_value,
        #     "p_1 <= 1": p_1_ub.dual_value,
        #     "p_3 >= 0": p_3_lb.dual_value,
        #     "p_3 <= 1": p_3_ub.dual_value,
        #     "p_5 >= 0": p_5_lb.dual_value,
        #     "p_5 <= 1": p_5_ub.dual_value,
        # },
    }


if __name__ == "__main__":
    print("toy_example_1:", toy_example_1())
    print("toy_example_2:", toy_example_2())
