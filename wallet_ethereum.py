from eth_account import Account

# random acc
account = Account.create()

print("Ethereum address:", account.address)
print("private key:", account.key.hex())
