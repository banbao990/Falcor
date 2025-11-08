# RaySphereTestCase 2, Sphere Center: (-8.0492, -3.8367, 2.6472), Radius: 0.9444, Ray Origin: (12.5889, -14.5809, 14.6331), Ray Dir: (-0.7768, 0.3966, -0.4891)
# 判断一下上面的情况直线和球是否相交，如果香蕉，输出交点
import numpy as np
def ray_sphere_intersection(ray_origin, ray_direction, sphere_center, sphere_radius):
    # Convert inputs to numpy arrays for easier calculations
    ray_origin = np.array(ray_origin)
    ray_direction = np.array(ray_direction)
    sphere_center = np.array(sphere_center)

    # Calculate the vector from the ray origin to the sphere center
    oc = ray_origin - sphere_center

    # Coefficients for the quadratic equation
    a = np.dot(ray_direction, ray_direction)
    b = 2.0 * np.dot(oc, ray_direction)
    c = np.dot(oc, oc) - sphere_radius ** 2

    # Discriminant
    discriminant = b ** 2 - 4 * a * c

    if discriminant < 0:
        return None  # No intersection

    # Calculate the two possible intersection points
    sqrt_discriminant = np.sqrt(discriminant)
    t1 = (-b - sqrt_discriminant) / (2.0 * a)
    t2 = (-b + sqrt_discriminant) / (2.0 * a)
    print(t1,t2)
    # Return the intersection points
    intersection_points = []
    if t1 >= 0:
        intersection_points.append(ray_origin + t1 * ray_direction)
    if t2 >= 0:
        intersection_points.append(ray_origin + t2 * ray_direction)

    return intersection_points if intersection_points else None

# RaySphereTestCase 2, Sphere Center: (-8.0492, -3.8367, 2.6472), Radius: 0.9444, Ray Origin: (12.5889, -14.5809, 14.6331), Ray Dir: (-0.7768, 0.3966, -0.4891), 
sphere_center = (-8.0492, -3.8367, 2.6472)
sphere_radius = 0.9444
ray_origin = (12.5889, -14.5809, 14.6331)
ray_direction = (-0.7768, 0.3966, -0.4891)

# RaySphereTestCase 3, Sphere Center: (0.9376, -6.2324, -4.4300), Radius: 9.8576, Ray Origin: (12.5889, -14.5809, -7.5175), Ray Dir: (-8.3148, 4.4841, -5.3450),
# sphere_center = (0.9376, -6.2324, -4.4300)
# sphere_radius = 9.8576
# ray_origin = (12.5889, -14.5809, -7.5175)
# ray_direction = (-8.3148, 4.4841, -5.3450)

#   Sphere Center: (8.679865, -5.761514, 6.982586)
#   Sphere Radius: 3.627191
#   Ray Origin: (9.907565, -7.183475, 3.879799)
#   Ray Direction: (4.057919, -3.645231, 3.147237)

# sphere_center = (8.679865, -5.761514, 6.982586)
# sphere_radius = 3.627191
# ray_origin = (9.907565, -7.183475, 3.879799)
# ray_direction = (4.057919, -3.645231, 3.147237)


# Find intersection points
intersection_points = ray_sphere_intersection(ray_origin, ray_direction, sphere_center, sphere_radius)
if intersection_points:
    print("Intersection Points:")
    for point in intersection_points:
        print(point)
else:
    print("No intersection")

    