# Day 3: Teach Python to decide

# --- Asking a yes or no question ---
a = 7 * 8
b = 60 - 4
# is a greater than b?
print (a > b)
# are they equal?
print(a == b)


# --- if, elif, else ---
level = int(input("Battery? "))
# add your if, elif and else
if level < 20:
    print("low")
elif level == 100:
    print("full")
else:
    print ("ok")


# --- Fix the order ---
score = float(input("Score? "))

if 90 > score > 50:
    print("pass")
elif score > 90:
    print("excellent")
else:
    print("fail")


# --- Combining questions ---
def safe(temp, pressure):
    return(temp<100 and pressure<10)

print(safe(50, 5))


# --- Functions that answer yes or no ---
def in_range(value, low, high):
    return(low <= value and value<= high)

print(in_range(5, 1, 10))


# --- Build a pipe flow checker ---
def flow_type(re):
    if re < 0:
        return "invalid"
    # add the other three cases
    elif re < 2300:
        return("laminar")
    elif re <= 4000:
        return("transitional")
    else:
        return("turbulent")
print(flow_type(1500))
