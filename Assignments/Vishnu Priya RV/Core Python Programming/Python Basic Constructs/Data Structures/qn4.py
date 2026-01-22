from collections import defaultdict
pairs = [('IT', 'Alex'), ('HR', 'Riya'), ('IT', 'John')]

grp=defaultdict(list)

for dept,name in pairs:
    grp[dept].append(name)

print(grp)
print(dict(grp))
