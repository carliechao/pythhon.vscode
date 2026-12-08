import random

def generate_box():
    # Generate random dimensions for the box
    width = random.randint(50, 200)
    height = random.randint(50, 200)
    depth = random.randint(50, 200)

    # Generate random position for the box
    x = random.randint(0, 400)
    y = random.randint(0, 400)

    front_corners = [
        (x,y), # Bottom-left corner
        (x + width, y), # Bottom-right corner
        (x + width, y + height), # Top-right corner
        (x, y + height) # Top-left corner
    ]

    vp_x = random.randint(0, 400)
    vp_y = random.randint(0, 400)
    while (x <= vp_x <= x + width) and (y <= vp_y <= y + height):
        vp_x = random.randint(0, 400)
        vp_y = random.randint(0, 400)

    vp = (vp_x, vp_y)

    depth = random.uniform(.1,.9)

    back_corners = []
    for corner in front_corners:
        back_corner = (corner[0] + depth * (vp[0] - corner[0]), 
                       corner[1] + depth * (vp[1] - corner[1]))
        back_corners.append(back_corner)

    return {
        "depth": depth,
        "front_corners": front_corners,
        "back_corners": back_corners,
        "vanishing_point": vp
    }