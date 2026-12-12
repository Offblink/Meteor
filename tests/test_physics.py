import unittest

from meteor.physics import circles_hit, clamp, distance, star_value


class TestCollision(unittest.TestCase):
    def test_distance(self):
        self.assertAlmostEqual(distance(0, 0, 3, 4), 5.0)

    def test_circles_hit_inside(self):
        self.assertTrue(circles_hit(0, 0, 10, 15, 0, 10))

    def test_circles_miss(self):
        self.assertFalse(circles_hit(0, 0, 10, 21, 0, 10))


class TestScore(unittest.TestCase):
    def test_bigger_star_scores_more(self):
        self.assertEqual(star_value(6, 5), 11)
        self.assertGreater(star_value(15, 5), star_value(6, 5))


class TestClamp(unittest.TestCase):
    def test_clamp_both_sides(self):
        self.assertEqual(clamp(-5, 0, 100), 0)
        self.assertEqual(clamp(500, 0, 100), 100)
        self.assertEqual(clamp(42, 0, 100), 42)


if __name__ == "__main__":
    unittest.main()
