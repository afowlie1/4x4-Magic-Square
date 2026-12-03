 # Global constants
ROWS = 4  # The number of rows
COLS = 4  # The number of columns
MIN = 1  # The value of the smallest number
MAX = 16  # The value of the largest number
MAGIC_SUM = 34 # Required sum of each row, column, and diagonal

def main():
    # Get input and put the numbers into a two-dimensional list.
    myList = getList()

    # Display the list in row and column format.
    displayList(myList)

    # Determine if the list is a 4 x 4 magic square.
    if is_magic_square(myList):
        print('This is a 4 x 4 magic square.')
    else:
        print('This is not a 4 x 4 magic square.')


# The getList function takes user input of 16 integer values, 
# and stores them into a two-dimensional list. 
# It also checks if exactly 16 values are entered.
def getList():
    table = [[0, 0, 0, 0],
             [0, 0, 0, 0],
             [0, 0, 0, 0],
             [0, 0, 0, 0]]
    # Priming read
    inputStr = input('Please enter a sequence of numbers 1 through 16 (in any order) with a space between two numbers: \n')
    # split `inputStr` into parts using the str.split() method. Store the result in `inputList`, a one-dimensional list 
    inputList = inputStr.split()
    
    # check if there are exactly 16 elements in inputList
    while len(inputList) != 16:  # repeat the following as long as the length of inputList is not 16 
        print("You have to enter exactly 16 numbers.")
        # Modification read
        inputStr = input('Please enter a sequence of numbers 1 through 16 (in any order) with a space between two numbers: \n')
        # split the input string into a one-dimensional list. 
        inputList = inputStr.split()
    
    # put the elements into a two-dimensional list
    for i in range(ROWS):
        for j in range(COLS):
            table[i][j] = int(inputList[i * COLS + j])  # assign the element in 'inputList' that corresponds to the element (i, j) in 'table' 

    return table


# The displayList function accepts a two-dimensional
# list as an argument, and displays the list's values in row
# and column format. 
def displayList(value_list):
    print("The square you entered is: ")
    for row in range(ROWS):
        for col in range(COLS):
            # in the output, numbers on the same row are separated by a space 
            print(value_list[row][col], end=" ")
        print()  # add new line after each row


# The is_magic_square function accepts a two-dimensional
# list as an argument, and returns True if the list meets
# all the requirements of a magic square. Otherwise it
# returns False.
def is_magic_square(value_list):
    # Set status to True, initially.
    status = True

    # Call functions and store their return values.
    is_in_range = check_range(value_list)
    is_unique = check_unique(value_list)
    is_equal_rows = check_row_sum(value_list)
    is_equal_cols = check_col_sum(value_list)
    is_equal_diag = check_diag_sum(value_list)

    # Determine if the list meets all the requirements.
    if not is_in_range:
        print("At least one of the values is not between 1 and 16.")
        status = False
    elif not is_unique:
        print("The numbers provided are not unique.")
        status = False
    elif not is_equal_rows:
        print("Not all row sums equal 34.")
        status = False
    elif not is_equal_cols:
        print("Not all column sums equal 34.")
        status = False
    elif not is_equal_diag:
        print("One or both diagonal sums do not equal 34.")
        status = False

    # Return the status.
    return status


# The check_range function accepts a two-dimensional
# list as an argument, and returns True if the values
# in the list are within the specified range. Otherwise,
# it returns False. 
def check_range(value_list):
    # Initialize valid to True.
    valid = True

    # Step through all the values in the list.
    for r in range(ROWS):
        for c in range(COLS):
            # Determine if element (r,c) of value_list is out of range, using the constants `MIN` and `MAX`. 
            if value_list[r][c] < MIN or value_list[r][c] > MAX:
                # If so, set valid to False.
                valid = False

    # Return the valid.
    return valid


# The check_unique function accepts a two-dimensional
# list as an argument, and returns True if the values
# in the list are unique. Otherwise, it returns False.
def check_unique(value_list):
    # Initialize no_duplicates to True.
    no_duplicates = True
    
    # Perform the search from MIN to MAX
    for search_value in range(MIN, MAX + 1):
        count = 0
        # Step through all the values in the list and count the frequency of `search_value`.
        for r in range(ROWS):
            for c in range(COLS):
                # Determine if the current element at (r,c) equals the search value. 
                if value_list[r][c] == search_value:
                    # If so, increment the counter.
                    count += 1
        
        # Determine if the counter variable is greater than one. 
        if count > 1:
            # If so, the value is not unique. Set no_duplicates to False.
            no_duplicates = False

    # Return the no_duplicates.
    return no_duplicates


# The check_row_sum function accepts a two-dimensional
# list and returns True if every row sum equals 
# the magic constant. Otherwise, it returns False. 
def check_row_sum(value_list):
    # Initialize valid to True.
    valid = True

    rowSums = []
    # calculate row sums and store the results in `rowSums`
    for row in range(ROWS):
        rowTotal = 0
        for col in range(COLS):
            # add the current element at (row, col) to rowTotal. 
            rowTotal = rowTotal + value_list[row][col]
        # append `rowTotal` to `rowSums` 
        rowSums.append(rowTotal)
    # Check if all row sums equal the magic constant
    for total in rowSums:
        if total != MAGIC_SUM:
            valid = False
            

    # Return valid.
    return valid


# The check_col_sum function accepts a two-dimensional
# list and returns True if every column sum equals the 
# magic constant. Otherwise, it returns False. 
def check_col_sum(value_list):
    # Initialize valid to True.
    valid = True

    colSums = []
    # calculate column sums and store the results in `colSums`
    for col in range(COLS):
        colTotal = 0
        for row in range(ROWS):
            # add the current element at (row, col) to colTotal 
            colTotal = colTotal + value_list[row][col]
        # append `colTotal` to `colSums` 
        colSums.append(colTotal)
    # Check if all column sums equal the magic constant
    for total in colSums:
        if total != MAGIC_SUM:
            valid = False

    # Return valid.
    return valid


# The check_diag_sum function accepts a two-dimensional
# list and returns True if both diagonal sums equal
# the magic constant. Otherwise, it returns False. 
def check_diag_sum(value_list):
    # Initialize valid to True.
    valid = True

    # Calculate the sum of the first diagonal 
    sum_diag_0 = value_list[0][0] + value_list[1][1] + value_list[2][2] + value_list[3][3]
    # Calculate the sum of the second diagonal
    sum_diag_1 = value_list[0][3] + value_list[1][2] + value_list[2][1] + value_list[3][0]

    # Verify that both diagonal sums equal the magic constant. 
    if sum_diag_0 != MAGIC_SUM or sum_diag_1 != MAGIC_SUM:
        valid = False

    # Return valid.
    return valid


# Call the main function.
main()
