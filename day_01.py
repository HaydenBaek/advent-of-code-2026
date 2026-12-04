from collections import Counter


def three_most_common_id(id_input):
    
    counter = Counter(id_input)
    return counter.most_common(3)[0][0] * counter.most_common(3)[1][0] * counter.most_common(3)[2][0]

def get_answer():

    num_list = [int(x) for x in open("input/day_01.txt")]
    answer = three_most_common_id(num_list)
    print(answer)

get_answer()