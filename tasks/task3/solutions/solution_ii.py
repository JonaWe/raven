from tasks import Mistake, Solution

S1 = """
from sklearn.decomposition import PCA

def student_solution(X):
    pca = PCA(n_components=2)
    X_transformed = pca.fit_transform(X)
    
    plt.figure(figsize=(8, 5))
    plt.scatter(X_transformed[:, 0], X_transformed[:, 1], alpha=0.7)
    
    plt.xlabel('Principal Component 1')
    plt.ylabel('Principal Component 2')
    plt.title('PCA of Dataset (2D Projection)')
    
    plt.show()
"""

s_1 = Solution(S1, "S1", [])

SOLUTIONS: list[Solution] = [
    s_1,
]

for solution in SOLUTIONS:
    solution.group = "ii"
