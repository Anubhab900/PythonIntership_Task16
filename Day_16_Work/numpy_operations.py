import numpy as np

# Create arrays of different dimensions.
def create_arrays():
    array_1d = np.array([1, 2, 3, 4, 5])
    array_2d = np.array([[1, 2, 3], [4, 5, 6]])
    array_3d = np.arange(24).reshape(2, 3, 4)

    print("1D Array:", array_1d , "shape=", array_1d.shape)
    print("2D Array:", array_2d, "shape=", array_2d.shape)
    print("3D Array:", array_3d, "shape=", array_3d.shape)
    return array_1d, array_2d, array_3d

# Perform mathematical operations.
def mathematical_operations(array_1d, array_2d, array_3d):
    # Element-wise addition
    add_result = array_1d + 26
    print("Element-wise Addition (1D + 26):", add_result)

    # Element-wise multiplication
    mul_result = array_2d * 9
    print("Element-wise Multiplication (2D * 9):", mul_result)

    # Matrix multiplication
    matmul_result = np.dot(array_2d, array_2d.T)
    print("Matrix Multiplication (2D @ 2D.T):", matmul_result)

    # Transpose of a matrix
    transpose_result = array_3d.transpose(1, 0, 2)
    print("Transpose of 3D Array:", transpose_result)

# Apply broadcasting.
def broadcasting_operations(array_1d, array_2d):
    # Broadcasting addition
    broadcast_add = array_2d + array_1d[:3]  # Adding first 3 elements of 1D to 2D
    print("Broadcasting Addition :", broadcast_add)

    # Broadcasting multiplication
    broadcast_mul = array_2d * array_1d[:3]  # Multiplying first 3 elements of 1D with 2D
    print("Broadcasting Multiplication:", broadcast_mul)    

# Use statistical functions.
def statistical_functions(array_1d, array_2d, array_3d):
    print("Mean of 1D Array:", np.mean(array_1d))
    print("Sum of 2D Array:", np.sum(array_2d))
    print("Standard Deviation of 3D Array:", np.std(array_3d))
    print("Minimum of 1D Array:", np.min(array_1d))
    print("Maximum of 2D Array:", np.max(array_2d))
    print("Median of 3D Array:", np.median(array_3d))
    print("Variance of 1D Array:", np.var(array_1d))
    print("25th Percentile of 2D Array:", np.percentile(array_2d, 25))
    print("50th Percentile (Median) of 3D Array:", np.percentile(array_3d, 50))
    print("75th Percentile of 1D Array:", np.percentile(array_1d, 75))
    print("Correlation Coefficient between 1D and 2D (flattened):", np.corrcoef(array_1d, array_2d.flatten()[:5]))

def numpy_vs_lists():
    import time
    n = 1_000_000
    py_list = list(range(n))
    np_array = np.arange(n)

    t0 = time.time()
    py_result = [x * 2 for x in py_list]
    t1 = time.time()

    t2 = time.time()
    np_result = np_array * 2
    t3 = time.time()

    print(f"List time:  {t1 - t0:.4f}s")
    print(f"NumPy time: {t3 - t2:.4f}s")

    # prevent optimization away
    print("Sample results:", py_result[:3], np_result[:3])


# Generate random data.
def generate_random_data():
    random_1d = np.random.rand(5)
    random_2d = np.random.rand(3, 4)
    random_3d = np.random.rand(2, 3, 4)

    print("Random 1D Array:", random_1d)
    print("Random 2D Array:", random_2d)
    print("Random 3D Array:", random_3d)

# Optimize calculations.
def optimize_calculations(array_1d, array_2d):
    # Using vectorized operations instead of loops
    optimized_result = array_2d * array_1d[:3]  # Broadcasting multiplication
    print("Optimized Calculation (2D * 1D):", optimized_result)

# Visualize array structure.
def visualize_array_structure(array_1d, array_2d, array_3d):
    print("Array 1D Structure:\n", array_1d)
    print("Array 2D Structure:\n", array_2d)
    print("Array 3D Structure:\n", array_3d)


def main():
    array_1d, array_2d, array_3d = create_arrays()
    mathematical_operations(array_1d, array_2d, array_3d)
    broadcasting_operations(array_1d, array_2d)
    statistical_functions(array_1d, array_2d, array_3d)
    numpy_vs_lists()
    generate_random_data()
    optimize_calculations(array_1d, array_2d)
    visualize_array_structure(array_1d, array_2d, array_3d)

if __name__ == "__main__":    
    main()


