from tronpy.keys import PrivateKey

# random pk
priv_key = PrivateKey.random()

address = priv_key.public_key.to_base58check_address()

print("TRON address:", address)
print("Private Key (HEX):", priv_key.hex())
