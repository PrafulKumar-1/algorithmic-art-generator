import random
import math
import matplotlib.pyplot as plt
import numpy as np

def generate_points(num_points, width, height):
    """Generates a list of random points within a specified width and height."""
    points = []
    for _ in range(num_points):
        x = random.randint(0, width)
        y = random.randint(0, height)
        points.append((x, y))
    return points

def calculate_distance(point1, point2):
    """Calculates the Euclidean distance between two points."""
    x1, y1 = point1
    x2, y2 = point2
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)

def assign_points_to_clusters(points, centroids):
    """Assigns each point to the nearest centroid."""
    clusters = {}
    for i in range(len(centroids)):
        clusters[i] = []

    for point in points:
        min_distance = float('inf')
        closest_centroid = None
        for i, centroid in enumerate(centroids):
            distance = calculate_distance(point, centroid)
            if distance < min_distance:
                min_distance = distance
                closest_centroid = i
        clusters[closest_centroid].append(point)
    return clusters

def calculate_new_centroids(clusters):
    """Calculates the new centroids based on the mean of the points in each cluster."""
    new_centroids = []
    for i in range(len(clusters)):
        if not clusters[i]:  # Handle empty clusters
            # If a cluster is empty, keep the old centroid
            new_centroids.append(None) # Placeholder, will be replaced later
            continue

        x_coords = [point[0] for point in clusters[i]]
        y_coords = [point[1] for point in clusters[i]]
        new_centroid = (sum(x_coords) / len(x_coords), sum(y_coords) / len(y_coords))
        new_centroids.append(new_centroid)

    # Replace None placeholders with random points if a cluster was empty
    for i in range(len(new_centroids)):
        if new_centroids[i] is None:
            new_centroids[i] = (random.randint(0, width), random.randint(0, height))

    return new_centroids

def kmeans(points, num_clusters, max_iterations=10):
    """Performs k-means clustering."""
    width = max(p[0] for p in points)
    height = max(p[1] for p in points)

    # Initialize centroids randomly
    centroids = []
    for _ in range(num_clusters):
        centroids.append((random.randint(0, width), random.randint(0, height)))

    for _ in range(max_iterations):
        clusters = assign_points_to_clusters(points, centroids)
        new_centroids = calculate_new_centroids(clusters)

        # Check for convergence (if centroids don't change significantly)
        centroid_changes = 0
        for i in range(len(centroids)):
            if calculate_distance(centroids[i], new_centroids[i]) > 1e-6: # Small tolerance
                centroid_changes += 1

        centroids = new_centroids
        if centroid_changes == 0:
            break

    return clusters, centroids

# --- Art Generation ---
width = 500
height = 500
num_points = 200
num_clusters = 5

# Generate random points
points = generate_points(num_points, width, height)

# Perform k-means clustering
clusters, centroids = kmeans(points, num_clusters)

# Create the plot
plt.figure(figsize=(8, 8))
colors = ['red', 'green', 'blue', 'purple', 'orange'] # Extend if num_clusters > 5

for i in range(len(clusters)):
    cluster_points = clusters[i]
    x_coords = [point[0] for point in cluster_points]
    y_coords = [point[1] for point in cluster_points]
    plt.scatter(x_coords, y_coords, color=colors[i], label=f'Cluster {i+1}', s=10)

# Plot centroids (optional)
# for i, centroid in enumerate(centroids):
#     plt.scatter(centroid[0], centroid[1], color='black', marker='x', s=100, label=f'Centroid {i+1}')

plt.title('Algorithmic Art: K-Means Clustering')
plt.xlabel('X Coordinate')
plt.ylabel('Y Coordinate')
# plt.legend() # Uncomment if plotting centroids
plt.xlim(0, width)
plt.ylim(0, height)
plt.gca().set_aspect('equal', adjustable='box') # Ensure square aspect ratio
plt.savefig('algorithmic_art.png') # Save the image
plt.show()