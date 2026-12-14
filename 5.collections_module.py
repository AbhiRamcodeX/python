# Handy tools from the collections module

from collections import Counter, defaultdict, deque, namedtuple, OrderedDict

# Counter: count items quickly
c = Counter("mississippi")
print("Counter     :", c)
print("Most common :", c.most_common(2))

# defaultdict: no KeyError for missing keys
groups = defaultdict(list)
for word in ["apple", "avocado", "banana", "blueberry", "cherry"]:
    groups[word[0]].append(word)
print("\ndefaultdict :", dict(groups))

# deque: fast add/remove at both ends
dq = deque([1, 2, 3])
dq.append(4)
dq.appendleft(0)
dq.rotate(2)
print("\ndeque       :", dq)
dq.pop()
dq.popleft()
print("after pops  :", dq)

# namedtuple: tuple with field names
Student = namedtuple("Student", ["name", "roll", "branch"])
s = Student("Ravi", 101, "ECE")
print("\nnamedtuple  :", s, "|", s.name, s.branch)

# OrderedDict remembers insertion order
od = OrderedDict()
od["first"], od["second"], od["third"] = 1, 2, 3
od.move_to_end("first")
print("\nOrderedDict :", list(od.keys()))
