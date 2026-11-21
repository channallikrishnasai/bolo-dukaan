"""Guest experience submissions are tied to the scanned restaurant and reviewed by its owner."""
from .test_restaurant_upgrades import Base, call


class ExperienceTests(Base):
    def test_submit_and_owner_review(self):
        token = self.tables[0]["token"]
        body = {"guest_name": "Asha", "contact": "asha@example.com", "story": "The dosa and service were wonderful.",
                "platform": "instagram", "social_url": "https://www.instagram.com/p/example/", "claimed_likes": 120}
        s, post, _ = call("POST", f"/api/t/{token}/experience", body)
        self.assertEqual((s, post["suggested_discount"]), (200, 10))
        s, listing, _ = call("GET", "/api/owner/experiences", cookie=self.owner)
        self.assertEqual((s, listing["posts"][0]["guest_name"]), (200, "Asha"))
        self.assertEqual(call("POST", f"/api/owner/experiences/{post['id']}/review", {"status": "approved", "discount_percent": 12}, self.owner)[0], 200)

    def test_story_or_link_is_required(self):
        s, _, _ = call("POST", f"/api/t/{self.tables[0]['token']}/experience", {"guest_name": "Asha", "contact": "a@x.co", "platform": "post", "claimed_likes": 0})
        self.assertEqual(s, 400)
