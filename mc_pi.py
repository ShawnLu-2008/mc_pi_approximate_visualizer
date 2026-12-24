import numpy as np
import sys

def estimate_pi_numpy(num_samples):
    """
    Estimate Pi using Monte Carlo method with NumPy vectorization.
    :param num_samples: Number of random points to generate (int > 0)
    :return: Estimated value of Pi (float)
    """
    if num_samples <= 0:
        raise ValueError("Number of samples must be greater than zero.")

    # Generate all random points at once
    x = np.random.rand(num_samples)
    y = np.random.rand(num_samples)

    # Count points inside quarter circle
    inside_circle = np.sum(x**2 + y**2 <= 1.0)

    # Pi ≈ 4 * (points inside circle / total points)
    return 4.0 * inside_circle / num_samples


if __name__ == "__main__":
    try:
        samples_input = input("Enter number of random samples: ").strip()
        if not samples_input.isdigit():
            raise ValueError("Invalid input. Please enter a positive integer.")

        samples = int(samples_input)
        pi_estimate = estimate_pi_numpy(samples)
        print(f"Estimated value of Pi: {pi_estimate}")

    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
