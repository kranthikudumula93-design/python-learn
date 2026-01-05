def gen():
  i = 1
  for i in range(1, 5):
    yield i





a = gen()

for i in a:
    print(i)