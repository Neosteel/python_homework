# Task 1: Hello
# Write a hello function that takes no arguments and returns Hello!.  Now, what matters here is what the function returns.  You can print() whatever you want for debugging purposes, but the tests ignore that, and only check the return value.
def hello():
    print("function check : it is working")
    return "Hello!"
print(hello())

# Task 2: Greet with a Formatted String
# Write a greet function.  It takes one argument, a name, and returns Hello, Name!.  Use a formatted string.  Note that you have to return exactly the right string or the test fails -- but PyTest tells you what didn't match.
def greet(name):
    print("function call test ")
    return f"Hello, {name}!"

print(greet("Neo"))

# Task 3: Calculator
# Write a calc function. It takes three arguments. The default value for the third argument is "multiply". The first two arguments are values that are to be combined using the operation requested by the third argument, a string that is one of the following add, subtract, multiply, divide, modulo, int_divide (for integer division) and power. The function returns the result.
# Error handling: When the function is called, it could ask you to divide by 0. That will throw an exception: Which one? You can find out by triggering the exception in your program or in the Python Interactive Shell. Wrap the code within the calc function in a try block, and put in an except statement for this exception. If the exception occurs, return the string "You can't divide by 0!".
# More error handling: When the function is called, the parameters that are passed might not work for the operation. For example, you can't multiply two strings. Find out which exception occurs, catch it, and return the string "You can't multiply those values!".
# Tip: You have to do different things for add, multiply, divide and so on. So you can do a conditional cascade, if/elif/elif/else. That's perfectly valid. But you might want to use the match-case Python statement instead.
# Again, as you complete each function, you run the test to see whether everything is correct.

def calc(i , j , option="multiply"):
    try:
        if option == "add".lower():
            return i + j 
        elif option == "subtract":
            return i - j 
        elif option == "multiply":
            return i * j 
        elif option == "divide":
            return i/j
        elif option == "modulo":
            return i%j
        elif option == "int_divide":
            return i // j 
        elif option == "power":
            return  i ** j 
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return ("You can't multiply those values!")

i = int(input("enter first  number :"))
j = int(input("enter second  number :"))
option = input ("enter the operation (add/subtract/multiply/int_divide/modulo/power) : ")
        
print (calc(i,j,option))

# Task 4: Data Type Conversion
# Create a function called data_type_conversion. It takes two parameters, the value and the name of the data type requested, one of float, str, or int. Return the converted value.
# Error handling: The function might be called with a bad parameter. For example, the caller might try to convert the string "nonsense" to a float. Catch the error that occurs in this case. If this error occurs, return the string You can't convert {value} into a {type}., except you use the value and data type that are passed as parameters -- so again you use a formatted string.
def data_type_conversion(value, name_type):
    try:
        if name_type == "float":
            return float(value)
        elif name_type == "int":
            return int(value)
        elif name_type == "str":
            return str(value)
    except ValueError: 
        print("You can't convert {value} into a {name_type}")

# Task 5: Grading System, Using *args
# Create a grade function. It should collect an arbitrary number of parameters, compute the average, and return the grade. based on the following scale, popular in American schools:
# A: 90 and above
# B: 80-89
# C: 70-79
# D: 60-69
# F: Below 60
# When you use *args you get access to a variable named args in your function, which is a tuple, an ordered collection of values like a list. You'll learn more about tuples and lists in the next lesson. There are some helpful functions you can use at this point: sum(args), len(args), and so on. One of the curiosities of Python is that these are not methods of any class. They are standalone functions.
# Handle the error that occurs if the parameters are nonsense. Return the string "Invalid data was provided." in this case. (Typically, you don't handle every possible exception in your error handling, except if the values in the parameters come from the end user.)
def grade(*args):
    # using try excepts
    try:
        avg = sum(args)/len(args)
        if avg >= 90:
            return ()
        elif avg >=80:
            return (f"Grade is B")
        elif avg >=70:
            return ("f(Grade is C)")
        elif avg >=60:
            return (f"Grade is D")
        else:
            return (f"Grade is F")
    except ZeroDivisionError:
        return "Invalid data was provided."
    except TypeError:
        return "Invalid data was provided."
    

# Task 6: Use a For Loop with a Range
# Create a function called repeat. It takes two parameters, a string and a count, and returns a new string that is the old one repeated count times.
# You could return string * count to pass the test — but for this task, use a for loop and a range.
def repeat(str , count):
    # create an empty variable to store result 
    res = ""
    # to iterate through the count and storing the string in res variable
    for i in range(count):
        res = res + str
    return res


# Task 7: Student Scores, Using **kwargs
# Create a function called student_scores. It takes one positional parameter and an arbitrary number of keyword parameters. The positional parameter is either "best" or "mean". If it is "best", the name of the student with the highest score is returned. If it is "mean", the average score is returned.
# As you are using **kwargs, your function can access a variable named kwargs, which is a dict. The next lesson explains about dicts. What you need to know now is the following:
# A dict is a collection of key value pairs.
# You can iterate through the dict as follows:
# for key, value in kwargs.items():
# You can also get kwargs.keys() and kwargs.values().
# The arbitrary list of keyword arguments uses the names of students as the keywords and their test score as the value for each.

def student_scores(param , *kwargs):
    # param is either best or mean and *kwrgs is a dict 
    if param == "mean":
        total = sum(kwargs.values())
        count = len(kwargs)
        return total/count
    elif param == "best":
        name_best = None
        score_best = None
        for name, score in kwargs.items():
            if score_best is None or score > score_best:
                name_best = name
                score_best = score
        return name_best


# Task 8: Titleize, with String and List Operations
# Create a function called titleize. It accepts one parameter, a string. The function returns a new string, where the parameter string is capitalized as if it were a book title.
# The rules for title capitalization are: (1) The first word is always capitalized. (2) The last word is always capitalized. (3) All the other words are capitalized, except little words. For the purposes of this task, the little words are "a", "on", "an", "the", "of", "and", "is", and "in".
# The following string methods may be helpful: split(), join(), and capitalize().
# The split() method returns a list. You might store this in the words variable. words[-1] gives the last element in the list.
# The in comparison operator: You have seen in used in loops. But it can also be used for comparisons, for example to check to see if a substring occurs in a string, or a value occurs in a list.
# Useful pattern: As you loop through the words in the words list, it is helpful to have the index of the word for each iteration. You can access that index using the enumerate() function:
# for i, word in enumerate(words):

def titleize(input_str):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]
    




