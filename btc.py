from bit import Key
import segwit_addr

k = Key()

pubkey_bytes = bytes.fromhex(k.public_key.hex())
x_only_pubkey = pubkey_bytes[1:33] 

addr_bc1q = segwit_addr.encode('bc', 0, x_only_pubkey)

addr_bc1p = segwit_addr.encode('bc', 1, x_only_pubkey)

print(f"Address (bc1q): {addr_bc1q}")
print(f"Address (bc1p): {addr_bc1p}")
print("-" * 30)
print(f"Private key (WIF): {k.to_wif()}")