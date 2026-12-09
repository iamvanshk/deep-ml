def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    sum = 0
    for i in values:
        sum +=i

    return sum/len(values)
    pass
