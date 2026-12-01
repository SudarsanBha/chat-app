from jose import JWTError, jwt

SECRET_KEY = "supersecretkey"
ALGORITHM = "HS256"

def create_token(username: str):
    data = {"sub": username}
    token = jwt.encode(
        data,
        SECRET_KEY,
        algorithm = ALGORITHM
    )
    return token


def verify_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms = [ALGORITHM]
        )
        return payload

    except JWTError:
        return None