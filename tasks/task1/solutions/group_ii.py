from tasks import Mistake, Solution

S1 = """
def student_solution(control_group, intervention_group):
    fig = plt.figure()
    plt.show()
"""

s_1 = Solution(S1, "S1", [Mistake("Missing plot")])

S2 = """
def student_solution(control_group, intervention_group):
    fig = plt.figure()
    plt.scatter([], [])
    plt.show()
"""

s_2 = Solution(S2, "S2", [Mistake("Invalid x shape"), Mistake("Invalid y shape")])

S3 = """
def student_solution(control_group, intervention_group):
    fig = plt.figure()
    plt.scatter(control_group, intervention_group)
    plt.show()
"""

s_3 = Solution(S3, "S3", [Mistake("Invalid x shape"), Mistake("Invalid y shape")])

S4 = """
def student_solution(control_group, intervention_group):
    fig = plt.figure()
    plt.scatter(control_group, control_group)
    plt.show()
"""

s_4 = Solution(S4, "S4", [Mistake("Invalid x shape"), Mistake("Invalid y shape")])

S5 = """
def student_solution(control_group, intervention_group):
    fig = plt.figure()
    plt.scatter(control_group[2], control_group[3])
    plt.show()
"""

s_5 = Solution(S5, "S5", [Mistake("Invalid x shape"), Mistake("Invalid y shape")])

S6 = """
def student_solution(control_group, intervention_group):
    fig = plt.figure()
    plt.scatter(control_group[:, 0], control_group[:, 1])
    plt.show()
"""

s_6 = Solution(S6, "S6", [Mistake("Invalid data")])

S7 = """
def student_solution(control_group, intervention_group):
    fig = plt.figure()

    ax1 = fig.add_subplot(121)
    ax2 = fig.add_subplot(122)

    ax1.scatter(control_group[:, 2], control_group[:, 3])
    ax2.scatter(intervention_group[:, 2], intervention_group[:, 3])

    ax1.set_title("Control Group")
    ax1.set_xlabel("Pre test")
    ax1.set_ylabel("Post test")
    ax2.set_title("Intervention Group")
    ax2.set_xlabel("Pre test")
    ax2.set_ylabel("Post test")

    plt.show()
"""

s_7 = Solution(S7, "S7", [Mistake("X and y axis have insufficient labels")])


S8 = """
def student_solution(control_group, intervention_group):
    pre_control = control_group[:, 2]
    post_control = control_group[:, 3]
    pre_intervention = intervention_group[:, 2]
    post_intervention = intervention_group[:, 3]

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    axes[0].scatter(pre_control, post_control, alpha=0.7, color="blue")
    axes[0].set_xlabel("Pre-test Score")
    axes[0].set_ylabel("Post-test Score")
    axes[0].set_title("Control Group")

    axes[1].scatter(pre_intervention, post_intervention, alpha=0.7, color="green")
    axes[1].set_xlabel("Pre-test Score")
    axes[1].set_ylabel("Post-test Score")
    axes[1].set_title("Intervention Group")

    plt.tight_layout()
    plt.show()
"""
s_8 = Solution(S8, "S8", [])

S9 = """
def student_solution(control_group, intervention_group):
    pre_control = control_group[:, 2]
    post_control = control_group[:, 3]
    pre_intervention = intervention_group[:, 2]
    post_intervention = intervention_group[:, 3]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    ax1.scatter(pre_control, post_control, alpha=0.7, color="blue")
    ax1.set_xlabel("Pre-test Score")
    ax1.set_ylabel("Post-test Score")
    ax1.set_title("Control Group")

    ax2.scatter(pre_intervention, post_intervention, alpha=0.7, color="green")
    ax2.set_xlabel("Pre-test Score")
    ax2.set_ylabel("Post-test Score")
    ax2.set_title("Intervention Group")

    plt.tight_layout()
    plt.show()
"""
s_9 = Solution(S9, "S9", [])

SOLUTIONS: list[Solution] = [
    s_1,
    s_2,
    s_3,
    s_4,
    s_5,
    s_6,
    s_7,
    s_8,
    s_9,
]

for solution in SOLUTIONS:
    solution.group = "ii"
