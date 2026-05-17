
# from brownie import Plantation, CarbonToken, accounts
# import json

# # ✅ These are the CORRECT keys for YOUR Ganache accounts
# GANACHE_KEYS = {
#     "0x90F8bf6A479f320ead074411a4B0e7944Ea8c9C1": "0x4f3edf983ac636a65a842ce7c78d9aa706d3b113bce9c46f30d7d21715b23b1d",
#     "0xFFcf8FDEE72ac11b5c542428B35EEF5769C409f0": "0x6cbed15c793ce57650b9877cf6fa156fbef513c4e6134f022a85b1ffdd59b2a1",
# }

# def main():
#     account = accounts[0]
#     gas = {'from': account, 'gas_price': '1 gwei', 'gas_limit': 6721975}

#     plantation = Plantation.deploy(gas)
#     token = CarbonToken.deploy(gas)
#     plantation.addVerifier(accounts[1], gas)

#     config = {
#         "plantation_address": plantation.address,
#         "token_address": token.address,
#         "accounts": [
#             {
#                 "address": accounts[0].address,
#                 "private_key": GANACHE_KEYS[accounts[0].address]  # 0x90F8...
#             },
#             {
#                 "address": accounts[1].address,
#                 "private_key": GANACHE_KEYS[accounts[1].address]  # 0xFFcf...
#             }
#         ]
#     }

#     config_path = "C:/backend/blockchain_config.json"
#     with open(config_path, "w") as f:
#         json.dump(config, f, indent=4)

#     print("✅ Plantation deployed at:", plantation.address)
#     print("✅ CarbonToken deployed at:", token.address)
#     print("✅ Admin:", accounts[0].address)
#     print("✅ Verifier:", accounts[1].address)
#     print("✅ Config written to:", config_path)



from brownie import Plantation, CarbonToken, accounts
from eth_account import Account
from eth_account.hdaccount import generate_mnemonic
import json

Account.enable_unaudited_hdwallet_features()

MNEMONIC = "test test test test test test test test test test test junk"

def get_key(index):
    acct = Account.from_mnemonic(MNEMONIC, account_path=f"m/44'/60'/0'/0/{index}")
    return acct.key.hex()

def main():
    account = accounts[0]
    gas = {'from': account, 'gas_price': '1 gwei', 'gas_limit': 6721975}

    plantation = Plantation.deploy(gas)
    token = CarbonToken.deploy(gas)
    plantation.addVerifier(accounts[1], gas)

    # ✅ Fully automatic — derived from mnemonic, no hardcoding
    admin_key = "0x" + get_key(0)
    verifier_key = "0x" + get_key(1)

    config = {

    "plantation_contract": plantation.address,

    "token_contract": token.address,

    "accounts": {

        "admin": {
            "address": accounts[0].address,
            "private_key": admin_key
        },

        "verifier": {
            "address": accounts[1].address,
            "private_key": verifier_key
        }
    }
}

    config_path = "C:/backend/blockchain_config.json"
    with open(config_path, "w") as f:
        json.dump(config, f, indent=4)

    print("✅ Plantation deployed at:", plantation.address)
    print("✅ CarbonToken deployed at:", token.address)
    print("✅ Admin:", accounts[0].address, "→", admin_key[:10], "...")
    print("✅ Verifier:", accounts[1].address, "→", verifier_key[:10], "...")
    print("✅ Config written to:", config_path)