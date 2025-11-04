import time
import math
from typing import Generator, List, Optional
from functools import lru_cache

class FibonacciGenerator:
    """
    An advanced Fibonacci number generator with multiple generation methods
    and utility functions.
    """
    
    def __init__(self):
        self.reset()
    
    def reset(self):
        """Reset generator to initial state"""
        self.a, self.b = 0, 1
        self._count = 0
    
    def infinite_generator(self) -> Generator[int, None, None]:
        """
        Infinite Fibonacci sequence generator using yield
        """
        a, b = 0, 1
        while True:
            yield a
            a, b = b, a + b
    
    def finite_generator(self, n: int) -> Generator[int, None, None]:
        """
        Generate first n Fibonacci numbers
        """
        if n < 0:
            raise ValueError("n must be non-negative")
        
        a, b = 0, 1
        for _ in range(n):
            yield a
            a, b = b, a + b
    
    def generator_up_to(self, limit: int) -> Generator[int, None, None]:
        """
        Generate Fibonacci numbers up to a specified limit
        """
        if limit < 0:
            raise ValueError("Limit must be non-negative")
        
        a, b = 0, 1
        while a <= limit:
            yield a
            a, b = b, a + b
    
    def __iter__(self):
        """Make the class itself iterable (infinite)"""
        return self.infinite_generator()
    
    def __next__(self):
        """Get next Fibonacci number using class state"""
        result = self.a
        self.a, self.b = self.b, self.a + self.b
        self._count += 1
        return result

# Mathematical utility functions
class FibonacciMath:
    """Mathematical operations related to Fibonacci numbers"""
    
    @staticmethod
    @lru_cache(maxsize=1000)
    def fibonacci_recursive(n: int) -> int:
        """
        Calculate nth Fibonacci number recursively (cached)
        Warning: Slow for large n, mainly for demonstration
        """
        if n < 0:
            raise ValueError("n must be non-negative")
        if n <= 1:
            return n
        return FibonacciMath.fibonacci_recursive(n-1) + FibonacciMath.fibonacci_recursive(n-2)
    
    @staticmethod
    def fibonacci_closed_form(n: int) -> int:
        """
        Calculate nth Fibonacci number using Binet's formula (closed form)
        Accurate for n up to about 70 due to floating point precision
        """
        if n < 0:
            raise ValueError("n must be non-negative")
        
        sqrt5 = math.sqrt(5)
        phi = (1 + sqrt5) / 2
        psi = (1 - sqrt5) / 2
        
        return int((phi**n - psi**n) / sqrt5)
    
    @staticmethod
    def is_fibonacci_number(num: int) -> bool:
        """
        Check if a number is a Fibonacci number
        Uses the property: n is Fibonacci iff (5*n^2 + 4) or (5*n^2 - 4) is perfect square
        """
        if num < 0:
            return False
        
        check1 = 5 * num * num + 4
        check2 = 5 * num * num - 4
        
        return FibonacciMath.is_perfect_square(check1) or FibonacciMath.is_perfect_square(check2)
    
    @staticmethod
    def is_perfect_square(n: int) -> bool:
        """Check if a number is a perfect square"""
        if n < 0:
            return False
        root = math.isqrt(n)
        return root * root == n
    
    @staticmethod
    def fibonacci_index(num: int) -> Optional[int]:
        """
        Find the index of a Fibonacci number
        Returns None if the number is not in Fibonacci sequence
        """
        if num < 0:
            return None
        
        # Special cases
        if num == 0:
            return 0
        if num == 1:
            return 1 or 2  # 1 appears at both index 1 and 2
        
        # Using closed form to approximate index
        if not FibonacciMath.is_fibonacci_number(num):
            return None
        
        sqrt5 = math.sqrt(5)
        phi = (1 + sqrt5) / 2
        
        # For large numbers, use logarithmic approximation
        if num > 0:
            index = round(math.log(num * sqrt5) / math.log(phi))
            # Verify
            if FibonacciMath.fibonacci_closed_form(index) == num:
                return index
        
        return None

# Performance monitoring decorator
def timing_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} executed in {end_time - start_time:.6f} seconds")
        return result
    return wrapper

# Advanced Fibonacci applications
class FibonacciApplications:
    """Practical applications of Fibonacci sequences"""
    
    @staticmethod
    def golden_ratio_approximation(n_terms: int = 20) -> float:
        """
        Approximate the golden ratio using consecutive Fibonacci numbers
        """
        if n_terms < 2:
            raise ValueError("Need at least 2 terms")
        
        fib_gen = FibonacciGenerator()
        generator = fib_gen.finite_generator(n_terms + 1)
        fib_numbers = list(generator)
        
        ratios = []
        for i in range(2, len(fib_numbers)):
            if fib_numbers[i-1] != 0:
                ratio = fib_numbers[i] / fib_numbers[i-1]
                ratios.append(ratio)
        
        return ratios[-1] if ratios else 1.618033988749895
    
    @staticmethod
    def fibonacci_spiral_points(n_points: int) -> List[tuple]:
        """
        Generate points for a Fibonacci spiral
        Returns list of (x, y) coordinates
        """
        points = []
        fib_gen = FibonacciGenerator()
        generator = fib_gen.finite_generator(n_points)
        fib_numbers = list(generator)[1:]  # Skip 0
        
        # Simple spiral generation (conceptual)
        x, y, angle = 0, 0, 0
        for i, radius in enumerate(fib_numbers):
            # Convert polar to Cartesian coordinates
            x += radius * math.cos(angle)
            y += radius * math.sin(angle)
            points.append((x, y))
            angle += math.pi / 2  # 90-degree turns
        
        return points
    
    @staticmethod
    def fibonacci_search(arr: List[int], target: int) -> int:
        """
        Fibonacci search algorithm for sorted arrays
        Returns index of target or -1 if not found
        """
        n = len(arr)
        if n == 0:
            return -1
        
        # Initialize Fibonacci numbers
        fib_m2 = 0  # (m-2)'th Fibonacci number
        fib_m1 = 1  # (m-1)'th Fibonacci number
        fib_m = fib_m2 + fib_m1  # m'th Fibonacci number
        
        # Find the smallest Fibonacci number greater than or equal to n
        while fib_m < n:
            fib_m2 = fib_m1
            fib_m1 = fib_m
            fib_m = fib_m2 + fib_m1
        
        # Marks the eliminated range from front
        offset = -1
        
        while fib_m > 1:
            # Check if fib_m2 is valid location
            i = min(offset + fib_m2, n - 1)
            
            if arr[i] < target:
                fib_m = fib_m1
                fib_m1 = fib_m2
                fib_m2 = fib_m - fib_m1
                offset = i
            elif arr[i] > target:
                fib_m = fib_m2
                fib_m1 = fib_m1 - fib_m2
                fib_m2 = fib_m - fib_m1
            else:
                return i
        
        # Compare last element with target
        if fib_m1 and offset + 1 < n and arr[offset + 1] == target:
            return offset + 1
        
        return -1

# Demonstration functions
def demo_basic_generator():
    """Demonstrate basic generator functionality"""
    print("=== BASIC FIBONACCI GENERATOR DEMO ===")
    
    # Simple infinite generator
    print("\n1. First 15 Fibonacci numbers:")
    fib_gen = FibonacciGenerator().infinite_generator()
    for i in range(15):
        print(f"F({i:2d}) = {next(fib_gen)}")
    
    # Using finite generator
    print("\n2. First 10 numbers using finite generator:")
    fib_gen_finite = FibonacciGenerator().finite_generator(10)
    for num in fib_gen_finite:
        print(num, end=" ")
    print()
    
    # Generate up to limit
    print("\n3. Fibonacci numbers up to 100:")
    fib_up_to = FibonacciGenerator().generator_up_to(100)
    for num in fib_up_to:
        print(num, end=" ")
    print()

def demo_mathematical_functions():
    """Demonstrate mathematical operations"""
    print("\n=== MATHEMATICAL FUNCTIONS DEMO ===")
    
    math_util = FibonacciMath()
    
    # Check Fibonacci numbers
    test_numbers = [0, 1, 2, 3, 5, 8, 13, 20, 21, 34]
    print("\n1. Fibonacci number check:")
    for num in test_numbers:
        is_fib = math_util.is_fibonacci_number(num)
        print(f"{num:2d} is Fibonacci: {is_fib}")
    
    # Find indices
    print("\n2. Fibonacci indices:")
    fib_numbers = [0, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    for num in fib_numbers:
        index = math_util.fibonacci_index(num)
        print(f"F({index}) = {num}")
    
    # Compare calculation methods
    print("\n3. Comparison of calculation methods (n=10):")
    n = 10
    recursive = math_util.fibonacci_recursive(n)
    closed_form = math_util.fibonacci_closed_form(n)
    print(f"Recursive: F({n}) = {recursive}")
    print(f"Closed form: F({n}) = {closed_form}")

def demo_performance_comparison():
    """Compare performance of different generation methods"""
    print("\n=== PERFORMANCE COMPARISON ===")
    
    @timing_decorator
    def test_generator_method(n: int, method: str):
        fib_gen = FibonacciGenerator()
        if method == "infinite":
            gen = fib_gen.infinite_generator()
            for _ in range(n):
                next(gen)
        elif method == "finite":
            list(fib_gen.finite_generator(n))
        elif method == "iterative":
            for _ in fib_gen.finite_generator(n):
                pass
    
    n = 10000
    print(f"Generating {n} Fibonacci numbers:")
    
    test_generator_method(n, "finite")
    test_generator_method(n, "infinite")

def demo_practical_applications():
    """Demonstrate practical applications"""
    print("\n=== PRACTICAL APPLICATIONS ===")
    
    apps = FibonacciApplications()
    
    # Golden ratio approximation
    print("\n1. Golden Ratio Approximation:")
    for terms in [5, 10, 20, 30]:
        approx = apps.golden_ratio_approximation(terms)
        print(f"With {terms:2d} terms: {approx:.10f} (error: {abs(approx - 1.618033988749895):.2e})")
    
    # Fibonacci search
    print("\n2. Fibonacci Search Example:")
    sorted_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25]
    targets = [7, 13, 20, 25, 30]
    
    for target in targets:
        index = apps.fibonacci_search(sorted_array, target)
        if index != -1:
            print(f"Found {target} at index {index}")
        else:
            print(f"{target} not found in array")
    
    # Fibonacci spiral (conceptual)
    print("\n3. Fibonacci Spiral Points (first 8 points):")
    spiral_points = apps.fibonacci_spiral_points(8)
    for i, point in enumerate(spiral_points):
        print(f"Point {i+1}: ({point[0]:.2f}, {point[1]:.2f})")

def interactive_fibonacci_explorer():
    """Interactive Fibonacci number explorer"""
    print("\n=== INTERACTIVE FIBONACCI EXPLORER ===")
    
    fib_gen = FibonacciGenerator()
    math_util = FibonacciMath()
    
    while True:
        print("\nOptions:")
        print("1. Generate n Fibonacci numbers")
        print("2. Check if number is Fibonacci")
        print("3. Find Fibonacci index")
        print("4. Calculate nth Fibonacci number")
        print("5. Golden ratio approximation")
        print("6. Quit")
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            try:
                n = int(input("How many numbers to generate? "))
                if n < 0:
                    print("Please enter a non-negative number")
                    continue
                
                print(f"First {n} Fibonacci numbers:")
                generator = fib_gen.finite_generator(n)
                numbers = list(generator)
                
                for i, num in enumerate(numbers):
                    print(f"F({i:2d}) = {num:10d}")
                    
            except ValueError:
                print("Please enter a valid integer")
        
        elif choice == '2':
            try:
                num = int(input("Enter number to check: "))
                is_fib = math_util.is_fibonacci_number(num)
                print(f"{num} {'is' if is_fib else 'is not'} a Fibonacci number")
            except ValueError:
                print("Please enter a valid integer")
        
        elif choice == '3':
            try:
                num = int(input("Enter Fibonacci number: "))
                index = math_util.fibonacci_index(num)
                if index is not None:
                    print(f"{num} is F({index})")
                else:
                    print(f"{num} is not a Fibonacci number")
            except ValueError:
                print("Please enter a valid integer")
        
        elif choice == '4':
            try:
                n = int(input("Enter n: "))
                if n < 0:
                    print("n must be non-negative")
                    continue
                
                # Use closed form for reasonable n, generator for large n
                if n <= 70:
                    result = math_util.fibonacci_closed_form(n)
                    method = "closed form"
                else:
                    generator = fib_gen.finite_generator(n + 1)
                    result = list(generator)[-1]
                    method = "generator"
                
                print(f"F({n}) = {result} (calculated using {method})")
                
            except ValueError:
                print("Please enter a valid integer")
        
        elif choice == '5':
            try:
                terms = int(input("Number of terms for approximation: "))
                if terms < 2:
                    print("Need at least 2 terms")
                    continue
                
                approx = FibonacciApplications.golden_ratio_approximation(terms)
                print(f"Golden ratio approximation: {approx:.10f}")
                
            except ValueError:
                print("Please enter a valid integer")
        
        elif choice == '6':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please enter 1-6.")

if __name__ == "__main__":
    # Run all demonstrations
    demo_basic_generator()
    demo_mathematical_functions()
    demo_performance_comparison()
    demo_practical_applications()
    
    # Uncomment to try interactive mode
    # interactive_fibonacci_explorer()