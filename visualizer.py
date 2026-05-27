import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random
import time

def bubble_sort(arr):
    steps = []
    n = len(arr)
    a = arr.copy()
    for i in range(n):
        for j in range(0, n-i-1):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
            steps.append((a.copy(), j, j+1))
    return steps

def selection_sort(arr):
    steps = []
    n = len(arr)
    a = arr.copy()
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if a[j] < a[min_idx]:
                min_idx = j
            steps.append((a.copy(), i, j))
        a[i], a[min_idx] = a[min_idx], a[i]
        steps.append((a.copy(), i, min_idx))
    return steps

def insertion_sort(arr):
    steps = []
    n = len(arr)
    a = arr.copy()
    for i in range(1, n):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j+1] = a[j]
            j -= 1
            steps.append((a.copy(), j+1, i))
        a[j+1] = key
        steps.append((a.copy(), j+1, i))
    return steps

def animate(steps, title):
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor('#1e1e1e')
    ax.set_facecolor('#1e1e1e')
    ax.set_title(title, color='white', fontsize=14, pad=15)
    ax.tick_params(colors='white')
    for spine in ax.spines.values():
        spine.set_edgecolor('#444')

    arr, _, _ = steps[0]
    bar_rects = ax.bar(range(len(arr)), arr, color='#5B8CFF', width=0.8)
    ax.set_xlim(-0.5, len(arr) - 0.5)
    ax.set_ylim(0, max(arr) + 5)

    step_text = ax.text(0.02, 0.95, '', transform=ax.transAxes, color='white', fontsize=10)

    def update(frame):
        arr, i, j = steps[frame]
        for rect, val in zip(bar_rects, arr):
            rect.set_height(val)
            rect.set_color('#5B8CFF')
        bar_rects[i].set_color('#FF6B6B')
        bar_rects[j].set_color('#FFD93D')
        step_text.set_text(f'Step {frame+1}/{len(steps)}')
        return bar_rects

    ani = animation.FuncAnimation(fig, update, frames=len(steps), interval=50, repeat=False)
    plt.tight_layout()
    plt.show()

def main():
    print("=== Sorting Algorithm Visualiser ===\n")
    print("1. Bubble Sort")
    print("2. Selection Sort")
    print("3. Insertion Sort")
    print("0. Exit\n")

    arr = random.sample(range(1, 100), 30)

    while True:
        choice = input("Choose algorithm (0 to exit): ").strip()

        if choice == "0":
            break
        elif choice == "1":
            steps = bubble_sort(arr)
            animate(steps, "Bubble Sort")
        elif choice == "2":
            steps = selection_sort(arr)
            animate(steps, "Selection Sort")
        elif choice == "3":
            steps = insertion_sort(arr)
            animate(steps, "Insertion Sort")
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main() 