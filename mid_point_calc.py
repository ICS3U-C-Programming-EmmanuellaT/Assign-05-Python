#!/usr/bin/env python3
# Created By: Emmanuella Taiwo
# created on 25th december, 2026
# This program get the two coordinates from the user
# and calculates the midpoint of the two coordinates
# using array to categorize the coordinates.


def calculate_midpoint(point1, point2):
    # calculate X and Y midpoints using list indices
    midpoint_x = (point1[0] + point2[0]) / 2
    midpoint_y = (point1[1] + point2[1]) / 2
    return (midpoint_x, midpoint_y)


def main():
    print(" Hello everyone my program calculates the midpoint of a line.")
    try:
        # Get the user input and convert to float
        x1 = float(input("Enter the x-coordinate of the first point: "))
        y1 = float(input("Enter the y-coordinate of the first point: "))
        x2 = float(input("Enter the x-coordinate of the second point: "))
        y2 = float(input("Enter the y-coordinate of the second point: "))

        # Store the coordinates in lists
        point1 = [x1, y1]
        point2 = [x2, y2]

        # call function to calculate midpoint
        midpoint = calculate_midpoint(point1, point2)
        print(f"The midpoint is: ({midpoint[0]}, {midpoint[1]})")

        # condition to determine if the midpoint is in the first quadrant
        if midpoint[0] > 0 and midpoint[1] > 0:
            print("The midpoint is in the first quadrant.")
        else:
            print("The midpoint is not in the first quadrant.")

    except ValueError:
        print("invalid input.")


if __name__ == "__main__":
    main()
