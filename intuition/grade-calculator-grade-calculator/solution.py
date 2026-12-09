def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    grade = 0
    sum = 0
    n = len(scores)
    for i in range(n):
        grade += (scores[i]*weights[i])
        sum += weights[i]

    return grade/sum
    pass
