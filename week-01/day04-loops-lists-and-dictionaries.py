# Day 4: Loops, lists and dictionaries

# --- A list holds many values in order ---
temps = [18.5, 21.0, 19.2, 23.4, 20.1]
# first, last, how many
print(temps[0])
print(temps[-1])
print(len(temps))


# --- for: do this once per item ---
masses = [1, 2, 10]
# write a for loop
for w in masses:
    print("weight:", float(w)*9.81)


# --- Building up a total ---
def count_above(values, limit):
    count = 0
    for v in values:
        # if v is over the limit, add 1 to count
        if v > limit:
            count = count + 1

    return count

print(count_above([3, 9, 12, 5], 6))


# --- range: loop a set number of times ---
# loop over the numbers 1 to 5
for i in range(5):
    print((i +1)**2)


# --- Making a new list as you go ---
def squares(values):
    result = []
    # fill result, then return it
    for v in values:
        result.append(v*v)
    return result
print(squares([1, 2, 3]))


# --- while: loop until something changes ---
while True:
    text = input("Number, or quit: ")
    # if text is "quit", break
    if text == "quit":
        break
    print(float(text) * 2)

# after the loop, print Bye
print ("Bye")


# --- A dictionary looks things up by name ---
density = {"water": 1000, "steel": 7850}
# add brass, then print brass / water
density["brass"] = 8500

print(density["brass"]/density["water"])


# --- Count the words ---
def word_counts(words):
    counts = {}
    for w in words:
        if w in counts:
            # seen before: add 1
            counts[w] = counts[w]+1
        else:
            # first time: set it to 1
            counts[w] = 1
    return counts

print(word_counts(["the", "cat", "the", "hat"]))
