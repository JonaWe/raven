from tasks import Mistake, Solution

S1 = """
def student_solution(
    mean_pre_control,
    mean_pre_intervention,
    mean_post_control,
    mean_post_intervention,
    std_error_pre_control,
    std_error_pre_intervention,
    std_error_post_control,
    std_error_post_intervention,
):
    means = [mean_pre_control, mean_pre_intervention, mean_post_control, mean_post_intervention]
    errors = [std_error_pre_control, std_error_pre_intervention, std_error_post_control, std_error_post_intervention]
    labels = ['Pre-Control', 'Pre-Intervention', 'Post-Control', 'Post-Intervention']
    
    x = np.arange(len(means))
    plt.figure(figsize=(8, 5))
    plt.bar(x, means, yerr=errors, capsize=5, color=['blue', 'green', 'blue', 'green'], alpha=0.7)
    
    plt.xticks(x, labels)
    plt.ylabel('Mean Score')
    plt.xlabel('Test Condition')
    plt.title('Mean Scores with Standard Error for Control and Intervention Groups')
    
    plt.show()
"""
s_1 = Solution(S1, "S1", [])

SOLUTIONS: list[Solution] = [
    s_1,
]

for solution in SOLUTIONS:
    solution.group = "ii"
