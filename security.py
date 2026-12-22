from pwdlib import PasswordHash # type:ignore
password_hash = PasswordHash.recommended()

def hashing(password : str) -> str:
    return  password_hash.hash(password)


def verifying (plain_text : str , hashed_password : str) -> bool:

    return password_hash.verify(plain_text , hashed_password)
