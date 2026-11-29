from app.schemas.auth import AuthInput, DisplayName


class ProfileUpdate(AuthInput):
    name: DisplayName
