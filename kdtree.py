"""k-d Tree — spatial partitioning for nearest neighbor."""
class KDNode:
    def __init__(self, point, left=None, right=None, axis=0):
        self.point, self.left, self.right, self.axis = point, left, right, axis

def build(points, depth=0):
    if not points: return None
    k = len(points[0])
    axis = depth % k
    points.sort(key=lambda p: p[axis])
    mid = len(points) // 2
    return KDNode(points[mid], build(points[:mid], depth+1), build(points[mid+1:], depth+1), axis)

def nearest(root, target, best=None, best_dist=float('inf')):
    if not root: return best, best_dist
    import math
    d = math.dist(root.point, target)
    if d < best_dist: best, best_dist = root.point, d
    axis = root.axis
    diff = target[axis] - root.point[axis]
    close, far = (root.left, root.right) if diff < 0 else (root.right, root.left)
    best, best_dist = nearest(close, target, best, best_dist)
    if abs(diff) < best_dist:
        best, best_dist = nearest(far, target, best, best_dist)
    return best, best_dist

if __name__ == "__main__":
    points = [(2,3),(5,4),(9,6),(4,7),(8,1),(7,2)]
    tree = build(points)
    nn, dist = nearest(tree, (6,3))
    print(f"Nearest to (6,3): {nn}, dist={dist:.2f}")
    assert nn in [(5,4),(7,2)]
    print("All tests passed!")
