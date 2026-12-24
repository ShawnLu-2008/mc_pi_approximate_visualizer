import itertools
import sys

import matplotlib.animation as animation
import matplotlib.pyplot as plt
import matplotlib.widgets
import numpy as np


def rand_array(num_samples):
    if num_samples <= 0:
        raise ValueError("Number of samples must be greater than zero.")

    # Generate all random points at once
    x = np.random.rand(num_samples)
    return x

def estimate_pi(x, y, num_samples):

    # Count points inside quarter circle
    inside_circle = np.sum(x**2 + y**2 <= 1.0)


    # Pi ≈ 4 * (points inside circle / total points)
    return [4.0 * inside_circle / num_samples, inside_circle, inside_circle]


fig, ax = plt.subplots()


if __name__ == "__main__":
    try:
        samples_input = input("Enter number of random samples: ").strip()
        if not samples_input.isdigit():
            raise ValueError("Invalid input. Please enter a positive integer.")

        samples = int(samples_input)

        x_axis = rand_array(samples)
        y_axis = rand_array(samples)

        # Create a circle with center (0, 0) and radius 1
        circle = plt.Circle((0, 0), 1, color='blue', fill=False)

        # Add the circle to the axis
        ax.add_artist(circle)

        # Set equal aspect ratio to ensure the circle isn't distorted
        ax.set_aspect('equal')

        # Set axis limits
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)

        #colors = ['b' if i <= 1 and j<=1 else 'w' for i in (x_axis,) for j in y_axis]
        inside = x_axis ** 2 + y_axis ** 2 <= 1.0
        point_colors = np.where(inside, "tab:blue", "tab:red")

        scat = ax.scatter(x_axis[0], y_axis[0], c="b", s=5, label=f'pi ~= ...\npoints in circle = 0\npoints plotted = 0')
        ax.set(xlim=(0, 1), ylim=(0, 1), xlabel='x', ylabel='y')
        leg = ax.legend(loc='upper left', bbox_to_anchor=(1.05, 1), borderaxespad=0.)

        # make room for the slider under the plot
        fig.subplots_adjust(bottom=0.2)
        slider_ax = fig.add_axes([0.2, 0.05, 0.6, 0.03])
        speed = matplotlib.widgets.Slider(slider_ax, "Points/frame", 1, 1000, valinit=1, valstep=1)
        n=0


        def update(frame):
            global n
            n = min(n + int(speed.val), samples)  # read the slider each frame
            x = x_axis[:n]
            y = y_axis[:n]


            # update the scatter plot:
            scat.set_offsets(np.column_stack([x, y]))
            scat.set_color(point_colors[:n])

            pi_est = estimate_pi(x, y, len(x))[0]
            num_in_circle = estimate_pi(x, y, len(x))[1]
            points_plotted = len(x)
            leg.get_texts()[0].set_text(f"pi ≈ {pi_est:.4f}\npoints in circle = {num_in_circle}\npoints plotted = {points_plotted}")
            if n >= samples:
                ani.event_source.stop()

            return (scat,)


        ani = animation.FuncAnimation(fig=fig, func=update, frames=itertools.count(), cache_frame_data=False)

        plt.show()

    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


