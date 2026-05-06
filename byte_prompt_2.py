# problem a

def two_sum(nums, target):

    # checking for errors in datatype
    if type(nums) != list:
        return "nums must be a list!"
    for i in nums:
        if type(i) != int and type(i) != float:
            return "nums must be a list of numbers!"
    if type(target) != float and type(target) != int:
        return "target must be a number"
        
    # using a nested for loop to go through every combination
    for j in range(len(nums)):
        for k in range(j+1,len(nums)):

            # if suitable values are found, it returns the indices
            if nums[j]+nums[k] == target:
                return [j,k]
                
    # gives a message if no suitable values are found
    return "no pair found!"

# enter values here
nums = [2,7,11,15]
target = 9
print(two_sum(nums,target))

# problem b

def linked_list(l1,l2):

    # checking for errors in datatype
    if type(l1) != list or type(l2) != list:
        return "l1 and l2 must be lists!"
    for i in l1:
        if type(i) != int or i<0 or i>9:
            return "the lists must contain integers from 0-9!"
    for j in l2:
        if type(j) != int or j<0 or j>9:
            return "the lists must contain integers from 0-9!"
        
    # reverse the order of the lists
    l1 = l1[::-1]
    l2 = l2[::-1]

    # variables to store the numbers
    n1 = 0
    n2 = 0

    # variable to handle place values
    x =  1

    for k in l1:

        # number multiplied by its place value
        n1  =  n1+(k*x)

        # move to next place value
        x *= 10

    # resetting the place value
    x = 1

    for l in l2:
        n2 = n2+(l*x)
        x *= 10

    # adding the numbers and converting the result to a string so it is iterable
    s = str(n1+n2)

    # variable to store the result
    result = []

    # going through the result in reverse and adding each digit to the list as an integer
    for m in s[::-1]:
        result.append(int(m))
    return result

# enter values here
l1 = [2,4,3]
l2 = [5,6,4]
print(linked_list(l1,l2))