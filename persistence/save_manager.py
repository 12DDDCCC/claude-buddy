"""SaveManager: load_or_hatch, save, reset"""
from buddy.factory import BuddyFactory
from buddy.types import Buddy
from persistence.database import init_db, save_buddy, load_buddy, delete_buddy


class SaveManager:
    def __init__(self, user_id: str):
        self._user_id = user_id
        init_db()

    def load_or_hatch(self) -> Buddy:
        """Load existing buddy or hatch a new one"""
        buddy = load_buddy(self._user_id)
        if buddy is not None:
            return buddy
        buddy = BuddyFactory.hatch(self._user_id)
        save_buddy(self._user_id, buddy)
        return buddy

    def save(self, buddy: Buddy):
        """Save buddy state"""
        save_buddy(self._user_id, buddy)

    def reset(self) -> Buddy:
        """Delete current buddy and hatch a new one"""
        delete_buddy(self._user_id)
        buddy = BuddyFactory.hatch(self._user_id)
        save_buddy(self._user_id, buddy)
        return buddy
