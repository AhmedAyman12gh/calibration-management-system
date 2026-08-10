from fastapi import Depends, HTTPException, status

from auth import get_current_user
from model import User


ROLE_LEVELS = {
    "VIEWER": 1,
    "TECHNICIAN": 2,
    "SUPERVISOR": 3,
    "ADMIN": 4
}


def require_role(min_role: str):

    def checker(
        user: User = Depends(get_current_user)
    ):
        user_level = ROLE_LEVELS.get(user.role, 0)
        required_level = ROLE_LEVELS[min_role]

        if user_level < required_level:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )

        return user

    return checker




require_viewer = require_role("VIEWER")
require_technician = require_role("TECHNICIAN")
require_supervisor = require_role("SUPERVISOR")
require_admin = require_role("ADMIN")