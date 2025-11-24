#DEMO1
import numpy as np
# x = [ i for i in range(5) ]
# z = [ i*2 for i in range(5) ]
m=[]
for i in range(1,11):
    l = [ j*i for j in range(1,11) ]
    m.append(l)
y = np.array(m)
print(y)
print(type(y))
print(y.dtype)
print(y.shape)
print(y.ndim)
print(y.size)
#--------------------------------------------------------------------
#DEMO2
import numpy as np
a = np.arange(1,21) # Creates a 1D array with values from 1 to 20
b = a.reshape(4,5) # Reshapes the array into a 4x5 2D array
print("Original Array:")
print(a)
print("Reshaped Array (4x5):")
print(b)
print("Shape of the initial array:", a.shape)
print("Shape of the reshaped array:", b.shape)
c = b.flatten() # Flattens the 2D array back into a 1D array
print("Flattened Array:")
print(c)
#--------------------------------------------------------------------
#DEMO3
import numpy as np
a = np.linspace(0,10,5) # Creates an array of 5 evenly spaced values between 1 and 10
b = np.linspace(1,10,5) # Creates an array of 5 evenly spaced values between 0 and 1
c = np.linspace(2,10,5) # Creates an array of 5 evenly spaced values between 2 and 10
print(a)
print(b)
print(c)
#--------------------------------------------------------------------
#DEMO4
import numpy as np
a = np.zeros((3,4)) # Creates a 3x4 array filled with zeros
b = np.ones((2,5))  # Creates a 2x5 array filled with ones
c = np.full((3,3),7) # Creates a 3x3 array filled with the value 7
d = np.eye(4)    # Creates a 4x4 identity matrix
print("Array of Zeros:")
print(a)
print("Array of Ones:")
print(b)
print("Array filled with 7s:")
print(c)
print("Identity Matrix:")
print(d)

e = np.random.randint(1,10,(3,3)) # Creates a 3x3 array with random values between 0 and 1
f = np.random.randint(1,10,(2,4)) # Creates a 2x4 array with random integers between 1 and 10
g = np.random.rand(2,3) # Creates a 2x3 array with random values between 0 and 1
print("-------------------")
print(e)
print("-------------------")
print(f)
print("-------------------")
print(g)
#--------------------------------------------------------------------
#DEMO5
import numpy as np
a = np.array([[1,2,3],[4,5,6],[7,8,9]])
#Indexing
print("Original Array:")
print(a)
print("Element at position (0,0):", a[0][0]) # Accessing element at 1st row, 1st column
print("Element at position (1,2):", a[1,2]) # Accessing element at 2nd row, 3rd column
print("First Row:", a[0,:]) # Accessing the first row
print("Second Column:", a[:,1]) # Accessing the second column
#Display 2nd and 3rd rows and 1st and 2nd columns
print("Sub-array (2nd and 3rd rows, 1st and 2nd columns):")
print(a[1:3,0:2])
#--------------------------------------------------------------------
#DEMO6
import numpy as np
a = np.array([[1,2,3],[4,5,6],[7,8,9]])
b = np.array([[9,8,7],[6,5,4],[3,2,1]])
print("Array A:")
print(a)
print("Array B:")
print(b)
#Element-wise operations
print("Element-wise Addition:")
print(a + b)
print("Element-wise Subtraction:")
print(a - b)
print("Element-wise Multiplication:")
print(a * b)
print("Element-wise Division:")
print(a / b)
print("Element-wise Square of A:")
print(a ** 2)
#Element-wise operations using functions
print("Element-wise Square Root of A:")
print(np.sqrt(a))
print("Element wise cube root of A:")
print(np.cbrt(a))
print("Element-wise Exponential of A:")
print(np.exp(a))
print("Element-wise Natural Logarithm of A:")
print(np.log(a))
print("Element-wise Sine of A:")
print(np.sin(a))
print("Element-wise Cosine of A:")
print(np.cos(a))
print("Element-wise Tangent of A:")
print(np.tan(a))
print("Element-wise Maximum between A and B:")
print(np.maximum(a, b))
print("Element-wise Minimum between A and B:")
print(np.minimum(a, b))
print("Element-wise Power of A raised to B:")
print(np.power(a, b))
print("Element wise abs of A:")
print(np.abs(a))
print("Element wise addition of 5 to each element of A: ")
print(np.add(a, 5))
print("Element wise subtraction of 2 from each element of A: ")
print(np.subtract(a, 2))
print("Element wise multiplication of each element of A by 3: ")
print(np.multiply(a, 3))
print("Element wise division of each element of A by 2: ")
print(np.divide(a, 2))

#Matrix operations
print("Adding single value 10 to each element of A:")
print(a + 10)
print("Multiplying each element of A by 2:")
print(a * 2)
#Different-size arrays work together ONLY when every dimension matches or one dimension is 1.
print("Matrix Multiplication of A and B:")
print(np.dot(a, b))
#or
print("Matrix Multiplication of A and B using @ operator:")
print(a @ b)
print("Transpose of A:")
print(a.T)
print("Determinant of A:")
print(np.linalg.det(a))
print("Inverse of A:")
print(np.linalg.inv(a))

#Rounding and Precision
print("Rounding elements of A:")
print(np.round(a))
print("Floor of elements of A:")
print(np.floor(a))
print("Ceiling of elements of A:")
print(np.ceil(a))
print("Truncating elements of A:") #Removes the decimal part of each element
print(np.trunc(a))

#Aggregate Functions in 1D array
x = np.array([i for i in range(1,11)])
print("Array X:")
print(x)
print("Sum of all elements in X:", np.sum(x))
print("Product of all elements in X:", np.prod(x))
print("Mean of elements in X:", np.mean(x))
print("Median of elements in X:", np.median(x))
print("Standard Deviation of elements in X:", np.std(x))
print("Variance of elements in X:", np.var(x))
print("Minimum element in X:", np.min(x))
print("Maximum element in X:", np.max(x))
print("Index of Minimum element in X:", np.argmin(x))
print("Index of Maximum element in X:", np.argmax(x))
print("Cumulative Sum of elements in X:", np.cumsum(x))
print("Cumulative Product of elements in X:", np.cumprod(x))
#--------------------------------------------------------------------
#DEMO7
import numpy as np
a = np.random.randint(1,10,(3,3)) # Creates a 3x3 array with random integers between 1 and 10
print("Array A:")
print(a)
#Traversing the array
for x in np.nditer(a):
    print(x)
print("Using indexes to traverse:")
m = list(np.ndindex(a.shape))
print(m) #Print list of indexes
for i in m:
    print(a[i])
#--------------------------------------------------------------------
#DEMO8
import numpy as np
a = np.array([[1,2,3],[4,5,6],[7,8,2]])
#Finding indexes
print("Array A:")
print(a)
print("Index of 5 in A:", np.where(a == 5))
print("Indexes of elements greater than 5 in A:", np.where(a > 5))
print("Indexes of even elements in A:", np.where(a % 2 == 0))
#Cleaned indexes
rows, cols = np.where(a > 5)
print("Rows and Columns of elements greater than 5:")
for r, c in zip(rows, cols):
    print(f"Element {a[r,c]} at index ({r},{c})")
#Finding first occurrence of an element
idx7 = np.argwhere(a == 7)[0]
print("First occurrence of 7 is at index:", idx7)
#Finding all occurrences of an element
idx2 = np.argwhere(a == 2)
print("Occurrences of 2 is at index:", idx2)