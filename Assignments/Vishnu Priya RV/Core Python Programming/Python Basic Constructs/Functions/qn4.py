
def normalize_names(ls):
    for idx in range(len(ls)):
        ls[idx] = ls[idx].strip().lower()
    print(ls)

normalize_names(['John ',' sdnJJ ','BoB ','daD'])
