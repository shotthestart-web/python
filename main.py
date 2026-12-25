students = [
    ("Alice", 95),
    ("Bob", 82),
    ("Charlie", 76),
    ("David", 90),
    ("Eva", 82),
    ("Frank", 68),
    ("Grace", 88),
    ("Hannah", 91),
]

def linear_search(student_list, target_score):
    checks = 0
    for name, score in student_list:
        checks += 1
        if score == target_score:
            return name, checks
    return None, checks

_, best_checks = linear_search(students, 95)

_, missing_checks = linear_search(students, 100)

print("--- Part 1 ---")
print(
    f"{len(students)} students: best search {best_checks} check, missing score"
    f" {missing_checks} checks"
)
def count_same_score_pairs(student_list):
    checks = 0
    pairs = 0
    n = len(student_list)

    for i in range(n):
        for j in range(i + 1, n):
            checks += 1
            if student_list[i][1] == student_list[j][1]:
                pairs += 1
    return pairs, checks


pairs_8, pair_checks_8 = count_same_score_pairs(students)

print("\n--- Part 2 ---")
print(f"same-score pairs: {pairs_8} with {pair_checks_8} checks (every pair)")

doubled_students = students + [
    ("Ian", 74),
    ("Jack", 85),
    ("Karen", 93),
    ("Liam", 79),
    ("Mia", 84),
    ("Noah", 71),
    ("Olivia", 96),
    ("Paul", 89),
]


_, missing_checks_16 = linear_search(doubled_students, 100)
_, pair_checks_16 = count_same_score_pairs(doubled_students)

linear_ratio = missing_checks_16 / missing_checks
pair_ratio = pair_checks_16 / pair_checks_8

print("\n--- Part 3 ---")
print(f"linear search (missing) : x {linear_ratio:.2f} -> O(n)")
print(f"same-score pairs : x {pair_ratio:.2f} -> O(n^2)")

def find_pairs_with_dict(student_list):
    checks = 0
    seen_scores = {}  
    pairs = 0

    for name, score in student_list:
        checks += 1  # 
        if score in seen_scores:
            pairs += 1
        else:
            seen_scores[score] = name

    return pairs, checks


dict_pairs, dict_checks = find_pairs_with_dict(students)

print("\n--- Part 4 ---")
print(f"dictionary version : {dict_checks} checks -> O(n) time on average")